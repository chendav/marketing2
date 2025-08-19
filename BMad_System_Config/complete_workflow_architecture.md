# BMad完整工作流程架构
*统一的系统架构和Agent协调机制*
*版本：v3.0 - 2025-08-17*

## 🏗️ 系统总览

### 三层架构设计
```
用户输入
    ↓
【BMad战略层】6个营销策略阶段 (Stages 1-6)
    ↓
【BMad视频层】视频制作工作流 (Stage 7)
    ↓
【执行层】8+1 Agents执行系统
    ↓
【交付层】项目交付协调
```

## 📋 完整工作流程定义

### Layer 1: BMad营销战略层 (必须完整完成)

#### Stage 1: 战略基础分析
**Agent**: `01_marketing_strategy_expert.md`
**输入**: 用户项目信息
**输出**: `strategic_analysis_[PROJECT]_[DATE].md`
**职责**: 市场分析、竞争格局、用户画像、价值主张
**🔍 强制流程**: 必须先完成用户深度沟通，收集产品核心信息、商业模式、市场认知、约束条件后才能制定战略

#### Stage 2: 品牌定位与传播  
**Agent**: `05_brand_communication_expert.md`
**输入**: Stage 1 输出
**输出**: `brand_positioning_[PROJECT]_[DATE].md`
**职责**: 品牌定位、视觉识别、信息框架、传播策略
**🔍 确认点A**: 市场策略方向确认 (暂停等待用户确认)

#### Stage 3: 病毒式内容营销
**Agent**: `03_content_marketing_expert.md`
**输入**: Stage 1,2 输出
**输出**: `viral_content_[PROJECT]_[DATE].md`
**职责**: 内容策略、病毒机制、情绪触发、传播设计

#### Stage 4: 社交媒体运营
**Agent**: `02_social_media_expert.md`
**输入**: Stage 1,2,3 输出
**输出**: `social_media_[PROJECT]_[DATE].md`
**职责**: 平台策略、社群建设、KOL合作、互动运营
**🔍 确认点D**: 社交媒体策略确认 (暂停等待用户确认)

#### Stage 5: 增长黑客优化
**Agent**: `04_growth_hacker_expert.md`
**输入**: Stage 1,2,3,4 输出
**输出**: `growth_hacking_[PROJECT]_[DATE].md`
**职责**: 转化漏斗、增长机制、数据驱动、实验设计

#### Stage 6: 整合执行计划
**Agent**: `06_integrated_execution_director.md`
**输入**: Stage 1-5 全部输出
**输出**: `integrated_execution_[PROJECT]_[DATE].md`
**职责**: 策略整合、执行规划、资源配置、团队协作

### Layer 2: BMad视频制作层 (Stage 7)

#### Stage 7: 视频制作工作流
**Orchestrator**: `bmad-video-orchestrator.md`
**输入**: BMad营销策略层全部输出 (Stage 1-6)
**输出**: 完整视频制作文件包

**子阶段**:
- Stage 7.1: 创意构思 (`creative-brainstormer.md`)
  **🔍 确认点B**: 创意方向确认 (暂停等待用户确认)
- Stage 7.2: 剧本创作 (`script-writer.md`)
  **🔍 确认点C**: 剧本内容确认 (暂停等待用户确认)
- Stage 7.3: 镜头设计 (`script-to-shot-converter.md`)
- Stage 7.4: 灯光设计 (`lighting-scene-analyzer.md`)
- Stage 7.5: VEO3制作 (`veo3-director-agent.md`)

### Layer 3: 执行层 (8+1 Agent系统)

#### Marketing Commander (协调中心)
**Agent**: `marketing-commander.md`
**输入**: 
- BMad营销策略层全部输出 (Stage 1-6)
- BMad视频制作层输出 (Stage 7)
- 作战地图.md (6周执行框架)

**职责**: 协调8个执行agents，制定执行计划，跟踪里程碑

#### 8个执行Agents
1. **Strategy/PMM Agent** (`strategy-pmm.md`)
2. **Content Producer** (`content-producer.md`)
3. **LP&Tracking Engineer** (`lp-tracking-engineer.md`)
4. **Outreach Specialist** (`outreach-specialist.md`)
5. **Community Manager** (`community-manager.md`)
6. **Partnerships Manager** (`partnerships-manager.md`)
7. **Analytics Specialist** (`analytics-specialist.md`)
8. **Marketing Commander** (协调角色)

### Layer 4: 交付层

#### Project Delivery Coordinator
**Agent**: `project-delivery-coordinator.md`
**输入**: 所有工作层的输出
**输出**: 完整项目执行操作指南

## 🔄 工作流程执行顺序

### 阶段1: 用户需求接收
```
用户提供项目信息 → 启动BMad营销策略层
```

### 阶段2: BMad营销策略层 (必须按序执行)
```
Stage 1 → Stage 2 → Stage 3 → Stage 4 → Stage 5 → Stage 6
(每个stage必须完成才能进入下一个)
```

### 阶段3: BMad视频制作层 (可选)
```
Stage 7: 基于营销策略输出制作视频内容
```

### 阶段4: 执行层启动
```
Marketing Commander 读取所有BMad输出 + 作战地图
↓
协调8个执行agents并行工作
↓
基于6周里程碑执行计划
```

### 阶段5: 最终交付
```
Project Delivery Coordinator 整合所有输出
↓
生成完整项目执行操作指南
```

## ⚠️ 关键约束条件

### 1. 严格工作流程顺序
❌ **禁止跳过**: 不允许跳过BMad营销策略层直接启动执行层
❌ **禁止并行**: BMad营销策略层的6个stage必须按序执行
❌ **禁止策略偏离**: 执行层必须严格遵循BMad策略层的输出

