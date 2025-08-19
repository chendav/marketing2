# VEO3 Director Agent 文档收集示例

## 自动文档收集流程

当veo3-director-agent启动时，会按以下步骤收集所有前置文档：

### Step 1: 读取项目清单
```bash
read_file("./project_manifest.json")
extract_project_name() → "趣踢足球"
extract_expected_deliverables() → 获取所有文件路径
```

### Step 2: 按顺序收集工作流文档
```bash
# 1. Creative Foundation Document
read_file("./趣踢足球/creative-brainstormer/CFD_趣踢足球_20250813.md")
verify_content() → 检查创意基础是否完整

# 2. Script Production Package  
read_file("./趣踢足球/script-writer/SPP_趣踢足球_20250813.md")
extract_script_elements() → 提取剧本关键要素

# 3. Cinematography Blueprint
read_file("./趣踢足球/script-to-shot-converter/CB_趣踢足球_20250813.md")
extract_shot_specifications() → 提取镜头技术规格

# 4. Lighting Design Document
read_file("./趣踢足球/lighting-scene-analyzer/LDD_趣踢足球_20250813.md") 
extract_lighting_parameters() → 提取灯光设计参数
```

### Step 3: 营销策略文档收集
```bash
# 读取营销策略核心要素
read_file("./趣踢营销策略-第二阶段品牌定位报告.md")
extract_brand_elements() → 品牌核心信息

read_file("./趣踢营销策略-第三阶段病毒式内容营销报告.md")
extract_viral_mechanisms() → 病毒传播要素

read_file("./趣踢营销策略-第四阶段社交媒体运营报告.md")
extract_platform_requirements() → 平台技术需求
```

### Step 4: 生成综合VEO3文件
```bash
consolidate_all_inputs() → 整合所有输入
generate_veo3_json() → 生成主制作文件
create_shot_breakdown() → 创建分镜头文件
update_manifest_status() → 更新完成状态
```

## 文档引用验证机制

每个输出文档都包含完整的输入引用：

```markdown
### Input Summary
- **CFD Reference**: ./趣踢足球/creative-brainstormer/CFD_趣踢足球_20250813.md
- **SPP Reference**: ./趣踢足球/script-writer/SPP_趣踢足球_20250813.md
- **CB Reference**: ./趣踢足球/script-to-shot-converter/CB_趣踢足球_20250813.md
- **LDD Reference**: ./趣踢足球/lighting-scene-analyzer/LDD_趣踢足球_20250813.md
- **Marketing Sources**: 
  * Brand Positioning: ./趣踢营销策略-第二阶段品牌定位报告.md
  * Content Strategy: ./趣踢营销策略-第三阶段病毒式内容营销报告.md
  * Social Strategy: ./趣踢营销策略-第四阶段社交媒体运营报告.md
```

## 错误处理和备用方案

如果某个文件找不到，agent会：

1. **检查备用路径**：
```bash
# 主路径失效时的搜索模式
find . -name "*CFD*趣踢足球*.md" -type f
find . -name "*SPP*趣踢足球*.md" -type f  
find . -name "*CB*趣踢足球*.md" -type f
find . -name "*LDD*趣踢足球*.md" -type f
```

2. **按时间排序选择最新**：
```bash
ls -t ./趣踢足球/creative-brainstormer/CFD_*.md | head -1
```

3. **向用户报告缺失文件**：
```
⚠️ Warning: Cannot locate CFD file at expected path
Searched paths:
- ./趣踢足球/creative-brainstormer/CFD_趣踢足球_20250813.md ❌
- ./趣踢足球/creative-brainstormer/CFD_*.md ❌
Please verify file location or run creative-brainstormer first.
```

这个系统确保了每个agent都能准确找到需要的文档，并且有完善的错误处理机制。