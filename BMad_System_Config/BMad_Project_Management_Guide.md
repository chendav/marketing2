# BMad项目管理完整指南

## 🎯 概述

本指南提供BMad营销策略+视频制作工作流的完整项目管理标准，包括文件组织、团队协作、质量控制和项目交付的全流程管理。

## 📂 项目文件组织架构

### 标准项目结构
```
BMad_Projects/                              # 所有BMad项目的根目录
├── [PROJECT_NAME_1]/                       # 项目1
│   ├── project_config.json                 # 项目配置和状态
│   ├── marketing_strategy/                 # 营销策略团队（6个阶段）
│   │   ├── stage1_strategic_analysis/
│   │   │   ├── strategic_analysis_[PROJECT]_[DATE].md
│   │   │   └── supporting_materials/
│   │   ├── stage2_brand_positioning/
│   │   │   ├── brand_positioning_[PROJECT]_[DATE].md
│   │   │   └── brand_assets/
│   │   ├── stage3_viral_content/
│   │   │   ├── viral_content_[PROJECT]_[DATE].md
│   │   │   └── content_templates/
│   │   ├── stage4_social_media/
│   │   │   ├── social_media_[PROJECT]_[DATE].md
│   │   │   └── platform_strategies/
│   │   ├── stage5_growth_hacking/
│   │   │   ├── growth_hacking_[PROJECT]_[DATE].md
│   │   │   └── experiment_designs/
│   │   └── stage6_integrated_execution/
│   │       ├── integrated_execution_[PROJECT]_[DATE].md
│   │       └── execution_templates/
│   │
│   ├── video_production/                   # 视频制作团队（5个阶段）
│   │   ├── creative_foundation/
│   │   │   ├── CFD_[PROJECT]_[DATE].md
│   │   │   └── creative_references/
│   │   ├── script_development/
│   │   │   ├── SPP_[PROJECT]_[DATE].md
│   │   │   └── script_versions/
│   │   ├── cinematography/
│   │   │   ├── CB_[PROJECT]_[DATE].md
│   │   │   └── shot_references/
│   │   ├── lighting_design/
│   │   │   ├── LDD_[PROJECT]_[DATE].md
│   │   │   └── lighting_references/
│   │   └── veo3_production/
│   │       ├── VEO3_[PROJECT]_[DATE].json
│   │       ├── shot_index.json
│   │       ├── production_guide.md
│   │       └── individual_shots/
│   │
│   ├── integration_reports/                # 团队协作文档
│   │   ├── marketing_video_alignment.md
│   │   ├── video_production_brief.md
│   │   ├── quality_assurance_report.md
│   │   └── project_timeline.md
│   │
│   └── deliverables/                       # 最终交付物
│       ├── final_strategy_package/
│       ├── final_video_assets/
│       └── client_presentation/
│
├── [PROJECT_NAME_2]/                       # 项目2
└── [PROJECT_NAME_N]/                       # 项目N
```

## 🚀 项目生命周期管理

### 1. 项目创建阶段

#### 命令：`/bmad-create-project [PROJECT_NAME]`
```bash
# 自动创建完整项目结构
mkdir -p "BMad_Projects/[PROJECT_NAME]"
create_marketing_folders()
create_video_folders()
create_integration_folders()
create_deliverables_folders()

# 生成项目配置文件
generate_project_config("BMad_Projects/[PROJECT_NAME]/project_config.json")
```

#### 项目配置文件示例
```json
{
  "project_info": {
    "project_name": "趣踢足球",
    "project_type": "marketing_strategy_with_video",
    "creation_date": "2025-08-14",
    "client_info": {
      "client_name": "趣踢科技",
      "industry": "体育科技",
      "project_brief": "业余足球数据平台营销策略"
    }
  },
  
  "workflow_config": {
    "marketing_stages": {
      "stage1": {"status": "pending", "assigned_to": "营销策略专家"},
      "stage2": {"status": "pending", "assigned_to": "品牌传播专家"},
      "stage3": {"status": "pending", "assigned_to": "内容营销专家"},
      "stage4": {"status": "pending", "assigned_to": "社交媒体专家"},
      "stage5": {"status": "pending", "assigned_to": "增长黑客专家"},
      "stage6": {"status": "pending", "assigned_to": "整合执行总监"}
    },
    "video_stages": {
      "creative_foundation": {"status": "pending", "assigned_to": "creative-brainstormer"},
      "script_development": {"status": "pending", "assigned_to": "script-writer"},
      "cinematography": {"status": "pending", "assigned_to": "script-to-shot-converter"},
      "lighting_design": {"status": "pending", "assigned_to": "lighting-scene-analyzer"},
      "veo3_production": {"status": "pending", "assigned_to": "veo3-director-agent"}
    }
  },
  
  "integration_status": {
    "marketing_completed": false,
    "video_completed": false,
    "integration_verified": false,
    "final_delivery_ready": false
  }
}
```

### 2. 营销策略执行阶段（Stage 1-6）

