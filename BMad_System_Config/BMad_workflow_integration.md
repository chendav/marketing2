# BMad工作流视频制作集成方案

## 集成概述

本方案将6个专业视频制作agents完整集成到BMad营销策略工作流中，作为第7阶段"视频制作工作流"，与前6个营销策略阶段无缝协作。

## 工作流架构

### 完整BMad工作流（7阶段）

```
BMad营销策略工作流 (Stages 1-6) + 视频制作工作流 (Stage 7)

Stage 1: 战略基础分析 (Sarah Chen)
    ↓ [用户洞察、市场定位]
Stage 2: 品牌定位与传播 (Emma Zhou)  
    ↓ [品牌核心、价值主张]
Stage 3: 病毒式内容营销 (David Liu)
    ↓ [内容策略、传播机制]
Stage 4: 社交媒体运营 (Lisa Wang)
    ↓ [平台策略、社群建设] 
Stage 5: 增长黑客优化 (Alex Zhang)
    ↓ [转化漏斗、增长机制]
Stage 6: 整合执行计划 (Sarah Chen)
    ↓ [完整执行方案、时间节点]
═══════════════════════════════════════
Stage 7: 视频制作工作流 (BMad Video Production Director)
    ↓ [专业视频制作5阶段]
Stage 7.1: 创意构思 (creative-brainstormer)
    ↓ [CFD创意基础文档]
Stage 7.2: 剧本创作 (script-writer) 
    ↓ [SPP剧本制作包]
Stage 7.3: 镜头设计 (script-to-shot-converter)
    ↓ [CB镜头设计蓝图]
Stage 7.4: 灯光设计 (lighting-scene-analyzer)
    ↓ [LDD灯光设计文档]
Stage 7.5: VEO3制作 (veo3-director-agent)
    ↓ [VEO3主制作文件 + 分镜头文件]

最终输出：完整营销策略 + 可执行视频制作文件
```

## 数据流转协议

### 营销策略→视频制作 (输入)
视频制作团队从营销策略工作流接收以下关键输入：

#### 1. 从第二阶段品牌定位文档提取：
- **品牌核心信息**：用于CFD创意基础
- **目标受众画像**：指导视频调性和风格
- **品牌价值主张**：融入剧本核心信息
- **视觉识别系统**：应用到CB和LDD设计

#### 2. 从第三阶段内容营销文档提取：
- **病毒传播机制**：指导SPP剧本结构设计
- **内容形式策略**：确定视频类型和时长
- **传播触发点**：融入CB视觉冲击点设计
- **社交分享元素**：优化VEO3输出格式

#### 3. 从第四阶段社交媒体文档提取：
- **平台适配需求**：指导LDD技术参数
- **投放策略要求**：影响VEO3制作规格
- **KOL合作内容**：提供CFD创意参考
- **社群运营需求**：指导SPP互动元素

#### 4. 从第六阶段执行计划提取：
- **时间节点要求**：确定视频制作时间线
- **预算约束条件**：影响制作复杂度
- **执行优先级**：决定视频制作先后顺序

### 视频制作→营销策略 (输出)
视频制作完成后，向营销执行计划提供以下交付成果：

#### 1. 创意文档类
- **CFD_[PROJECT_NAME]_[DATE].md**：创意基础文档
  - 包含：核心创意概念、视觉风格、目标受众分析
  - 用途：营销团队理解视频创意方向

#### 2. 剧本文档类  
- **SPP_[PROJECT_NAME]_[DATE].md**：剧本制作包
  - 包含：完整剧本、角色设定、场景描述
  - 用途：营销团队把握内容核心信息

#### 3. 技术文档类
- **CB_[PROJECT_NAME]_[DATE].md**：镜头设计蓝图
- **LDD_[PROJECT_NAME]_[DATE].md**：灯光设计文档
  - 用途：营销团队了解视频技术规格

#### 4. 制作文件类
- **VEO3_[PROJECT_NAME]_[DATE].json**：VEO3主制作文件
- **shot_[XX]_[描述].json**：分镜头制作文件
- **shot_index.json**：镜头索引文件
  - 用途：直接用于AI视频生成

## 协作接口设计

### 1. 工作流启动接口

#### `/bmad-start-video-production [PROJECT_NAME]`
由BMad第6阶段执行完成后触发：

```bash
# 自动读取营销策略文档
read_marketing_docs([PROJECT_NAME])

# 提取关键营销要素
extract_marketing_elements()

# 创建视频项目结构
create_video_project_structure([PROJECT_NAME])

# 生成营销-视频集成简报
generate_integration_brief([PROJECT_NAME])

# 启动5阶段视频制作流程
activate_video_pipeline([PROJECT_NAME])
```

