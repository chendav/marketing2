# BMad 执行层工作流程集成配置
*基于完整BMad系统架构v3.0*

## 🔄 完整工作流程顺序

### 阶段1: 用户输入接收
**触发Agent**: 无 - 直接用户交互
- 用户提供项目基本信息
- 项目目标和需求说明
- 时间周期和资源约束

### 阶段2: BMad营销策略层分析 (必须完成全部6个Stage)
**触发Agent**: BMad营销策略专家团队
```
完整工作顺序：
1. 营销策略专家 (01_marketing_strategy_expert) - Stage 1 战略分析
2. 品牌传播专家 (05_brand_communication_expert) - Stage 2 品牌定位  
3. 内容营销专家 (03_content_marketing_expert) - Stage 3 病毒内容
4. 社交媒体专家 (02_social_media_expert) - Stage 4 社交媒体
5. 增长黑客专家 (04_growth_hacker_expert) - Stage 5 增长优化
6. 整合执行总监 (06_integrated_execution_director) - Stage 6 整合执行
```

**输出文件**:
- `BMad_Projects/[PROJECT]/marketing_strategy/stage1_strategic_analysis/`
- `BMad_Projects/[PROJECT]/marketing_strategy/stage2_brand_positioning/`
- `BMad_Projects/[PROJECT]/marketing_strategy/stage3_viral_content/`
- `BMad_Projects/[PROJECT]/marketing_strategy/stage4_social_media/`
- `BMad_Projects/[PROJECT]/marketing_strategy/stage5_growth_hacking/`
- `BMad_Projects/[PROJECT]/marketing_strategy/stage6_integrated_execution/`

### 阶段3: BMad视频制作层 (可选)
**触发Agent**: BMad Video Orchestrator
```
视频制作工作顺序：
1. 创意构思 (creative-brainstormer) - Stage 7.1 创意基础
2. 剧本创作 (script-writer) - Stage 7.2 剧本制作
3. 镜头设计 (script-to-shot-converter) - Stage 7.3 镜头蓝图
4. 灯光设计 (lighting-scene-analyzer) - Stage 7.4 灯光方案
5. VEO3制作 (veo3-director-agent) - Stage 7.5 AI视频生成文件
```

**输出文件**:
- `BMad_Projects/[PROJECT]/video_production/`

### 阶段4: 执行层启动
**触发Agent**: Marketing Commander (营销指挥官)

**输入依赖**:
```yaml
required_inputs:
  - bmad_stage1_strategic_analysis: "strategic_analysis_[PROJECT]_[DATE].md"
  - bmad_stage2_brand_positioning: "brand_positioning_[PROJECT]_[DATE].md"
  - bmad_stage3_viral_content: "viral_content_[PROJECT]_[DATE].md"
  - bmad_stage4_social_media: "social_media_[PROJECT]_[DATE].md"
  - bmad_stage5_growth_hacking: "growth_hacking_[PROJECT]_[DATE].md"
  - bmad_stage6_integrated_execution: "integrated_execution_[PROJECT]_[DATE].md"
  - bmad_stage7_video_production: "video_production文件包 (可选)"
  - battle_canvas: "作战地图.md - 6周执行框架"
  - project_config: "项目配置和状态验证"
```

**执行职责**:
- 读取BMad战略层所有输出文件 (Stage 1-6)
- 读取BMad视频制作层输出文件 (Stage 7, 如有)
- 基于作战地图制定6周执行计划
- 协调8个execution agents并行工作

**8个Execution Agents**:
```
1. Strategy/PMM Agent - 基于BMad策略细化执行策略
2. Content Producer - 生产内容素材和二创拆分
3. LP&Tracking Engineer - 搭建技术基础设施
4. Outreach Specialist - 执行外联获客活动
5. Community Manager - 运营用户社群激活
6. Partnerships Manager - 管理合作关系
7. Analytics Specialist - 数据分析和优化
8. Marketing Commander - 协调所有上述agents
```

### 阶段5: 最终交付集成
**触发Agent**: Project Delivery Coordinator
- 整合所有工作流程输出
- 生成完整执行操作指南

**输出文件**:
- `BMad_Projects/[PROJECT]/final_delivery/project_execution_guide.md`

