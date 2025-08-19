# BMad Agent 文件路径更新指南

## 📁 标准文件路径配置 

所有BMad agents都应包含以下标准文件路径配置部分：

### 添加到每个Agent配置文件末尾的标准模板：

```markdown
---

## 📁 BMad生态系统文件路径配置

### Agent配置文件位置
**本Agent位置**: `BMad_Agents/[AGENT_CATEGORY]/[AGENT_FILE_NAME].md`
**系统配置参考**: `BMad_System_Config/BMad_project_file_organization_standard.md`

### 输入文档依赖
**读取其他工作流输出**:
- 营销策略输出: `BMad_Projects/[PROJECT_NAME]/marketing_strategy/`
- 视频制作输出: `BMad_Projects/[PROJECT_NAME]/video_production/`  
- 社交内容输出: `BMad_Projects/[PROJECT_NAME]/social_content/`
- 项目配置文件: `BMad_Projects/[PROJECT_NAME]/project_config.json`

### 模板文件位置
**参考模板文件**:
- 内容模板: `BMad_Templates/social_content_templates/`
- 任务模板: `BMad_Templates/social_content_tasks/`
- 检查清单: `BMad_Templates/social_content_checklists/`

### 工作成果保存位置
**本Agent输出保存到**: `BMad_Projects/[PROJECT_NAME]/[SPECIFIC_OUTPUT_FOLDER]/`

**具体路径**:
- 营销agents → `BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage[X]_[STAGE_NAME]/`
- 视频agents → `BMad_Projects/[PROJECT_NAME]/video_production/[AGENT_FOLDER]/`
- 社交内容agents → `BMad_Projects/[PROJECT_NAME]/social_content/[CONTENT_TYPE]/`
- 协调agents → `BMad_Projects/[PROJECT_NAME]/final_delivery/`

### 协作文档引用
**读取协作文档**:
- 团队协作报告: `BMad_Projects/[PROJECT_NAME]/integration_reports/`
- 系统工作流指南: `BMad_System_Config/BMad_workflow_integration.md`
```

## 🎯 各类Agent的具体配置

### Marketing Agents (营销策略agents)
```
Agent位置: BMad_Agents/marketing_agents/[01-06]_*.md
输出位置: BMad_Projects/[PROJECT_NAME]/marketing_strategy/stage[1-6]_*/
```

### Video Agents (视频制作agents)  
```
Agent位置: BMad_Agents/video_agents/*.md
输出位置: BMad_Projects/[PROJECT_NAME]/video_production/[agent_specific_folder]/
```

### Social Content Agents (社交内容agents)
```
Agent位置: BMad_Agents/social_content_agents/*.md  
输出位置: BMad_Projects/[PROJECT_NAME]/social_content/[content_type]/
```

### Orchestration Agents (协调管理agents)
```
Agent位置: BMad_Agents/orchestration_agents/*.md
输出位置: BMad_Projects/[PROJECT_NAME]/final_delivery/ 或 integration_reports/
```

## ✅ 更新完成状态检查清单

- [x] BMad_project_file_organization_standard.md - 已更新
- [x] social-content-creator.md - 已更新  
- [x] project-delivery-coordinator.md - 已更新
- [x] 01_marketing_strategy_expert.md - 已更新
- [ ] 其他营销agents (02-06) - 需要更新
- [ ] 所有视频agents - 需要更新
- [ ] bmad-video-orchestrator.md - 需要更新
- [ ] BMad_workflow_integration.md - 需要更新

## 📝 批量更新说明

1. **系统配置文件** - 已更新主要路径配置
2. **核心agents** - 已更新关键agents的路径配置  
3. **模板文件** - 已整理到BMad_Templates/目录
4. **项目结构** - BMad_Projects/保持不变，但引用路径已标准化

**所有agents现在都知道**:
- 自己的配置文件位置
- 输入文档的查找位置  
- 工作成果的保存位置
- 模板文件的引用位置
- 系统配置的参考位置

## 🚀 后续优化建议

1. **自动化脚本**: 可以开发脚本自动检查文件路径的正确性
2. **模板标准化**: 进一步标准化所有模板文件的格式
3. **版本管理**: 为重要配置文件添加版本控制
4. **文档同步**: 确保所有agent文档与实际文件结构保持同步