### 2. 状态同步接口

#### `/bmad-video-status [PROJECT_NAME]`
实时查看视频制作进度：

```
视频制作进度报告：
━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Stage 7.1: 创意构思 (已完成)
✅ Stage 7.2: 剧本创作 (已完成)  
🔄 Stage 7.3: 镜头设计 (进行中)
⏳ Stage 7.4: 灯光设计 (待启动)
⏳ Stage 7.5: VEO3制作 (待启动)
━━━━━━━━━━━━━━━━━━━━━━━━━━
预计完成时间：2天后
当前负责Agent：script-to-shot-converter
```

### 3. 质量验收接口

#### `/bmad-validate-video-alignment [PROJECT_NAME]`
验证视频制作成果与营销策略的一致性：

```
营销策略一致性检查报告：
━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ 品牌定位对齐度：95%
✅ 目标受众匹配：92%  
✅ 病毒传播元素：3个触发点已集成
✅ 平台技术规格：完全符合要求
⚠️ 执行时间节点：需调整2天
━━━━━━━━━━━━━━━━━━━━━━━━━━
总体对齐度：94% (优秀)
```

## 文件组织结构

### 项目文件夹结构
```
[PROJECT_NAME]/
├── bmad_marketing_docs/          # BMad营销策略文档
│   ├── stage1_strategic_analysis.md
│   ├── stage2_brand_positioning.md
│   ├── stage3_viral_content.md
│   ├── stage4_social_media.md
│   ├── stage5_growth_hacking.md
│   └── stage6_integrated_execution.md
│
├── bmad_video_integration/       # 集成协调文档
│   ├── project_manifest.json    # 项目元数据
│   ├── marketing_brief.md        # 营销要素提取
│   └── integration_report.md     # 集成完成报告
│
└── video_production/             # 视频制作文档
    ├── creative-brainstormer/
    │   ├── CFD_[PROJECT_NAME]_[DATE].md
    │   └── creative_references/
    ├── script-writer/
    │   ├── SPP_[PROJECT_NAME]_[DATE].md
    │   └── script_versions/
    ├── script-to-shot-converter/
    │   ├── CB_[PROJECT_NAME]_[DATE].md
    │   └── shot_references/
    ├── lighting-scene-analyzer/
    │   ├── LDD_[PROJECT_NAME]_[DATE].md
    │   └── lighting_references/
    └── veo3-director-agent/
        ├── VEO3_[PROJECT_NAME]_[DATE].json
        ├── veo3_shots/           # 分镜头文件夹
        │   ├── shot_01_[描述].json
        │   ├── shot_02_[描述].json
        │   └── ...
        ├── shot_index.json       # 镜头索引
        └── production_guide.md   # 制作指导
```

### project_manifest.json 示例
```json
{
  "project_name": "趣踢足球营销视频",
  "creation_date": "2025-08-13",
  "bmad_integration": true,
  "workflow_stages": {
    "marketing_completed": true,
    "video_production_status": "in_progress"
  },
  "marketing_sources": {
    "stage1_analysis": "./bmad_marketing_docs/stage1_strategic_analysis.md",
    "stage2_branding": "./bmad_marketing_docs/stage2_brand_positioning.md",
    "stage3_content": "./bmad_marketing_docs/stage3_viral_content.md",
    "stage4_social": "./bmad_marketing_docs/stage4_social_media.md",
    "stage5_growth": "./bmad_marketing_docs/stage5_growth_hacking.md",
    "stage6_execution": "./bmad_marketing_docs/stage6_integrated_execution.md"
  },
  "extracted_elements": {
    "brand_core": "场上数据，场下炫耀",
    "target_audience": "25-35岁业余足球爱好者",
    "viral_mechanism": "炫耀心理驱动的数据分享",
    "platform_requirements": "抖音15s + 小红书60s + 朋友圈9宫格"
  },
  "video_deliverables": {
    "CFD": "./video_production/creative-brainstormer/CFD_趣踢足球_20250813.md",
    "SPP": "./video_production/script-writer/SPP_趣踢足球_20250813.md",
    "CB": "./video_production/script-to-shot-converter/CB_趣踢足球_20250813.md",
    "LDD": "./video_production/lighting-scene-analyzer/LDD_趣踢足球_20250813.md",
    "VEO3": "./video_production/veo3-director-agent/VEO3_趣踢足球_20250813.json",
    "shot_index": "./video_production/veo3-director-agent/shot_index.json"
  }
}
```

