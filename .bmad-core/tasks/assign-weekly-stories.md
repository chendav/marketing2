# Assign Weekly Stories Task

## 目标
为本周生成并分配Stories队列给各个执行Agent，确保任务清晰、依赖明确、时间合理。

## 输入要求
- 作战画布当前状态
- 本周目标(用户获取数量、关键里程碑)
- 各Agent当前负载和能力
- 上周未完成Stories状态

## 执行流程

### 1. 分析当前周目标
```
根据6周计划确定本周重点：
- W1: 地基建设(ICP/LP/Lead Magnet/社群)
- W2: 外联起势(DM+冷邮+公域发帖) - 目标800用户
- W3: 合作分发(微影响者+联名) 
- W4: 节点活动(发布会/研讨会) - 目标2500用户
- W5: 转化拉升(案例+达人渠道)
- W6: 收官冲刺 - 目标5000用户
```

### 2. 生成Stories队列
每个Story必须包含：
- 唯一ID (S-XXX格式)
- 明确Owner (Strategy/Content/Outreach/Community/Partnership/Ops)
- 具体可衡量目标
- 依赖关系 (产物@版本)
- 截止时间
- 优先级 (P0/P1/P2)

### 3. 依赖关系映射
检查并标注：
- LP版本依赖
- Lead Magnet准备状态
- 素材制作进度
- 名单/社群准备情况

### 4. Agent负载平衡
确保：
- 每个Agent任务量合理
- 关键路径上的Agent不过载
- 有应急backup计划

## 输出格式
```json
{
  "week": 2,
  "target_users": 800,
  "stories": [
    {
      "id": "S-001",
      "title": "完成第二周DM外联",
      "owner": "Outreach", 
      "goal": "本周DM 350条，目标回复率≥8%",
      "deps": ["名单@v1.1", "DM模板@v1.0"],
      "due": "2025-08-22",
      "priority": "P0",
      "estimated_hours": 20,
      "success_metric": "DM发送量≥350 && 回复率≥8%"
    },
    {
      "id": "S-002", 
      "title": "X平台话题帖发布",
      "owner": "Content",
      "goal": "发布12条话题帖，目标转化率≥5%",
      "deps": ["话题研究@v1.0", "LP@v1.2"],
      "due": "2025-08-21",
      "priority": "P0", 
      "estimated_hours": 15,
      "success_metric": "发帖量≥12 && LP点击率≥5%"
    }
  ],
  "dependencies": {
    "LP@v1.2": ["S-001", "S-002", "S-005"],
    "名单@v1.1": ["S-001", "S-003"]
  },
  "risks": [
    {
      "story_id": "S-001",
      "risk": "名单质量可能影响回复率",
      "mitigation": "准备备用名单，调整DM文案"
    }
  ]
}
```

## 检查清单
- [ ] 所有Stories有明确Owner
- [ ] 依赖关系无循环
- [ ] 时间分配现实可行
- [ ] 成功指标可量化
- [ ] 风险已识别并有缓解方案
- [ ] Agent负载平衡
- [ ] 符合本周里程碑目标