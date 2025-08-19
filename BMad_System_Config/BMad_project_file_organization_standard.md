# BMad工作流项目文件组织标准

## 🎯 设计原则

1. **项目隔离**：每个项目有独立的文件夹
2. **团队协作**：营销团队和视频团队在同一项目文件夹下
3. **结构统一**：所有项目使用相同的文件夹结构
4. **易于管理**：清晰的命名规范和路径约定

## 📂 标准项目文件夹结构

```
BMad_Projects/
├── [PROJECT_NAME_1]/                    # 项目1文件夹
│   ├── project_config.json             # 项目配置文件
│   ├── marketing_strategy/              # 营销策略团队输出
│   │   ├── stage1_strategic_analysis/
│   │   │   ├── strategic_analysis_[PROJECT_NAME]_[DATE].md
│   │   │   └── supporting_materials/
│   │   ├── stage2_brand_positioning/
│   │   │   ├── brand_positioning_[PROJECT_NAME]_[DATE].md
│   │   │   └── brand_assets/
│   │   ├── stage3_viral_content/
│   │   │   ├── viral_content_[PROJECT_NAME]_[DATE].md
│   │   │   └── content_templates/
│   │   ├── stage4_social_media/
│   │   │   ├── social_media_[PROJECT_NAME]_[DATE].md
│   │   │   └── platform_strategies/
│   │   ├── stage5_growth_hacking/
│   │   │   ├── growth_hacking_[PROJECT_NAME]_[DATE].md
│   │   │   └── experiment_designs/
│   │   └── stage6_integrated_execution/
│   │       ├── integrated_execution_[PROJECT_NAME]_[DATE].md
│   │       └── execution_templates/
│   │
│   ├── video_production/                # 视频制作团队输出
│   │   ├── creative_foundation/
│   │   │   ├── CFD_[PROJECT_NAME]_[DATE].md
│   │   │   └── creative_references/
│   │   ├── script_development/
│   │   │   ├── SPP_[PROJECT_NAME]_[DATE].md
│   │   │   └── script_versions/
│   │   ├── cinematography/
│   │   │   ├── CB_[PROJECT_NAME]_[DATE].md
│   │   │   └── shot_references/
│   │   ├── lighting_design/
│   │   │   ├── LDD_[PROJECT_NAME]_[DATE].md
│   │   │   └── lighting_references/
│   │   └── veo3_production/
│   │       ├── VEO3_[PROJECT_NAME]_[DATE].json
│   │       ├── shot_index.json
│   │       ├── production_guide.md
│   │       └── individual_shots/
│   │           ├── shot_01_[description].json
│   │           ├── shot_02_[description].json
│   │           └── ...
│   │
│   ├── social_content/                  # 社交媒体内容创作输出 (新增)
│   │   ├── strategy_input/
│   │   │   ├── brand_guidelines.md
│   │   │   ├── target_audience.md
│   │   │   └── platform_strategy.md
│   │   ├── content_calendar/
│   │   │   ├── monthly_calendar_[YYYYMM].md
│   │   │   ├── weekly_plans/
│   │   │   └── special_campaigns/
│   │   ├── platform_content/
│   │   │   ├── douyin/
│   │   │   ├── xiaohongshu/
│   │   │   ├── wechat/
│   │   │   └── weibo/
│   │   ├── creative_assets/
│   │   │   ├── copywriting_templates/
│   │   │   ├── visual_guidelines/
│   │   │   ├── interaction_templates/
│   │   │   └── trending_elements/
│   │   └── performance_tracking/
│   │       ├── daily_reports/
│   │       ├── weekly_analysis/
│   │       ├── monthly_summary/
│   │       └── optimization_plans/
│   │
│   ├── integration_reports/             # 团队协作文档
│   │   ├── marketing_video_alignment.md
│   │   ├── quality_assurance_report.md
│   │   └── project_timeline.md
│   │
│   └── deliverables/                    # 最终交付物
│       ├── final_strategy_package/
│       ├── final_video_assets/
│       └── client_presentation/
│
├── [PROJECT_NAME_2]/                    # 项目2文件夹
│   └── [相同的文件夹结构]
│
└── [PROJECT_NAME_N]/                    # 项目N文件夹
    └── [相同的文件夹结构]
```

