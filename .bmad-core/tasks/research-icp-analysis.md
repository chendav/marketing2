# ICP深度分析任务

## 目标
基于用户访谈、市场数据和行为分析，定义清晰的理想客户画像(ICP)，为精准营销提供基础。

## 输入要求
- 用户访谈记录(≥20个样本)
- 现有用户行为数据
- 市场调研笔记
- 竞品用户分析

## 分析维度

### 1. 人口统计学特征
```
- 年龄范围：{{age_range}}
- 职业角色：{{job_role}}
- 工作年限：{{experience_years}}
- 地理位置：{{location}}
- 收入水平：{{income_level}}
- 教育背景：{{education}}
```

### 2. 痛点与需求分析
```
核心痛点识别：
- 痛点1：{{pain_point_1}} - 频次：{{frequency_1}} - 严重度：{{severity_1}}
- 痛点2：{{pain_point_2}} - 频次：{{frequency_2}} - 严重度：{{severity_2}}
- 痛点3：{{pain_point_3}} - 频次：{{frequency_3}} - 严重度：{{severity_3}}

当前解决方案：
- 方案A：{{current_solution_A}} - 满意度：{{satisfaction_A}}
- 方案B：{{current_solution_B}} - 满意度：{{satisfaction_B}}

理想解决方案特征：
- 必备功能：{{must_have_features}}
- 期望功能：{{nice_to_have_features}}
- 使用场景：{{use_scenarios}}
```

### 3. 行为模式分析
```
信息获取行为：
- 主要信息渠道：{{info_channels}}
- 内容偏好：{{content_preferences}}
- 搜索关键词：{{search_keywords}}
- 影响者关注：{{influencers}}

决策流程：
- 问题识别 → {{problem_recognition}}
- 信息搜集 → {{information_search}}
- 方案评估 → {{alternative_evaluation}}
- 购买决策 → {{purchase_decision}}
- 购后行为 → {{post_purchase_behavior}}

购买特征：
- 决策周期：{{decision_cycle}}
- 预算范围：{{budget_range}}
- 决策影响者：{{decision_influencers}}
- 购买触发因素：{{buying_triggers}}
```

### 4. 渠道与触点分析
```
数字化行为：
- 社交媒体使用：{{social_media_usage}}
- 在线时间分布：{{online_time_distribution}}
- 设备使用偏好：{{device_preferences}}
- App使用习惯：{{app_usage_habits}}

线下行为：
- 工作环境：{{work_environment}}
- 同事交流方式：{{colleague_communication}}
- 行业活动参与：{{industry_events}}
- 学习进修习惯：{{learning_habits}}

可触达渠道排序：
1. {{channel_1}} - 覆盖率：{{coverage_1}} - 接受度：{{acceptance_1}}
2. {{channel_2}} - 覆盖率：{{coverage_2}} - 接受度：{{acceptance_2}}
3. {{channel_3}} - 覆盖率：{{coverage_3}} - 接受度：{{acceptance_3}}
```

## 输出格式

### ICP主档案
```json
{
  "primary_icp": {
    "name": "高中体育老师",
    "demographics": {
      "age": "25-45岁",
      "location": "二三线城市",
      "education": "体育专业本科",
      "experience": "3-15年教学经验"
    },
    "psychographics": {
      "values": ["学生成长", "教学效果", "专业发展"],
      "motivations": ["提升教学质量", "减少重复工作", "获得认可"],
      "frustrations": ["数据统计繁琐", "工具不专业", "时间不够用"]
    },
    "pain_points": [
      {
        "pain": "手工统计训练数据耗时费力",
        "severity": 9,
        "frequency": "每周3-5次",
        "current_solution": "Excel手工记录",
        "satisfaction": 3
      }
    ],
    "channels": [
      {
        "channel": "微信教师群",
        "usage": "每日活跃",
        "influence": "高",
        "content_type": "经验分享、工具推荐"
      },
      {
        "channel": "抖音",
        "usage": "晚上7-10点",
        "influence": "中",
        "content_type": "教学技巧、体育器材"
      }
    ],
    "buying_behavior": {
      "budget": "200-500元/年",
      "decision_process": "试用→同事咨询→付费",
      "triggers": ["新学期开始", "重要比赛准备"],
      "cycle": "1-2周考虑期"
    }
  }
}
```

### 细分用户群
```json
{
  "secondary_icps": [
    {
      "name": "青训教练",
      "size": "市场规模30%",
      "priority": "中",
      "key_differences": ["更专业导向", "预算更高", "决策更快"]
    },
    {
      "name": "业余俱乐部教练", 
      "size": "市场规模20%",
      "priority": "低",
      "key_differences": ["兼职性质", "预算敏感", "功能要求简单"]
    }
  ]
}
```

## 验证方法

### 定量验证
- 现有用户数据匹配度分析
- 市场规模和可触达性评估
- 渠道成本效益分析
- 竞争密度评估

### 定性验证
- ICP代表用户深度访谈(≥5个)
- 价值主张共鸣度测试
- 渠道偏好验证
- 消息传递有效性测试

## 成功标准
- [ ] ICP定义具体到可执行营销策略
- [ ] 痛点优先级排序清晰
- [ ] 渠道策略有数据支撑
- [ ] 购买行为模式可预测
- [ ] 至少80%现有用户匹配主要ICP
- [ ] 市场规模和可触达性验证完成