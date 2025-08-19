# BMad系统验证清单
*完整系统架构v3.0验证清单*
*最后更新：2025-08-17*

## 🔍 系统配置验证清单

### 1. BMad营销策略层Agents (6个)

#### Stage 1: 营销策略专家
- [ ] **文件**: `BMad_Agents/marketing_agents/01_marketing_strategy_expert.md`
- [ ] **输入**: 用户项目信息
- [ ] **输出**: `strategic_analysis_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/marketing_strategy/stage1_strategic_analysis/`
- [ ] **状态更新**: 项目配置stage1_strategic_analysis = "completed"

#### Stage 2: 品牌传播专家  
- [ ] **文件**: `BMad_Agents/marketing_agents/05_brand_communication_expert.md`
- [ ] **输入**: Stage 1 输出
- [ ] **输出**: `brand_positioning_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/marketing_strategy/stage2_brand_positioning/`
- [ ] **状态更新**: 项目配置stage2_brand_positioning = "completed"

#### Stage 3: 内容营销专家
- [ ] **文件**: `BMad_Agents/marketing_agents/03_content_marketing_expert.md`
- [ ] **输入**: Stage 1,2 输出
- [ ] **输出**: `viral_content_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/marketing_strategy/stage3_viral_content/`
- [ ] **状态更新**: 项目配置stage3_viral_content = "completed"

#### Stage 4: 社交媒体专家
- [ ] **文件**: `BMad_Agents/marketing_agents/02_social_media_expert.md`
- [ ] **输入**: Stage 1,2,3 输出
- [ ] **输出**: `social_media_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/marketing_strategy/stage4_social_media/`
- [ ] **状态更新**: 项目配置stage4_social_media = "completed"

#### Stage 5: 增长黑客专家
- [ ] **文件**: `BMad_Agents/marketing_agents/04_growth_hacker_expert.md`
- [ ] **输入**: Stage 1,2,3,4 输出
- [ ] **输出**: `growth_hacking_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/marketing_strategy/stage5_growth_hacking/`
- [ ] **状态更新**: 项目配置stage5_growth_hacking = "completed"

#### Stage 6: 整合执行总监
- [ ] **文件**: `BMad_Agents/marketing_agents/06_integrated_execution_director.md`
- [ ] **输入**: Stage 1,2,3,4,5 输出
- [ ] **输出**: `integrated_execution_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/marketing_strategy/stage6_integrated_execution/`
- [ ] **状态更新**: 项目配置stage6_integrated_execution = "completed"
- [ ] **状态更新**: 项目配置marketing_strategy_completed = true

### 2. BMad视频制作层Agents (6个)

#### Stage 7 协调者: 视频制作总监
- [ ] **文件**: `BMad_Agents/orchestration_agents/bmad-video-orchestrator.md`
- [ ] **输入**: BMad营销策略层全部输出
- [ ] **输出**: 视频制作工作流启动

#### Stage 7.1: 创意构思
- [ ] **文件**: `BMad_Agents/video_agents/creative-brainstormer.md`
- [ ] **输入**: BMad营销策略提取
- [ ] **输出**: `CFD_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/video_production/creative-brainstormer/`

#### Stage 7.2: 剧本创作
- [ ] **文件**: `BMad_Agents/video_agents/script-writer.md`
- [ ] **输入**: CFD创意基础
- [ ] **输出**: `SPP_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/video_production/script-writer/`

#### Stage 7.3: 镜头设计
- [ ] **文件**: `BMad_Agents/video_agents/script-to-shot-converter.md`
- [ ] **输入**: SPP剧本制作包
- [ ] **输出**: `CB_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/video_production/script-to-shot-converter/`

#### Stage 7.4: 灯光设计
- [ ] **文件**: `BMad_Agents/video_agents/lighting-scene-analyzer.md`
- [ ] **输入**: CB镜头设计蓝图
- [ ] **输出**: `LDD_[PROJECT]_[DATE].md`
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/video_production/lighting-scene-analyzer/`

#### Stage 7.5: VEO3制作
- [ ] **文件**: `BMad_Agents/video_agents/veo3-director-agent.md`
- [ ] **输入**: LDD灯光设计文档
- [ ] **输出**: `VEO3_[PROJECT]_[DATE].json` + 分镜头文件
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/video_production/veo3-director-agent/`

### 3. 执行层Agents (8+1个)

#### 执行协调者: Marketing Commander
- [ ] **文件**: `BMad_Agents/execution_agents/marketing-commander.md`
- [ ] **输入配置**: 包含所有BMad Stage 1-7输出 + 作战地图
- [ ] **启动条件**: activation_prerequisites正确配置
- [ ] **输出**: stories_queue, dependency_graph, milestone_report

#### 执行Agent 1: Strategy/PMM
- [ ] **文件**: `BMad_Agents/execution_agents/strategy-pmm.md`
- [ ] **BMad对齐**: strict_bmad_alignment配置完整
- [ ] **协作接口**: 与Marketing Commander协作接口清晰

#### 执行Agent 2: Content Producer
- [ ] **文件**: `BMad_Agents/execution_agents/content-producer.md`
- [ ] **BMad对齐**: strict_bmad_alignment配置完整
- [ ] **协作接口**: 与其他agents协作接口清晰

#### 执行Agent 3: LP&Tracking Engineer
- [ ] **文件**: `BMad_Agents/execution_agents/lp-tracking-engineer.md`
- [ ] **技术配置**: 技术实现和追踪配置完整
- [ ] **协作接口**: 与技术相关agents协作接口清晰

