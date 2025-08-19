# 作战画布状态跟踪

基于 `作战地图.md` 的实时状态跟踪和版本管理。

## 当前状态概览

### 北极星指标
- **目标**: 6周内获取5,000名合格种子用户
- **当前累计**: {{current_total_users}}
- **完成率**: {{completion_percentage}}%
- **当前周**: W{{current_week}}

### 里程碑跟踪
| 周次 | 目标用户数 | 实际达成 | 达成率 | 状态 | 风险等级 |
|------|------------|----------|--------|------|----------|
| W2   | 800        | {{w2_actual}} | {{w2_rate}}% | {{w2_status}} | {{w2_risk}} |
| W4   | 2,500      | {{w4_actual}} | {{w4_rate}}% | {{w4_status}} | {{w4_risk}} |
| W6   | 5,000      | {{w6_actual}} | {{w6_rate}}% | {{w6_status}} | {{w6_risk}} |

## ICP & JTBD 状态

### 目标客户画像 (已确认)
- **ICP-1**: {{icp_1_definition}}
- **ICP-2**: {{icp_2_definition}}  
- **ICP-3**: {{icp_3_definition}}

### 核心痛点优先级
1. {{pain_point_1}} - 验证状态: {{validation_1}}
2. {{pain_point_2}} - 验证状态: {{validation_2}}
3. {{pain_point_3}} - 验证状态: {{validation_3}}

### JTBD语句
> 当我想要 **{{desired_outcome}}** 时，我希望 **{{minimal_friction_path}}**，这样我可以 **{{business_benefit}}**。

## 价值主张 & CTA

### 核心承诺
> *For* **{{target_audience}}** *who struggle with* **{{pain_point}}**, *we provide* **{{solution}}** *that delivers* **{{quantified_result}}** *in* **{{timeframe}}** *without* **{{common_cost}}**。

### 转化指标
- **首要CTA**: {{primary_cta}}
- **Lead Magnet**: {{lead_magnet_type}}
- **目标转化率**: ≥30%
- **当前转化率**: {{current_conversion_rate}}%

## 渠道实验状态

### 当前测试圈 (本周测试3-4个)
| 渠道 | 假设 | 样本目标 | CPL目标 | 当前CPL | 状态 | 决策 |
|------|------|----------|---------|---------|------|------|
| {{channel_1}} | {{hypothesis_1}} | {{sample_1}} | ${{cpl_target_1}} | ${{cpl_actual_1}} | {{status_1}} | {{decision_1}} |
| {{channel_2}} | {{hypothesis_2}} | {{sample_2}} | ${{cpl_target_2}} | ${{cpl_actual_2}} | {{status_2}} | {{decision_2}} |
| {{channel_3}} | {{hypothesis_3}} | {{sample_3}} | ${{cpl_target_3}} | ${{cpl_actual_3}} | {{status_3}} | {{decision_3}} |

### 主力渠道 (内圈)
- **渠道1**: {{main_channel_1}} - 表现: {{performance_1}}
- **渠道2**: {{main_channel_2}} - 表现: {{performance_2}}

### 决策阈值触发
- **止损线**: CPL > 目标×1.5持续3天 → 降频/停
- **加注线**: CPL < 目标×0.7持续2天 → 加倍资源

## 核心产物版本状态

### 产物版本清单
| 产物 | 当前版本 | 状态 | 负责人 | 下次更新 |
|------|----------|------|---------|----------|
| LP (Landing Page) | {{lp_version}} | {{lp_status}} | {{lp_owner}} | {{lp_next_update}} |
| Lead Magnet | {{lm_version}} | {{lm_status}} | {{lm_owner}} | {{lm_next_update}} |
| 邮件序列 | {{email_version}} | {{email_status}} | {{email_owner}} | {{email_next_update}} |
| 社群套件 | {{community_version}} | {{community_status}} | {{community_owner}} | {{community_next_update}} |
| 联盟计划 | {{partnership_version}} | {{partnership_status}} | {{partnership_owner}} | {{partnership_next_update}} |
| 数据看板 | {{dashboard_version}} | {{dashboard_status}} | {{dashboard_owner}} | {{dashboard_next_update}} |

## AARRR指标当前状态

| 层级 | 指标 | 本周目标 | 当前值 | 达成率 | Owner | 状态 |
|------|------|----------|---------|---------|-------|------|
| Acquisition | UV/CPL | {{uv_target}}/≤${{cpl_target}} | {{uv_actual}}/${{cpl_actual}} | {{acq_rate}}% | Growth | {{acq_status}} |
| Activation | LP转化率/核心动作率 | ≥30%/≥40% | {{lp_conv}}%/{{action_rate}}% | {{act_rate}}% | Product | {{act_status}} |
| Retention | W1/W2留存 | ≥35%/≥25% | {{w1_retention}}%/{{w2_retention}}% | {{ret_rate}}% | Product | {{ret_status}} |
| Referral | 邀请率/K因子 | ≥10%/0.15 | {{invite_rate}}%/{{k_factor}} | {{ref_rate}}% | Community | {{ref_status}} |
| Revenue | 首单转化/ARPU | {{conv_target}}%/${{arpu_target}} | {{conv_actual}}%/${{arpu_actual}} | {{rev_rate}}% | PMM | {{rev_status}} |

## PMF监测 (40%法则)

### 当前PMF状态
- **样本量**: {{pmf_sample_size}} (目标≥200)
- **"非常失望"比例**: {{very_disappointed_percent}}%
- **PMF达成状态**: {{pmf_status}}

### 关键洞察
- **最爱功能**: {{top_feature}}
- **主要阻碍**: {{main_blocker}}
- **替代方案**: {{alternatives}}

## 风险状态评估

### Top-5风险跟踪
| 风险 | 当前状态 | 影响程度 | 缓解措施 | 负责人 | 截止时间 |
|------|----------|----------|----------|---------|----------|
| 触达不足 | {{risk_1_status}} | {{risk_1_impact}} | {{mitigation_1}} | {{owner_1}} | {{due_1}} |
| 转化不佳 | {{risk_2_status}} | {{risk_2_impact}} | {{mitigation_2}} | {{owner_2}} | {{due_2}} |
| 激活低 | {{risk_3_status}} | {{risk_3_impact}} | {{mitigation_3}} | {{owner_3}} | {{due_3}} |
| 审核合规 | {{risk_4_status}} | {{risk_4_impact}} | {{mitigation_4}} | {{owner_4}} | {{due_4}} |
| 数据失真 | {{risk_5_status}} | {{risk_5_impact}} | {{mitigation_5}} | {{owner_5}} | {{due_5}} |

## 增长飞轮状态

### 飞轮健康度
- **内容/合作 → LP转化**: {{funnel_1}}% (目标≥30%)
- **LP → 激活**: {{funnel_2}}% (目标≥40%)  
- **激活 → 分享**: {{funnel_3}}% (目标≥10%)
- **分享 → K因子**: {{k_factor_current}} (目标≥0.15)

### 阈值修复优先级
1. {{bottleneck_1}} - 状态: {{bottleneck_1_status}}
2. {{bottleneck_2}} - 状态: {{bottleneck_2_status}}
3. {{bottleneck_3}} - 状态: {{bottleneck_3_status}}

## 更新记录

### 最近更新
- **{{last_update_date}}**: {{last_update_description}}
- **{{previous_update_date}}**: {{previous_update_description}}

### 下次计划更新
- **日期**: {{next_update_date}}
- **重点**: {{next_update_focus}}
- **负责人**: {{next_update_owner}}