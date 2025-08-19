
# Hotlist One-Stop Tool（本地版，更新）

**特性**：
- 微博：**官方 JSON 接口优先**（`/ajax/side/hotSearch`），失败再回退 HTML（会把原始 HTML 存到 `data/debug/weibo_hot.html` 用于排查）
- 知乎：HTML（带防 403 头）→ JSON 接口兜底；支持 `ZHIHU_COOKIE` 环境变量
- B站：公开 JSON 接口
- 统一输出：`data/hotlist_latest.json`（**按平台→类目分组**，直接给 Agent 用），同时累计 `hotlist.sqlite` 和 `hotlist.csv`

## 安装
```bash
pip install -r requirements.txt
```

## 运行
```bash
python hotlist_tool.py --once
# 可选禁用某来源
python hotlist_tool.py --once --no-zhihu
```

## 环境变量（可选）
```powershell
# PowerShell
$env:ZHIHU_COOKIE="z_c0=...; d_c0=...;"
$env:SCRAPER_UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) ..."
$env:SCRAPER_TIMEOUT="20"
```
```bash
# macOS/Linux
export ZHIHU_COOKIE='z_c0=...; d_c0=...;'
export SCRAPER_UA='Mozilla/5.0 ...'
export SCRAPER_TIMEOUT=20
```

## 输出文件
- `data/hotlist_latest.json`：给 Agent 直接读取
- `data/hotlist_YYYYMMDD_HHMMSS.json`：每次快照
- `data/hotlist.sqlite` / `data/hotlist.csv`：历史累计
- `data/debug/*.html`：调试原始页面

## JSON 结构（示例）
```json
{
  "generated_at_utc": "2025-08-15T02:31:50+00:00",
  "summary": {
    "Weibo": {"娱乐": 6, "科技": 2},
    "Bilibili": {"游戏": 7},
    "Zhihu": {"社会": 5, "教育": 2}
  },
  "data": {
    "Weibo": {
      "娱乐": [
        {"rank": 1, "title": "…", "url": "…", "heat": 123456, "tag": "热"},
        ...
      ]
    }
  }
}
```

## 合规与频率
- 请遵守各站点使用条款，建议低频（每日或每周）。