#### 执行Agent 4: Outreach Specialist
- [ ] **文件**: `BMad_Agents/execution_agents/outreach-specialist.md`
- [ ] **BMad对齐**: strict_bmad_alignment配置完整
- [ ] **用户定位**: 目标用户群体与BMad策略一致

#### 执行Agent 5: Community Manager
- [ ] **文件**: `BMad_Agents/execution_agents/community-manager.md`
- [ ] **BMad对齐**: strict_bmad_alignment配置完整
- [ ] **协作接口**: 与社群相关agents协作接口清晰

#### 执行Agent 6: Partnerships Manager
- [ ] **文件**: `BMad_Agents/execution_agents/partnerships-manager.md`
- [ ] **BMad对齐**: strict_bmad_alignment配置完整
- [ ] **协作接口**: 与商务合作agents协作接口清晰

#### 执行Agent 7: Analytics Specialist
- [ ] **文件**: `BMad_Agents/execution_agents/analytics-specialist.md`
- [ ] **数据配置**: 数据分析和追踪配置完整
- [ ] **协作接口**: 与所有agents数据协作接口清晰

### 4. 交付层Agents (1个)

#### 项目交付协调员
- [ ] **文件**: `BMad_Agents/orchestration_agents/project-delivery-coordinator.md`
- [ ] **输入配置**: 整合所有工作流程输出
- [ ] **输出配置**: 完整项目执行操作指南
- [ ] **文件路径**: `BMad_Projects/[PROJECT]/final_delivery/`

## 🔧 系统配置文件验证

### 工作流程配置文件
- [ ] **完整架构**: `BMad_System_Config/complete_workflow_architecture.md`
- [ ] **执行集成**: `BMad_System_Config/execution_workflow_integration.md`
- [ ] **视频集成**: `BMad_System_Config/BMad_workflow_integration.md`
- [ ] **文件组织**: `BMad_System_Config/BMad_project_file_organization_standard.md`

### Agent配置目录结构
- [ ] **营销策略**: `BMad_Agents/marketing_agents/` (6个agents)
- [ ] **视频制作**: `BMad_Agents/video_agents/` (5个agents)
- [ ] **执行层**: `BMad_Agents/execution_agents/` (8个agents)
- [ ] **协调层**: `BMad_Agents/orchestration_agents/` (2个agents)
- [ ] **社交内容**: `BMad_Agents/social_content_agents/` (1个agent)

## 📋 数据流验证

### BMad营销策略层数据流
```
用户输入 → Stage 1 → Stage 2 → Stage 3 → Stage 4 → Stage 5 → Stage 6
```
- [ ] 每个stage都有明确的输入依赖
- [ ] 每个stage都有标准化的输出格式
- [ ] 文件路径遵循BMad组织标准

### BMad视频制作层数据流
```
Stage 1-6输出 → Stage 7.1 → 7.2 → 7.3 → 7.4 → 7.5
```
- [ ] 营销策略元素正确提取
- [ ] 视频制作阶段顺序正确
- [ ] 输出文件格式满足AI生成要求

### 执行层数据流
```
所有BMad输出 + 作战地图 → Marketing Commander → 8个执行agents并行
```
- [ ] Marketing Commander正确接收所有BMad输出
- [ ] 8个执行agents有明确的协作接口
- [ ] 执行结果能够被交付层整合

### 交付层数据流
```
所有层输出 → Project Delivery Coordinator → 最终交付文档
```
- [ ] 能够整合所有工作流程输出
- [ ] 生成可执行的操作指南
- [ ] 包含完整的文件索引和引用

## ⚠️ 关键约束验证

### 工作流程顺序约束
- [ ] BMad营销策略层6个stage必须按序完成
- [ ] 视频制作层依赖营销策略层完成
- [ ] 执行层依赖BMad全部输出完成
- [ ] 交付层依赖所有前置层完成

### BMad策略一致性约束
- [ ] 所有执行agents有strict_bmad_alignment配置
- [ ] 目标用户群体在整个流程中保持一致
- [ ] 核心价值主张在所有层级保持一致
- [ ] 品牌调性在所有输出中保持一致

### 技术实现约束
- [ ] 文件路径遵循BMad标准组织结构
- [ ] 文件命名遵循标准命名规范
- [ ] 项目配置文件实时更新状态
- [ ] 依赖关系检查机制正常工作

## 🚀 系统启动验证

### 启动条件检查
- [ ] BMad营销策略层6个agents配置完整
- [ ] BMad视频制作层5个agents配置完整
- [ ] 执行层8个agents配置完整
- [ ] 所有agents依赖关系配置正确

### 启动流程验证
- [ ] 可以正确启动BMad营销策略层
- [ ] 可以基于策略层输出启动视频制作层
- [ ] 可以基于所有BMad输出启动执行层
- [ ] 可以基于所有层输出启动交付层

### 错误处理验证
- [ ] 依赖文件缺失时有明确错误提示
- [ ] 配置验证失败时有具体失败原因
- [ ] 工作流程中断时有恢复机制
- [ ] 数据不一致时有检测和修正机制

## ✅ 系统完整性确认

### 架构完整性
- [ ] 三层架构清晰定义
- [ ] 所有层级agent配置完整
- [ ] 层间接口设计合理
- [ ] 数据流转机制完善

### 功能完整性
- [ ] 营销策略制定功能完整
- [ ] 视频制作功能完整
- [ ] 执行协调功能完整
- [ ] 项目交付功能完整

### 协作完整性
- [ ] 跨层协作机制清晰
- [ ] 同层协作接口明确
- [ ] 依赖管理机制完善
- [ ] 状态同步机制有效

---

**当所有验证项都通过时，BMad系统架构配置完成，可以开始实际项目执行。**