#### 工作流程
```
Stage 1: 营销策略专家 → strategic_analysis_[PROJECT]_[DATE].md
    ↓
Stage 2: 品牌传播专家 → brand_positioning_[PROJECT]_[DATE].md
    ↓
Stage 3: 内容营销专家 → viral_content_[PROJECT]_[DATE].md
    ↓
Stage 4: 社交媒体专家 → social_media_[PROJECT]_[DATE].md
    ↓
Stage 5: 增长黑客专家 → growth_hacking_[PROJECT]_[DATE].md
    ↓
Stage 6: 整合执行总监 → integrated_execution_[PROJECT]_[DATE].md
```

#### 每个阶段的标准操作
1. **读取前置文档**：从项目相对路径读取前面阶段的输出
2. **执行专业工作**：基于前置输入完成本阶段任务
3. **保存主文档**：按标准命名保存到指定文件夹
4. **更新项目状态**：在project_config.json中更新完成状态
5. **准备交接**：在文档中记录文件引用路径

### 3. 视频制作执行阶段（Stage 7.1-7.5）

#### 启动命令：`/bmad-start-video-production [PROJECT_NAME]`

#### 工作流程
```
Stage 7.1: creative-brainstormer → CFD_[PROJECT]_[DATE].md
    ↓
Stage 7.2: script-writer → SPP_[PROJECT]_[DATE].md
    ↓
Stage 7.3: script-to-shot-converter → CB_[PROJECT]_[DATE].md
    ↓
Stage 7.4: lighting-scene-analyzer → LDD_[PROJECT]_[DATE].md
    ↓
Stage 7.5: veo3-director-agent → VEO3_[PROJECT]_[DATE].json + 分镜头文件
```

#### 营销策略集成
每个视频agent都会：
1. **读取营销策略**：从marketing_strategy文件夹提取关键要素
2. **整合品牌要求**：确保视频内容与营销策略一致
3. **验证平台需求**：满足社交媒体投放技术要求
4. **记录引用来源**：在输出文档中记录所有输入文件路径

### 4. 质量控制和验证阶段

#### 验证命令：`/bmad-validate-alignment [PROJECT_NAME]`

#### 质量检查点
1. **营销策略一致性**
   - [ ] 品牌定位对齐度 ≥ 95%
   - [ ] 目标受众匹配度 ≥ 90%
   - [ ] 病毒传播元素完整集成
   - [ ] 平台技术规格100%符合

2. **文档完整性验证**
   - [ ] 所有必需文档已生成
   - [ ] 文件命名符合BMad标准
   - [ ] 项目配置状态正确更新
   - [ ] 文件引用路径完整准确

3. **可执行性验证**
   - [ ] VEO3 JSON文件技术规格正确
   - [ ] 分镜头文件可用于AI生成
   - [ ] 营销执行计划具备可操作性
   - [ ] 团队协作机制清晰明确

## 📊 项目状态监控

### 实时状态查询
#### 命令：`/bmad-project-status [PROJECT_NAME]`

#### 输出示例
```
项目状态报告：趣踢足球
━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 营销策略进度：6/6 完成
✅ Stage 1: 战略基础分析 (已完成)
✅ Stage 2: 品牌定位 (已完成)
✅ Stage 3: 病毒式内容 (已完成)
✅ Stage 4: 社交媒体 (已完成)
✅ Stage 5: 增长黑客 (已完成)
✅ Stage 6: 整合执行 (已完成)

🎬 视频制作进度：3/5 完成
✅ 创意构思 (已完成)
✅ 剧本创作 (已完成)
✅ 镜头设计 (已完成)
🔄 灯光设计 (进行中)
⏳ VEO3制作 (待启动)

📁 项目文件夹：BMad_Projects/趣踢足球
🔗 配置文件：BMad_Projects/趣踢足球/project_config.json
⏱️ 预计完成时间：2天后
```

### 工作流监控指标

#### 营销策略阶段指标
- **完成度**：已完成阶段数 / 总阶段数
- **文档质量**：每个文档的完整性评分
- **时间进度**：实际进度 vs 计划进度
- **协作效率**：阶段间交接顺畅度

#### 视频制作阶段指标
- **策略对齐度**：与营销策略的一致性百分比
- **技术合规性**：文件格式和规格正确性
- **创意质量**：专业评估评分
- **可执行性**：最终输出的实用性

## 🤝 团队协作机制

### 文档交接标准

#### 营销团队内部交接
```markdown
## 交接清单
### 输入文档确认
- [ ] 已读取：[前置阶段文档路径]
- [ ] 已理解：[关键策略要素]
- [ ] 已验证：[输入信息完整性]

### 输出文档交付
- [ ] 主文档：[当前阶段输出路径]
- [ ] 支持材料：[支持文件文件夹]
- [ ] 状态更新：[项目配置更新确认]

### 下阶段准备
- [ ] 关键信息总结：[供下阶段使用的核心要素]
- [ ] 注意事项：[需要特别关注的问题]
- [ ] 优先级指导：[建议的重点方向]
```