## ⚠️ 关键约束条件

### 工作流程严格顺序
```
用户输入 
  ↓
BMad营销策略层分析 (Stage 1-6, 必须完整完成)
  ↓
BMad视频制作层 (Stage 7, 可选)  
  ↓  
Marketing Commander启动 (基于所有BMad输出)
  ↓
8个Execution Agents并行执行
  ↓
Project Delivery Coordinator整合交付
```

### Marketing Commander启动条件
**必须满足以下条件才能启动**:
1. ✅ BMad Stage 1 完成：战略基础分析
2. ✅ BMad Stage 2 完成：品牌定位与传播
3. ✅ BMad Stage 3 完成：病毒式内容营销
4. ✅ BMad Stage 4 完成：社交媒体运营
5. ✅ BMad Stage 5 完成：增长黑客优化
6. ✅ BMad Stage 6 完成：整合执行计划
7. ⚪ BMad Stage 7 完成：视频制作工作流 (可选)
8. ✅ 所有BMad战略层文件已保存到指定位置
9. ✅ 作战地图.md文件可访问
10. ✅ 项目配置标记marketing_strategy_completed=true

### BMad战略一致性检查
**所有Execution Agents必须通过以下检查**:
- 严格遵循BMad原有用户定位
- 核心价值主张保持一致
- 市场定位策略不偏离
- 所有输出内容符合BMad品牌调性

## 📋 启动检查清单

### BMad战略层完成确认
- [ ] `marketing_strategy/stage1_strategic_analysis/` 文件存在
- [ ] `marketing_strategy/stage2_brand_positioning/` 文件存在  
- [ ] `marketing_strategy/stage6_integrated_execution/` 文件存在
- [ ] 所有战略文件包含完整的用户定位分析
- [ ] 核心价值主张明确定义

### Marketing Commander启动准备
- [ ] 作战地图.md 已读取
- [ ] BMad战略结果已导入
- [ ] 8个execution agents配置已验证
- [ ] 项目文件结构已创建
- [ ] 协作接口测试通过

### 质量保证机制
- [ ] 所有execution agents严格遵循BMad策略
- [ ] 跨agent协作接口正常工作
- [ ] 数据流和依赖关系清晰
- [ ] 里程碑追踪系统已建立

## 🚨 常见错误和修正

### ❌ 错误: 直接启动Marketing Commander
**问题**: 跳过BMad战略层分析，直接让Marketing Commander处理用户输入
**修正**: 必须先完成BMad战略层分析，再启动执行层

### ❌ 错误: Execution Agents策略偏离
**问题**: Execution agents生成的策略与BMad原有定位不一致
**修正**: 检查strict_bmad_alignment约束是否正确配置

### ❌ 错误: 文件路径不匹配
**问题**: Marketing Commander无法读取BMad战略层输出文件
**修正**: 确认文件保存到标准BMad项目结构中

## 📁 标准文件结构

```
BMad_Projects/[PROJECT_NAME]/
├── marketing_strategy/              # BMad战略层输出
│   ├── stage1_strategic_analysis/
│   ├── stage2_brand_positioning/
│   └── stage6_integrated_execution/
├── execution_deliverables/          # 执行层输出
│   ├── marketing_commander/
│   ├── strategy_pmm/
│   ├── content_producer/
│   ├── lp_tracking/
│   ├── outreach/
│   ├── community/
│   ├── partnerships/
│   └── analytics/
└── final_delivery/                  # 最终交付
    └── project_execution_guide.md
```

## 🎯 成功标准

### 完整工作流程成功标准
1. **战略一致性**: 执行层严格遵循BMad战略层分析结果
2. **协作有效性**: 8+1 agents协作无缝，依赖关系清晰
3. **交付完整性**: 最终输出包含完整可执行的操作指南
4. **质量保证**: 所有输出通过BMad策略一致性检查

### 里程碑验收标准
- **W2**: 800个用户 - 各execution agents基础设施就位
- **W4**: 2500个用户 - 各渠道协同效应显现  
- **W6**: 5000个用户 - 完整营销机器稳定运行

---

**关键提醒**: 绝不允许跳过BMad战略层直接启动执行层！这是系统架构的核心约束。