## 🔧 项目配置文件 (project_config.json)

每个项目文件夹根目录下的配置文件：

```json
{
  "project_info": {
    "project_name": "[PROJECT_NAME]",
    "project_type": "marketing_strategy_with_video",
    "creation_date": "YYYY-MM-DD",
    "last_updated": "YYYY-MM-DD",
    "project_status": "active|completed|on_hold",
    "client_info": {
      "client_name": "客户名称",
      "industry": "行业类型",
      "project_brief": "项目简述"
    }
  },
  
  "workflow_config": {
    "marketing_stages": {
      "stage1": {"status": "completed|in_progress|pending", "assigned_to": "Sarah Chen"},
      "stage2": {"status": "completed|in_progress|pending", "assigned_to": "Emma Zhou"},
      "stage3": {"status": "completed|in_progress|pending", "assigned_to": "David Liu"},
      "stage4": {"status": "completed|in_progress|pending", "assigned_to": "Lisa Wang"},
      "stage5": {"status": "completed|in_progress|pending", "assigned_to": "Alex Zhang"},
      "stage6": {"status": "completed|in_progress|pending", "assigned_to": "Sarah Chen"}
    },
    "video_stages": {
      "creative_foundation": {"status": "completed|in_progress|pending", "assigned_to": "creative-brainstormer"},
      "script_development": {"status": "completed|in_progress|pending", "assigned_to": "script-writer"},
      "cinematography": {"status": "completed|in_progress|pending", "assigned_to": "script-to-shot-converter"},
      "lighting_design": {"status": "completed|in_progress|pending", "assigned_to": "lighting-scene-analyzer"},
      "veo3_production": {"status": "completed|in_progress|pending", "assigned_to": "veo3-director-agent"}
    },
    "social_content_stages": {
      "content_strategy": {"status": "completed|in_progress|pending", "assigned_to": "social-content-creator"},
      "content_calendar": {"status": "completed|in_progress|pending", "assigned_to": "social-content-creator"},
      "content_creation": {"status": "completed|in_progress|pending", "assigned_to": "social-content-creator"},
      "performance_tracking": {"status": "completed|in_progress|pending", "assigned_to": "social-content-creator"}
    }
  },
  
  "file_paths": {
    "marketing_deliverables": {
      "stage1_analysis": "./marketing_strategy/stage1_strategic_analysis/strategic_analysis_[PROJECT_NAME]_[DATE].md",
      "stage2_branding": "./marketing_strategy/stage2_brand_positioning/brand_positioning_[PROJECT_NAME]_[DATE].md",
      "stage3_content": "./marketing_strategy/stage3_viral_content/viral_content_[PROJECT_NAME]_[DATE].md",
      "stage4_social": "./marketing_strategy/stage4_social_media/social_media_[PROJECT_NAME]_[DATE].md",
      "stage5_growth": "./marketing_strategy/stage5_growth_hacking/growth_hacking_[PROJECT_NAME]_[DATE].md",
      "stage6_execution": "./marketing_strategy/stage6_integrated_execution/integrated_execution_[PROJECT_NAME]_[DATE].md"
    },
    "video_deliverables": {
      "CFD": "./video_production/creative_foundation/CFD_[PROJECT_NAME]_[DATE].md",
      "SPP": "./video_production/script_development/SPP_[PROJECT_NAME]_[DATE].md",
      "CB": "./video_production/cinematography/CB_[PROJECT_NAME]_[DATE].md",
      "LDD": "./video_production/lighting_design/LDD_[PROJECT_NAME]_[DATE].md",
      "VEO3": "./video_production/veo3_production/VEO3_[PROJECT_NAME]_[DATE].json",
      "shot_index": "./video_production/veo3_production/shot_index.json"
    },
    "social_content_deliverables": {
      "content_calendar": "./social_content/content_calendar/monthly_calendar_[YYYYMM].md",
      "platform_content": "./social_content/platform_content/",
      "performance_reports": "./social_content/performance_tracking/"
    }
  },
  
  "integration_status": {
    "marketing_completed": false,
    "video_completed": false,
    "social_content_completed": false,
    "integration_verified": false,
    "final_delivery_ready": false
  }
}
```