### 2. 启动条件检查
**Marketing Commander启动前必须确认**:
- [ ] Stage 1-6 全部完成
- [ ] 所有BMad策略文件存在且可访问
- [ ] 作战地图.md 已读取
- [ ] 8个执行agents配置验证通过

### 3. 数据流完整性
**每个阶段必须确保**:
- [ ] 输入文件完整性验证
- [ ] 输出文件按标准格式保存
- [ ] 项目配置文件实时更新
- [ ] 下一阶段输入依赖满足

## 📁 标准文件结构

```
BMad_Projects/[PROJECT_NAME]/
├── marketing_strategy/                    # BMad营销策略层输出
│   ├── stage1_strategic_analysis/
│   ├── stage2_brand_positioning/
│   ├── stage3_viral_content/
│   ├── stage4_social_media/
│   ├── stage5_growth_hacking/
│   └── stage6_integrated_execution/
│
├── video_production/                      # BMad视频制作层输出
│   ├── creative-brainstormer/
│   ├── script-writer/
│   ├── script-to-shot-converter/
│   ├── lighting-scene-analyzer/
│   └── veo3-director-agent/
│
├── execution_deliverables/                # 执行层输出
│   ├── marketing_commander/
│   ├── strategy_pmm/
│   ├── content_producer/
│   ├── lp_tracking/
│   ├── outreach/
│   ├── community/
│   ├── partnerships/
│   └── analytics/
│
├── final_delivery/                        # 最终交付
│   └── project_execution_guide.md
│
└── project_config.json                    # 项目配置
```

## 🔧 Agent配置验证清单

### BMad营销策略Agents (6个)
- [ ] `01_marketing_strategy_expert.md` - 输入/输出/文件路径配置正确
- [ ] `02_social_media_expert.md` - 依赖前置stage配置正确
- [ ] `03_content_marketing_expert.md` - 依赖前置stage配置正确
- [ ] `04_growth_hacker_expert.md` - 依赖前置stage配置正确
- [ ] `05_brand_communication_expert.md` - 依赖前置stage配置正确
- [ ] `06_integrated_execution_director.md` - 整合所有前置stage

### BMad视频制作Agents (6个)
- [ ] `bmad-video-orchestrator.md` - 营销策略输入接口配置
- [ ] `creative-brainstormer.md` - 营销策略依赖配置
- [ ] `script-writer.md` - 创意基础输入配置
- [ ] `script-to-shot-converter.md` - 剧本输入配置
- [ ] `lighting-scene-analyzer.md` - 镜头设计输入配置
- [ ] `veo3-director-agent.md` - 灯光设计输入配置

### 执行层Agents (8+1个)
- [ ] `marketing-commander.md` - BMad全部输出+作战地图输入配置
- [ ] `strategy-pmm.md` - BMad策略对齐约束配置
- [ ] `content-producer.md` - BMad策略对齐约束配置
- [ ] `lp-tracking-engineer.md` - 技术实现配置
- [ ] `outreach-specialist.md` - BMad策略对齐约束配置
- [ ] `community-manager.md` - BMad策略对齐约束配置
- [ ] `partnerships-manager.md` - BMad策略对齐约束配置
- [ ] `analytics-specialist.md` - 数据分析配置
- [ ] `project-delivery-coordinator.md` - 全流程整合配置

### 协调Agents (2个)
- [ ] `bmad-video-orchestrator.md` - 视频制作流程协调
- [ ] `project-delivery-coordinator.md` - 最终交付协调

## 📊 质量保证机制

### 1. 阶段门控检查
每个stage完成后必须通过检查才能进入下一阶段：
- 输出文件完整性检查
- 文档质量和内容完整性检查
- 依赖关系满足检查
- 项目配置状态更新检查

### 2. 跨层一致性验证
- BMad策略层与视频制作层的品牌一致性
- 视频制作层与执行层的策略一致性
- 执行层与BMad策略层的目标一致性

### 3. 执行层BMad对齐验证
- 严格遵循BMad原有用户定位
- 核心价值主张保持一致
- 市场定位策略不偏离
- 所有输出内容符合BMad品牌调性

## 🚀 系统启动指令

### 启动BMad营销策略层
```
/bmad-start-marketing-strategy [PROJECT_NAME]
→ 启动Stage 1: 战略基础分析
```

### 启动BMad视频制作层 (策略层完成后)
```
/bmad-start-video-production [PROJECT_NAME]
→ 启动Stage 7: 视频制作工作流
```

### 启动执行层 (策略层+视频层完成后)
```
/bmad-start-execution [PROJECT_NAME]
→ 启动Marketing Commander + 8个执行agents
```

### 启动最终交付 (所有层完成后)
```
/bmad-final-delivery [PROJECT_NAME]  
→ 启动Project Delivery Coordinator整合交付
```

## 📈 成功标准

### 完整工作流程成功标准
1. **策略完整性**: BMad营销策略层6个stage全部完成
2. **内容一致性**: 视频制作层与营销策略完全对齐
3. **执行有效性**: 执行层严格遵循BMad策略输出
4. **交付完整性**: 最终输出包含完整可执行的操作指南

### 系统协调成功标准
1. **数据流畅通**: 各层间数据传递无错误
2. **依赖关系清晰**: 每个agent的输入输出明确
3. **质量控制有效**: 各阶段门控机制正常工作
4. **一致性保证**: BMad策略在整个流程中保持一致

---

**这是BMad系统的完整架构定义，所有Agent配置和工作流程都必须严格遵循此架构。**