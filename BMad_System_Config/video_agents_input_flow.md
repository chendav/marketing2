# 视频Agents输入流转详解

## Stage 7.1: creative-brainstormer
### 输入处理流程
```markdown
无前置video agent输入，直接从营销策略文档提取：

1. 读取营销策略文档：
   - ./趣踢营销策略-第二阶段品牌定位报告.md
   - ./趣踢营销策略-第三阶段病毒式内容营销报告.md
   - ./趣踢营销策略-第四阶段社交媒体运营报告.md
   - ./趣踢营销策略-第六阶段整合执行计划.md

2. 提取关键营销要素：
   品牌核心 → "场上数据，场下炫耀"
   目标用户 → "25-35岁业余足球爱好者，有炫耀心理"
   病毒机制 → "数据震撼+对比反差+社交分享"
   平台需求 → "抖音15秒+小红书60秒+微信朋友圈"

3. 输出CFD创意基础文档：
   ./趣踢足球/creative-brainstormer/CFD_趣踢足球_20250813.md
```

### CFD输出内容结构
```markdown
# Creative Foundation Document (CFD)
## 核心创意概念：数据炫耀式足球梦想表达
## 视觉风格：王家卫式情感+现代数据可视化
## 目标受众：25-35岁业余足球爱好者
## 情感基调：从平凡到炫耀的心理满足
```

## Stage 7.2: script-writer
### 输入处理流程
```markdown
1. 定位前置文档：
   主要输入：./趣踢足球/creative-brainstormer/CFD_趣踢足球_20250813.md
   
2. 从CFD中提取：
   - 核心创意概念 → 指导剧本主题
   - 视觉风格 → 影响场景描述
   - 目标受众 → 决定对话风格
   - 情感基调 → 确定故事弧线

3. 结合营销策略验证：
   - 检查剧本是否支持"炫耀心理"
   - 确保故事包含"数据对比"元素
   - 验证符合平台时长要求

4. 输出SPP剧本制作包：
   ./趣踢足球/script-writer/SPP_趣踢足球_20250813.md
```

### SPP输出内容结构
```markdown
# Script Production Package (SPP)
## 完整剧本：26个镜头的完整故事
## 角色设定：业余足球爱好者人物画像
## 场景描述：办公室、球场、数据界面等
## 对话台词：支持炫耀心理的表达
```

## Stage 7.3: script-to-shot-converter
### 输入处理流程
```markdown
1. 定位前置文档：
   主要输入：./趣踢足球/script-writer/SPP_趣踢足球_20250813.md
   辅助输入：./趣踢足球/creative-brainstormer/CFD_趣踢足球_20250813.md

2. 从SPP中提取：
   - 完整剧本 → 转换为镜头序列
   - 场景描述 → 确定镜头构图
   - 角色动作 → 设计摄像机运动
   - 情感节拍 → 安排镜头节奏

3. 从CFD中验证：
   - 视觉风格一致性
   - 创意概念体现
   - 品牌调性匹配

4. 输出CB镜头设计蓝图：
   ./趣踢足球/script-to-shot-converter/CB_趣踢足球_20250813.md
```

### CB输出内容结构
```markdown
# Cinematography Blueprint (CB)
## 详细镜头列表：26个镜头的技术规格
## 摄像机运动：静态/推拉/摇移的具体指导
## 构图设计：特写/中景/全景的分配
## 视觉连贯性：确保镜头间的逻辑关系
```

## Stage 7.4: lighting-scene-analyzer
### 输入处理流程
```markdown
1. 定位前置文档：
   主要输入：./趣踢足球/script-to-shot-converter/CB_趣踢足球_20250813.md
   辅助输入：
   - ./趣踢足球/script-writer/SPP_趣踢足球_20250813.md
   - ./趣踢足球/creative-brainstormer/CFD_趣踢足球_20250813.md

2. 从CB中提取：
   - 镜头技术规格 → 确定灯光需求
   - 场景设置 → 设计灯光布局
   - 情感目标 → 选择色温色彩
   - 摄像机角度 → 调整光线方向

3. 从SPP中获取：
   - 场景情感氛围
   - 角色心理状态
   - 故事情节发展

4. 输出LDD灯光设计文档：
   ./趣踢足球/lighting-scene-analyzer/LDD_趣踢足球_20250813.md
```

### LDD输出内容结构
```markdown
# Lighting Design Document (LDD)
## 整体灯光哲学：5600K→2700K的情感温度变化
## 场景灯光设计：每个场景的具体灯光设置
## 技术参数：色温、强度、方向的精确数值
## VEO3优化：适配AI视频生成的灯光描述
```

## Stage 7.5: veo3-director-agent
### 输入处理流程
```markdown
1. 收集所有前置文档：
   - CFD：./趣踢足球/creative-brainstormer/CFD_趣踢足球_20250813.md
   - SPP：./趣踢足球/script-writer/SPP_趣踢足球_20250813.md
   - CB：./趣踢足球/script-to-shot-converter/CB_趣踢足球_20250813.md
   - LDD：./趣踢足球/lighting-scene-analyzer/LDD_趣踢足球_20250813.md

2. 整合所有信息：
   - 创意基础 + 剧本内容 + 镜头设计 + 灯光方案
   - 验证各阶段信息的一致性
   - 生成技术可执行的JSON格式

3. 生成最终制作文件：
   - VEO3主文件：./趣踢足球/veo3-director-agent/VEO3_趣踢足球_20250813.json
   - 分镜头文件：./趣踢足球/veo3-director-agent/veo3_shots/shot_XX_[描述].json
   - 镜头索引：./趣踢足球/veo3-director-agent/shot_index.json
```

### VEO3输出内容结构
```json
{
  "project_metadata": {
    "input_sources": {
      "creative_foundation": "CFD文件路径",
      "script_package": "SPP文件路径", 
      "cinematography_blueprint": "CB文件路径",
      "lighting_design": "LDD文件路径"
    }
  },
  "creative_vision": "整合所有创意要素",
  "scene_specifications": "26个镜头的完整技术参数",
  "technical_parameters": "VEO3生成所需的所有参数"
}
```

## 数据流转验证机制

每个agent在处理输入时都会验证：

1. **文件存在性检查**：
```bash
if file_exists(input_file_path):
    process_input()
else:
    search_fallback_paths()
    report_missing_file()
```

2. **内容完整性验证**：
```markdown
### Input Summary（每个输出文档都包含）
- **CFD Reference**: 具体文件路径和提取的关键信息
- **SPP Reference**: 具体文件路径和使用的剧本要素  
- **CB Reference**: 具体文件路径和应用的镜头规格
- **LDD Reference**: 具体文件路径和集成的灯光参数
```

3. **一致性交叉验证**：
```markdown
### Alignment Verification（每个阶段都有）
- [ ] 与前置阶段文档100%对齐
- [ ] 营销策略要求完全满足
- [ ] 技术规格符合后续需求
- [ ] 创意概念贯穿始终
```

这样设计确保了每个agent都有明确的输入来源，并且整个数据流转过程可追溯、可验证。