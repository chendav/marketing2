# BMad营销智能代理生态系统 - 项目概览

## 项目目标
BMad是一个完整的AI驱动营销代理生态系统，专为品牌营销策略制定、视频内容制作和社交媒体内容创作而设计。

## 核心技术栈
- 平台: Claude AI (Sonnet 4 模型)
- 操作系统: Windows
- 语言: 中文内容创作
- 架构: 多Agent协作系统
- 配置格式: Markdown + JSON

## 项目结构
```
marketingagent/
├── BMad_Agents/                 # AI代理配置
│   ├── marketing_agents/        # 营销策略专家(6个)
│   ├── video_agents/           # 视频制作专家(6个)
│   ├── social_content_agents/  # 社交内容专家(1个)
│   ├── orchestration_agents/   # 协调管理代理(2个)
│   └── execution_agents/       # 执行代理(8个)
├── BMad_Projects/              # 项目执行目录
├── BMad_Templates/             # 模板库
├── BMad_System_Config/         # 系统配置
└── tools/                      # 工具集
```

## 核心文件
- README.md: 项目说明和使用指南
- CLAUDE.md: 设计模式指令(针对UI设计场景)
- 作战地图.md: 5000种子用户获取的6周执行框架
- complete_workflow_architecture.md: 完整工作流程架构