## 质量保证机制

### 1. 营销策略一致性检查点

#### CFD阶段检查：
- [ ] 创意方向与品牌定位100%匹配
- [ ] 目标受众分析与营销文档一致
- [ ] 视觉风格符合品牌识别系统
- [ ] 传播目标与病毒机制对齐

#### SPP阶段检查：
- [ ] 剧本内容精准命中目标受众痛点
- [ ] 核心信息与品牌价值主张一致
- [ ] 故事结构支持病毒传播机制
- [ ] 互动元素符合社交媒体策略

#### CB阶段检查：
- [ ] 镜头设计包含至少3个病毒传播触发点
- [ ] 视觉语言与品牌调性匹配
- [ ] 技术规格符合平台投放要求
- [ ] 剪辑节奏支持用户注意力捕获

#### LDD阶段检查：
- [ ] 灯光设计强化品牌情感表达
- [ ] 色温色彩与品牌视觉系统一致
- [ ] 技术参数满足多平台适配需求
- [ ] 氛围营造服务营销传播目标

#### VEO3阶段检查：
- [ ] JSON文件技术规格100%正确
- [ ] 分镜头制作符合AI生成要求
- [ ] 最终输出满足营销投放需求
- [ ] 制作成本控制在预算范围内

### 2. 阶段门控机制

每个视频制作阶段必须通过营销策略一致性验证才能进入下一阶段：

```
Stage 7.1 (CFD) ── 一致性验证 ── ✅ Pass → Stage 7.2
Stage 7.2 (SPP) ── 一致性验证 ── ✅ Pass → Stage 7.3  
Stage 7.3 (CB)  ── 一致性验证 ── ✅ Pass → Stage 7.4
Stage 7.4 (LDD) ── 一致性验证 ── ✅ Pass → Stage 7.5
Stage 7.5 (VEO3)── 最终验证 ──  ✅ Pass → 交付完成
```

## 成功案例演示

### 趣踢足球项目集成示例

#### 输入（来自BMad营销策略）：
- **品牌核心**："场上数据，场下炫耀"
- **目标用户**：25-35岁业余足球爱好者，有炫耀心理
- **病毒机制**：数据震撼+对比反差+社交分享
- **平台需求**：抖音15秒+小红书60秒+微信朋友圈

#### 处理（视频制作工作流）：
1. **CFD阶段**：确立"数据炫耀"核心创意，王家卫式情感表达
2. **SPP阶段**：编写26镜头完整剧本，融入足球梦想和数据对比
3. **CB阶段**：设计第一人称视角+数据可视化+情感转折镜头
4. **LDD阶段**：5600K→2700K色温变化，营造情感温度变化
5. **VEO3阶段**：输出完整JSON+26个分镜头文件

#### 输出（回到营销执行计划）：
- **CFD_趣踢足球_20250813.md**：创意基础，指导后续营销内容创作
- **SPP_趣踢足球_20250813.md**：完整剧本，提供营销文案灵感
- **CB_趣踢足球_20250813.md**：镜头设计，指导其他视频内容拍摄
- **LDD_趣踢足球_20250813.md**：灯光设计，统一品牌视觉风格
- **VEO3_趣踢足球_20250813.json**：可直接用于AI视频生成
- **26个分镜头JSON文件**：支持分批制作和A/B测试

#### 营销价值实现：
1. **降低制作成本**：AI生成替代传统拍摄，成本降低90%
2. **提升内容质量**：专业5阶段流程，确保制作标准
3. **加速迭代速度**：分镜头制作，支持快速测试优化
4. **保证策略一致性**：每阶段验证，确保营销目标达成

## 总结

通过这个完整的集成方案，BMad营销策略工作流成功扩展为7阶段体系，实现了营销策略与视频制作的无缝协作。视频制作团队的5个专业agents完全融入BMad生态，既保持了各自的专业性，又确保了与整体营销策略的高度一致性。

关键成功要素：
1. **数据流转清晰**：营销策略→视频制作→执行计划的完整闭环
2. **质量控制严格**：每阶段门控机制确保策略一致性
3. **文件组织规范**：清晰的文件结构支持团队协作
4. **接口设计完善**：标准化命令接口支持工作流自动化
5. **成果可执行**：最终输出直接服务营销执行需求

这个集成方案将营销策略制定与视频内容生产有机统一，为"趣踢"等项目提供了从策略到执行的完整解决方案。