#### 营销-视频团队协作
```markdown
## 营销→视频交接包
### 品牌要素提取
- 品牌核心定位：[从Stage 2提取]
- 目标受众画像：[从Stage 1提取]
- 病毒传播机制：[从Stage 3提取]
- 平台投放要求：[从Stage 4提取]
- 执行时间节点：[从Stage 6提取]

### 创意指导方向
- 视觉风格要求：[具体描述]
- 情感基调设定：[情感目标]
- 内容重点强调：[核心信息]
- 技术规格限制：[平台要求]
```

### 版本控制和文档管理

#### 文件命名规范
```
营销策略文档：[stage_name]_[PROJECT_NAME]_[YYYYMMDD].md
视频制作文档：[agent_type]_[PROJECT_NAME]_[YYYYMMDD].md/.json
支持材料：[type]_[description]_[PROJECT_NAME].[ext]
项目配置：project_config.json (固定名称)
```

#### 版本迭代处理
```
如需修订：
- 创建新文件：[original_name]_v2_[DATE]
- 更新项目配置中的文件路径引用
- 在新版本中记录修订原因和变更内容
- 保留旧版本作为历史记录
```

## 📋 最终交付标准

### 完整交付物清单

#### 营销策略包
```
BMad_Projects/[PROJECT]/deliverables/final_strategy_package/
├── 01_strategic_analysis_final.md
├── 02_brand_positioning_final.md
├── 03_viral_content_final.md
├── 04_social_media_final.md
├── 05_growth_hacking_final.md
├── 06_integrated_execution_final.md
├── marketing_strategy_summary.md
└── client_presentation_marketing.pdf
```

#### 视频制作包
```
BMad_Projects/[PROJECT]/deliverables/final_video_assets/
├── CFD_final.md
├── SPP_final.md
├── CB_final.md
├── LDD_final.md
├── VEO3_master_final.json
├── individual_shots/ (所有分镜头文件)
├── production_guide_final.md
└── client_presentation_video.pdf
```

#### 整合交付包
```
BMad_Projects/[PROJECT]/deliverables/client_presentation/
├── bmad_complete_solution.pdf
├── executive_summary.md
├── implementation_timeline.md
├── budget_breakdown.xlsx
├── success_metrics_dashboard.pdf
└── next_steps_action_plan.md
```

### 交付质量标准

#### 文档质量要求
- [ ] **完整性**：所有章节和必需内容完整
- [ ] **一致性**：术语、格式、风格统一
- [ ] **可执行性**：具体、可操作的行动指导
- [ ] **专业性**：符合行业标准和最佳实践

#### 技术质量要求
- [ ] **格式正确**：JSON文件语法正确，可解析
- [ ] **规格合规**：符合VEO3和各平台技术要求
- [ ] **路径准确**：所有文件引用路径正确有效
- [ ] **版本最新**：使用最新版本的所有文档

#### 协作质量要求
- [ ] **策略对齐**：营销和视频团队输出100%对齐
- [ ] **信息传递**：关键信息在团队间完整传递
- [ ] **时间管理**：按计划节点完成各阶段任务
- [ ] **沟通记录**：重要决策和变更有完整记录

## 🔧 常用命令参考

### 项目管理命令
```bash
/bmad-create-project [PROJECT_NAME]          # 创建新项目
/bmad-project-status [PROJECT_NAME]          # 查看项目状态
/bmad-list-projects                          # 列出所有项目
```

### 营销策略命令
```bash
/bmad-start-marketing [PROJECT_NAME]         # 启动营销策略工作流
/bmad-marketing-status [PROJECT_NAME]        # 查看营销进度
```

### 视频制作命令
```bash
/bmad-start-video-production [PROJECT_NAME]  # 启动视频制作工作流
/bmad-video-status [PROJECT_NAME]            # 查看视频制作进度
/bmad-integration-brief [PROJECT_NAME]       # 生成营销-视频集成简报
```

### 质量控制命令
```bash
/bmad-validate-alignment [PROJECT_NAME]      # 验证策略一致性
/bmad-generate-deliverables [PROJECT_NAME]   # 生成最终交付包
/bmad-quality-report [PROJECT_NAME]          # 生成质量评估报告
```

## 🎯 成功实施要点

### 1. 团队培训要求
- 所有agents必须熟悉BMad文件组织标准
- 理解项目配置文件的作用和更新方法
- 掌握标准交接流程和质量检查点
- 熟练使用项目管理命令

### 2. 质量保证机制
- 每阶段完成后立即验证输出质量
- 定期检查项目配置状态同步
- 确保文件路径引用的准确性
- 维护团队间信息传递的完整性

### 3. 持续改进建议
- 收集团队使用反馈，优化工作流程
- 定期审查文件组织结构的合理性
- 更新命令和工具以提高效率
- 建立最佳实践案例库

通过遵循这个完整的项目管理指南，BMad团队能够高效地管理多个项目，确保营销策略和视频制作的无缝协作，最终交付高质量的完整解决方案。