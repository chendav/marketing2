
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hotlist One-Stop Tool (Updated)
Sources:
- Weibo: JSON API (primary) → HTML (fallback, saved to data/debug/weibo_hot.html)
- Bilibili: Public JSON API
- Zhihu: HTML (primary) with anti-403 headers → JSON (fallback)
Outputs (under ./data):
- hotlist.sqlite (SQLite, table: hotlist)
- hotlist.csv (CSV append)
- hotlist_latest.json (Consolidated JSON for Agent)
- hotlist_YYYYMMDD_HHMMSS.json (Versioned snapshot)

Run:
  python hotlist_tool.py --once

Optional flags:
  --no-weibo / --no-bilibili / --no-zhihu

Env (optional):
  ZHIHU_COOKIE="z_c0=...; d_c0=...;"   # zhihu.com cookie to improve success rate
  SCRAPER_UA="Mozilla/5.0 ..."         # Override default UA
  SCRAPER_TIMEOUT=20                   # seconds
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import sqlite3
import sys
from dataclasses import dataclass
from typing import List, Optional, Dict, Any

import requests
from bs4 import BeautifulSoup

# ---- Globals & Config ----
USER_AGENT = os.getenv("SCRAPER_UA", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36")
TIMEOUT = int(os.getenv("SCRAPER_TIMEOUT", "20"))
ZHIHU_COOKIE = os.getenv("ZHIHU_COOKIE", "").strip()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DEBUG_DIR = os.path.join(DATA_DIR, "debug")
CSV_PATH = os.path.join(DATA_DIR, "hotlist.csv")
DB_PATH = os.path.join(DATA_DIR, "hotlist.sqlite")
LATEST_JSON = os.path.join(DATA_DIR, "hotlist_latest.json")

os.makedirs(DEBUG_DIR, exist_ok=True)

UTC = dt.timezone.utc

@dataclass
class HotItem:
    date: str
    platform: str
    rank: Optional[int]
    title: str
    url: Optional[str]
    heat: Optional[int]
    tag: Optional[str]
    category: Optional[str] = None

# --- Categorization (lightweight keyword-based) ---
CATEGORY_KEYWORDS = {
    "娱乐": ["明星", "综艺", "电影", "电视剧", "演唱会", "八卦", "娱乐"],
    "游戏": ["游戏", "手游", "Steam", "英雄联盟", "王者荣耀", "原神", "DNF", "CS2", "GTA"],
    "科技": ["AI", "芯片", "苹果", "iPhone", "特斯拉", "华为", "电子", "科技", "半导体", "GPU"],
    "体育": ["足球", "篮球", "世界杯", "NBA", "CBA", "奥运", "网球", "羽毛球", "F1"],
    "财经": ["股市", "基金", "理财", "经济", "财报", "通胀", "降息", "加息", "GDP", "人民币", "美元"],
    "社会": ["警方", "事故", "教育局", "通报", "案", "事件", "社会"],
    "教育": ["高考", "考研", "录取", "教师", "学校", "课程", "留学"],
    "汽车": ["新能源", "电车", "汽车", "比亚迪", "油耗", "续航", "充电"],
    "美妆时尚": ["口红", "粉底", "美妆", "时尚", "穿搭", "护肤", "香水"],
    "健康": ["新冠", "甲流", "医院", "医生", "健康", "癌", "药"],
}

def guess_category(title: str, tag: Optional[str]) -> Optional[str]:
    pool = (title or "") + " " + (tag or "")
    for cat, kws in CATEGORY_KEYWORDS.items():
        for kw in kws:
            if kw.lower() in pool.lower():
                return cat
    return None

# --- Persistence helpers ---
def ensure_db(db_path: str = DB_PATH) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS hotlist (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        platform TEXT NOT NULL,
        rank INTEGER,
        title TEXT NOT NULL,
        url TEXT,
        heat INTEGER,
        tag TEXT,
        category TEXT
    );
    """)
    cur.execute("CREATE INDEX IF NOT EXISTS idx_hotlist_platform_date ON hotlist (platform, date DESC);")
    con.commit()
    con.close()

def append_csv(rows: List[HotItem], csv_path: str = CSV_PATH) -> None:
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    file_exists = os.path.exists(csv_path)
    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["date", "platform", "rank", "title", "url", "heat", "tag", "category"])
        for r in rows:
            writer.writerow([r.date, r.platform, r.rank, r.title, r.url, r.heat, r.tag, r.category])

def insert_db(rows: List[HotItem], db_path: str = DB_PATH) -> None:
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.executemany(
        "INSERT INTO hotlist (date, platform, rank, title, url, heat, tag, category) VALUES (?, ?, ?, ?, ?, ?, ?, ?);",
        [(r.date, r.platform, r.rank, r.title, r.url, r.heat, r.tag, r.category) for r in rows]
    )
    con.commit()
    con.close()

def write_json(rows: List[HotItem]) -> str:
    os.makedirs(DATA_DIR, exist_ok=True)
    now = dt.datetime.now(UTC).strftime("%Y%m%d_%H%M%S")
    snapshot_path = os.path.join(DATA_DIR, f"hotlist_{now}.json")

    # Group by platform and category for Agent
    grouped: Dict[str, Dict[str, List[Dict[str, Any]]]] = {}
    for r in rows:
        plat = r.platform
        cat = r.category or "其他"
        grouped.setdefault(plat, {})
        grouped[plat].setdefault(cat, [])
        grouped[plat][cat].append({
            "rank": r.rank,
            "title": r.title,
            "url": r.url,
            "heat": r.heat,
            "tag": r.tag
        })

    payload = {
        "generated_at_utc": dt.datetime.now(UTC).isoformat(),
        "summary": {p: {c: len(lst) for c, lst in cats.items()} for p, cats in grouped.items()},
        "data": grouped
    }

    with open(snapshot_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    # Update latest
    with open(LATEST_JSON, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    return snapshot_path

# ---- Fetchers ----
def fetch_weibo_json() -> List[HotItem]:
    """Use Weibo official JSON endpoint as primary."""
    url = "https://weibo.com/ajax/side/hotSearch"
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json,text/plain,*/*",
        "Referer": "https://s.weibo.com/"
    }
    r = requests.get(url, headers=headers, timeout=TIMEOUT)
    r.raise_for_status()
    data = r.json().get("data", {})

    items = data.get("realtime", []) or []
    now_iso = dt.datetime.now(UTC).isoformat()
    out: List[HotItem] = []
    for idx, it in enumerate(items[:50]):
        title = it.get("word") or it.get("note") or ""
        rank = it.get("rank") or (idx + 1)
        flag = it.get("flag_desc") or it.get("is_hot") or it.get("is_boom")
        tag = it.get("label_name") or it.get("category") or (str(flag) if flag else None)
        ad = it.get("is_ad") or False
        if ad or not title:
            continue
        url_link = f"https://s.weibo.com/weibo?q={requests.utils.quote(title)}"
        heat = it.get("raw_hot")
        cat = guess_category(title, tag)
        out.append(HotItem(now_iso, "Weibo", int(rank) if isinstance(rank, int) else (idx + 1), title, url_link, int(heat) if isinstance(heat, int) else None, tag, cat))
    return out

def fetch_weibo_html_fallback() -> List[HotItem]:
    url = "https://s.weibo.com/top/summary"
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Connection": "keep-alive",
        "Referer": "https://s.weibo.com/"
    }
    resp = requests.get(url, headers=headers, timeout=TIMEOUT)
    resp.raise_for_status()
    with open(os.path.join(DEBUG_DIR, "weibo_hot.html"), "w", encoding="utf-8") as f:
        f.write(resp.text)

    soup = BeautifulSoup(resp.text, "lxml")
    table = soup.select_one("table.table") or (soup.find_all("table")[0] if soup.find_all("table") else None)
    if not table:
        return []
    now_iso = dt.datetime.now(UTC).isoformat()
    out: List[HotItem] = []

    for tr in table.select("tbody tr"):
        if "ad" in tr.get("class", []):
            continue
        td_rank = tr.select_one("td.td-01") or tr.find("td")
        rank = None
        if td_rank:
            m = re.sub(r"[^\d]", "", td_rank.get_text(strip=True))
            rank = int(m) if m.isdigit() else None

        td_title = tr.select_one("td.td-02")
        title, href, heat_val = "", None, None
        if td_title:
            a = td_title.find("a")
            if a:
                title = a.get_text(strip=True)
                href = a.get("href")
                if href and href.startswith("/"):
                    href = "https://s.weibo.com" + href
            span = td_title.find("span")
            if span:
                ht = re.sub(r"[^\d]", "", span.get_text(strip=True))
                heat_val = int(ht) if ht.isdigit() else None

        td_tag = tr.select_one("td.td-03")
        tag = None
        if td_tag:
            i = td_tag.find("i")
            tag = i.get_text(strip=True) if i else td_tag.get_text(strip=True)

        if title:
            cat = guess_category(title, tag)
            out.append(HotItem(now_iso, "Weibo", rank, title, href, heat_val, tag, cat))
    return out

def fetch_weibo_hot() -> List[HotItem]:
    try:
        items = fetch_weibo_json()
        if items:
            return items
    except Exception as e:
        print(f"[warn] Weibo JSON failed: {e}", file=sys.stderr)
    try:
        return fetch_weibo_html_fallback()
    except Exception as e:
        print(f"[warn] Weibo HTML failed: {e}", file=sys.stderr)
        return []

def fetch_bilibili_rank() -> List[HotItem]:
    url = "https://api.bilibili.com/x/web-interface/ranking/v2"
    params = {"rid": "0", "type": "all"}
    resp = requests.get(url, params=params, headers={"User-Agent": USER_AGENT}, timeout=TIMEOUT)
    resp.raise_for_status()
    data = resp.json().get("data", {})
    lst = data.get("list", []) or []
    now_iso = dt.datetime.now(UTC).isoformat()
    out: List[HotItem] = []
    for idx, it in enumerate(lst[:30]):
        title = it.get("title") or it.get("short_title") or ""
        bvid = it.get("bvid")
        video_url = f"https://www.bilibili.com/video/{bvid}" if bvid else None
        stat = it.get("stat") or {}
        view = stat.get("view")
        tname = it.get("tname")
        rcmd = (it.get("rcmd_reason") or {}).get("content")
        tag = tname or rcmd
        cat = guess_category(title, tag)
        out.append(HotItem(now_iso, "Bilibili", it.get("rank") or (idx + 1), title, video_url, view if isinstance(view, int) else None, tag, cat))
    return out

def _zhihu_session() -> requests.Session:
    s = requests.Session()
    s.headers.update({
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Connection": "keep-alive",
        "Referer": "https://www.zhihu.com/"
    })
    if ZHIHU_COOKIE:
        s.headers.update({"Cookie": ZHIHU_COOKIE})
    return s

def fetch_zhihu_hot_html(session: requests.Session) -> List[HotItem]:
    url = "https://www.zhihu.com/hot"
    resp = session.get(url, timeout=TIMEOUT, allow_redirects=True)
    resp.raise_for_status()
    with open(os.path.join(DEBUG_DIR, "zhihu_hot.html"), "w", encoding="utf-8") as f:
        f.write(resp.text)
    soup = BeautifulSoup(resp.text, "lxml")
    now_iso = dt.datetime.now(UTC).isoformat()
    out: List[HotItem] = []
    items = soup.select(".HotList-list .HotItem") or soup.select("[data-za-detail-view-id]")
    rank = 0
    for it in items[:30]:
        title_el = it.select_one(".HotItem-title") or it.select_one("a")
        title = title_el.get_text(strip=True) if title_el else ""
        href_el = it.select_one("a")
        href = href_el.get("href") if href_el else None
        if href and href.startswith("//"):
            href = "https:" + href
        heat_el = it.select_one(".HotItem-metrics")
        heat = None
        if heat_el:
            digits = re.sub(r"[^\d]", "", heat_el.get_text(strip=True))
            heat = int(digits) if digits.isdigit() else None
        if not title:
            continue
        rank += 1
        cat = guess_category(title, None)
        out.append(HotItem(now_iso, "Zhihu", rank, title, href, heat, None, cat))
    return out

def fetch_zhihu_hot_json_fallback(session: requests.Session) -> List[HotItem]:
    url = "https://www.zhihu.com/api/v3/feed/topstory/hot-lists/total"
    params = {"limit": "50", "desktop": "true"}
    resp = session.get(url, params=params, timeout=TIMEOUT)
    resp.raise_for_status()
    data = resp.json()
    items = data.get("data", []) or []
    now_iso = dt.datetime.now(UTC).isoformat()
    out: List[HotItem] = []
    rank = 0
    for it in items[:30]:
        target = it.get("target") or {}
        title = target.get("title") or target.get("excerpt_title") or ""
        url_token = target.get("id") or target.get("url_token")
        link = target.get("url") or (f"https://www.zhihu.com/question/{url_token}" if url_token else None)
        metrics = target.get("metrics_area") or {}
        heat_str = ""
        if isinstance(metrics, dict):
            heat_str = metrics.get("text", "")
        digits = re.sub(r"[^\d]", "", str(heat_str))
        heat = int(digits) if digits.isdigit() else None
        if not title:
            continue
        rank += 1
        cat = guess_category(title, None)
        out.append(HotItem(now_iso, "Zhihu", rank, title, link, heat, None, cat))
    return out

def fetch_zhihu_hot() -> List[HotItem]:
    s = _zhihu_session()
    try:
        s.get("https://www.zhihu.com/", timeout=TIMEOUT)
    except Exception:
        pass
    try:
        return fetch_zhihu_hot_html(s)
    except requests.HTTPError as e:
        if e.response is not None and e.response.status_code in (403, 429):
            try:
                return fetch_zhihu_hot_json_fallback(s)
            except Exception as ee:
                raise ee
        raise
    except Exception:
        return fetch_zhihu_hot_json_fallback(s)

def run_once(enable_weibo=True, enable_bili=True, enable_zhihu=True) -> Dict[str, List[HotItem]]:
    results: Dict[str, List[HotItem]] = {}
    if enable_weibo:
        try:
            results["Weibo"] = fetch_weibo_hot()
        except Exception as e:
            print(f"[warn] Weibo fetch failed: {e}", file=sys.stderr)
            results["Weibo"] = []
    if enable_bili:
        try:
            results["Bilibili"] = fetch_bilibili_rank()
        except Exception as e:
            print(f"[warn] Bilibili fetch failed: {e}", file=sys.stderr)
            results["Bilibili"] = []
    if enable_zhihu:
        try:
            results["Zhihu"] = fetch_zhihu_hot()
        except Exception as e:
            print(f"[warn] Zhihu fetch failed: {e}", file=sys.stderr)
            results["Zhihu"] = []

    flat = [x for lst in results.values() for x in lst]
    if flat:
        ensure_db()
        insert_db(flat)
        append_csv(flat)
        snap = write_json(flat)
        print(f"[ok] Saved {len(flat)} rows → CSV/SQLite/JSON\nLatest JSON: {snap}")
    else:
        print("[info] No data saved (all fetchers failed).")
    return results

def main():
    parser = argparse.ArgumentParser(description="Hotlist One-Stop Tool")
    parser.add_argument("--once", action="store_true", help="Run once and exit")
    parser.add_argument("--no-weibo", action="store_true")
    parser.add_argument("--no-bilibili", action="store_true")
    parser.add_argument("--no-zhihu", action="store_true")
    args = parser.parse_args()

    enable_weibo = not args.no_weibo
    enable_bili = not args.no_bilibili
    enable_zhihu = not args.no_zhihu

    run_once(enable_weibo, enable_bili, enable_zhihu)

if __name__ == "__main__":
    main()
