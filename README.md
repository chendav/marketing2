# BMad 营销智能代理生态系统

BMad是一个完整的AI驱动营销代理生态系统，专为品牌营销策略制定、视频内容制作和社交媒体内容创作而设计。

## 📁 项目结构

### 🤖 BMad_Agents/ - AI代理配置
```
BMad_Agents/
├── marketing_agents/          # 营销策略专家代理
│   ├── 01_marketing_strategy_expert.md      # 营销策略专家
│   ├── 02_social_media_expert.md           # 社交媒体专家
│   ├── 03_content_marketing_expert.md      # 内容营销专家
│   ├── 04_growth_hacker_expert.md          # 增长黑客专家
│   ├── 05_brand_communication_expert.md    # 品牌传播专家
│   └── 06_integrated_execution_director.md # 整合执行总监
├── video_agents/              # 视频制作专家代理
│   ├── creative-brainstormer.md            # 创意构思师
│   ├── script-writer.md                    # 剧本编剧
│   ├── script-to-shot-converter.md         # 镜头设计师
│   ├── lighting-scene-analyzer.md          # 灯光场景分析师
│   ├── veo3-director-agent.md              # VEO3制作总监
│   └── video-studio-orchestrator.md        # 视频工作室协调器
├── social_content_agents/     # 社交内容专家代理
│   └── social-content-creator.md           # 社交媒体内容创作专家
└── orchestration_agents/      # 协调管理代理
    ├── bmad-video-orchestrator.md          # BMad视频协调器
    └── project-delivery-coordinator.md     # 项目交付协调器
```

### 🗂️ BMad_Projects/ - 项目执行目录
```
BMad_Projects/
└── [PROJECT_NAME]/           # 具体项目文件夹
    ├── marketing_strategy/   # 营销策略输出
    ├── video_production/     # 视频制作资产
    ├── social_content/       # 社交媒体内容
    ├── final_delivery/       # 最终交付文档
    └── project_config.json   # 项目配置文件
```

### 📋 BMad_Templates/ - 模板库
```
BMad_Templates/
├── social_content_templates/ # 社交内容模板
│   ├── douyin_script_template.md           # 抖音脚本模板
│   ├── xiaohongshu_note_template.md        # 小红书笔记模板
│   ├── visual_requirements_template.md     # 视觉需求模板
│   └── content_delivery_package_template.md # 内容发布包模板
├── social_content_tasks/     # 社交内容任务模板
│   ├── create_content_calendar.md          # 内容日历创建任务
│   ├── generate_visual_requirements.md     # 视觉需求生成任务
│   └── create_ai_image_prompts.md          # AI图像提示词创建任务
└── social_content_checklists/ # 质量检查清单
    └── content_quality_checklist.md        # 内容质量检查清单
```

### ⚙️ BMad_System_Config/ - 系统配置
```
BMad_System_Config/
├── BMad_project_file_organization_standard.md # 项目文件组织标准
├── BMad_workflow_integration.md               # 工作流集成指南
├── BMad_Project_Management_Guide.md           # 项目管理指南
├── video_agents_input_flow.md                 # 视频代理输入流程
├── veo3_file_collection_example.md            # VEO3文件收集示例
└── project_manifest_example.json              # 项目配置示例
```

## 🚀 快速开始

### 1. 营销策略制定
使用 `marketing_agents/` 中的代理按顺序执行6阶段营销策略：
1. 战略分析 → 2. 品牌定位 → 3. 病毒内容 → 4. 社交媒体 → 5. 增长黑客 → 6. 整合执行

### 2. 视频内容制作
使用 `video_agents/` 中的代理执行视频制作流水线：
1. 创意构思 → 2. 剧本创作 → 3. 镜头设计 → 4. 灯光设计 → 5. VEO3制作

### 3. 社交媒体内容创作
使用 `social_content_agents/social-content-creator.md` 创作平台特化的社交媒体内容

### 4. 项目交付协调
使用 `orchestration_agents/project-delivery-coordinator.md` 生成完整的项目执行操作指南

## 🎯 核心特性

- **🤖 智能代理协作**：多个专业AI代理协同工作
- **📊 数据驱动决策**：基于用户画像和市场分析的策略制定
- **🎬 专业视频制作**：从创意到VEO3文件的完整视频制作流程
- **📱 平台特化内容**：针对抖音、小红书、微信、微博等平台的差异化内容
- **🎨 AI视觉协作**：自动生成AI图像生成提示词
- **📦 完整交付包**：从策略到执行的完整可操作指南

## 📖 使用指南

1. **项目初始化**：在 `BMad_Projects/` 下创建新项目文件夹
2. **代理协作**：按照工作流顺序调用相应的AI代理
3. **文件管理**：遵循 `BMad_System_Config/` 中的文件组织标准
4. **质量控制**：使用 `BMad_Templates/` 中的检查清单确保输出质量

## 🔧 技术要求

- Claude AI（Sonnet模型）
- 支持中文内容创作
- 文件系统访问权限
- 项目文件夹读写权限

---

**BMad生态系统现已完成整理，所有文件已按功能模块组织，便于管理和使用！** 🎉