## 📋 文件命名规范

### 营销策略文件命名
```
strategic_analysis_[PROJECT_NAME]_[YYYYMMDD].md
brand_positioning_[PROJECT_NAME]_[YYYYMMDD].md
viral_content_[PROJECT_NAME]_[YYYYMMDD].md
social_media_[PROJECT_NAME]_[YYYYMMDD].md
growth_hacking_[PROJECT_NAME]_[YYYYMMDD].md
integrated_execution_[PROJECT_NAME]_[YYYYMMDD].md
```

### 视频制作文件命名
```
CFD_[PROJECT_NAME]_[YYYYMMDD].md
SPP_[PROJECT_NAME]_[YYYYMMDD].md
CB_[PROJECT_NAME]_[YYYYMMDD].md
LDD_[PROJECT_NAME]_[YYYYMMDD].md
VEO3_[PROJECT_NAME]_[YYYYMMDD].json
shot_[XX]_[english_description]_[PROJECT_NAME].json
```

### 社交媒体内容文件命名 (新增)
```
月度日历：monthly_calendar_[YYYYMM].md
周度计划：weekly_plan_[YYYY]W[WW].md
活动策划：campaign_[活动名称]_[YYYYMMDD].md
抖音脚本：douyin_script_[主题]_[YYYYMMDD].md
小红书笔记：xiaohongshu_note_[主题]_[YYYYMMDD].md
朋友圈文案：wechat_moments_[主题]_[YYYYMMDD].md
微博文案：weibo_post_[主题]_[YYYYMMDD].md
日度报告：daily_report_[YYYYMMDD].md
周度分析：weekly_analysis_[YYYY]W[WW].md
月度总结：monthly_summary_[YYYYMM].md
```

## 🚀 项目创建工作流

### 1. 项目初始化命令
```bash
/bmad-create-project [PROJECT_NAME]
```

### 2. 自动创建项目结构
```bash
# 创建主项目文件夹
mkdir -p "BMad_Projects/[PROJECT_NAME]"

# 创建营销策略文件夹结构
mkdir -p "BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage1_strategic_analysis"
mkdir -p "BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage2_brand_positioning"
mkdir -p "BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage3_viral_content"
mkdir -p "BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage4_social_media"
mkdir -p "BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage5_growth_hacking"
mkdir -p "BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage6_integrated_execution"

# 创建视频制作文件夹结构
mkdir -p "BMad_Projects/[PROJECT_NAME]/video_production/creative_foundation"
mkdir -p "BMad_Projects/[PROJECT_NAME]/video_production/script_development"
mkdir -p "BMad_Projects/[PROJECT_NAME]/video_production/cinematography"
mkdir -p "BMad_Projects/[PROJECT_NAME]/video_production/lighting_design"
mkdir -p "BMad_Projects/[PROJECT_NAME]/video_production/veo3_production/individual_shots"

# 创建协作和交付文件夹
mkdir -p "BMad_Projects/[PROJECT_NAME]/integration_reports"
mkdir -p "BMad_Projects/[PROJECT_NAME]/deliverables/final_strategy_package"
mkdir -p "BMad_Projects/[PROJECT_NAME]/deliverables/final_video_assets"
mkdir -p "BMad_Projects/[PROJECT_NAME]/deliverables/client_presentation"

# 生成项目配置文件
generate_project_config("BMad_Projects/[PROJECT_NAME]/project_config.json")
```

### 3. 项目状态查询命令
```bash
/bmad-project-status [PROJECT_NAME]
```

输出示例：
```
项目状态报告：[PROJECT_NAME]
━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 营销策略进度：
✅ Stage 1: 战略基础分析 (已完成)
✅ Stage 2: 品牌定位 (已完成)  
🔄 Stage 3: 病毒式内容 (进行中)
⏳ Stage 4: 社交媒体 (待启动)
⏳ Stage 5: 增长黑客 (待启动)
⏳ Stage 6: 整合执行 (待启动)

🎬 视频制作进度：
⏳ 创意构思 (待营销策略完成)
⏳ 剧本创作 (待启动)
⏳ 镜头设计 (待启动)
⏳ 灯光设计 (待启动)
⏳ VEO3制作 (待启动)

📁 项目文件夹：BMad_Projects/[PROJECT_NAME]
🔗 配置文件：BMad_Projects/[PROJECT_NAME]/project_config.json
```

## 🔄 Agent文件路径更新机制

### BMad生态系统文件结构

```
marketingagent/
├── BMad_Agents/                    # AI代理配置文件
│   ├── marketing_agents/           # 营销策略专家代理
│   ├── video_agents/              # 视频制作专家代理
│   ├── social_content_agents/     # 社交内容专家代理
│   └── orchestration_agents/      # 协调管理代理
├── BMad_Templates/                 # 标准化模板库
│   ├── social_content_templates/  # 社交内容模板
│   ├── social_content_tasks/      # 任务模板
│   └── social_content_checklists/ # 质量检查清单
├── BMad_System_Config/            # 系统配置文档
└── BMad_Projects/                 # 项目执行目录
    └── [PROJECT_NAME]/            # 具体项目
```

### 所有agents的文件管理指令：

```markdown
## 文件管理指令 (所有agents统一)

**IMPORTANT**: 你必须按以下方式管理文件：

1. **Agent配置文件位置**：
   - 营销agents：`BMad_Agents/marketing_agents/`
   - 视频agents：`BMad_Agents/video_agents/`
   - 社交内容agents：`BMad_Agents/social_content_agents/`
   - 协调agents：`BMad_Agents/orchestration_agents/`

2. **模板文件位置**：
   - 查找模板：`BMad_Templates/social_content_templates/`
   - 任务模板：`BMad_Templates/social_content_tasks/`
   - 检查清单：`BMad_Templates/social_content_checklists/`

3. **系统配置位置**：
   - 项目标准：`BMad_System_Config/BMad_project_file_organization_standard.md`
   - 工作流集成：`BMad_System_Config/BMad_workflow_integration.md`

4. **项目工作成果保存**：
   - 营销agents保存到：`BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage[X]_[STAGE_NAME]/`
   - 视频agents保存到：`BMad_Projects/[PROJECT_NAME]/video_production/[AGENT_FOLDER]/`
   - 社交内容agents保存到：`BMad_Projects/[PROJECT_NAME]/social_content/[CONTENT_TYPE]/`

5. **更新项目配置**：
   完成工作后更新 `BMad_Projects/[PROJECT_NAME]/project_config.json` 中的状态

6. **文件引用路径**：
   - 读取其他agent输出：使用项目相对路径
   - 查找模板文件：使用 `BMad_Templates/` 路径
   - 查找配置文件：使用 `BMad_System_Config/` 路径
```

## 🎯 优势总结

### 1. 项目隔离
- 每个项目独立管理，互不干扰
- 可以同时进行多个项目
- 便于项目归档和交付

### 2. 团队协作
- 营销和视频团队在同一项目文件夹下
- 清晰的文件引用关系
- 统一的项目状态管理

### 3. 扩展性
- 可以轻松添加新项目
- 标准化的文件夹结构
- 便于工具和脚本自动化

### 4. 维护性
- 清晰的命名规范
- 完整的配置文件管理
- 便于查找和管理文件

这个新的文件组织方式让BMad团队能够高效地管理多个项目，同时保持每个项目的独立性和完整性。