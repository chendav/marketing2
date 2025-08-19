# 创建AI图像生成提示词

## 任务概述
为社交媒体内容的视觉需求创建精确、详细的AI图像生成提示词，确保AI图像生成Agent能够产生完全符合发布要求的高质量图像。

## 执行流程

### 1. 内容分析阶段
```
输入信息确认：
- 社交媒体内容主题和核心信息
- 目标发布平台和技术要求
- 品牌视觉规范和色彩要求
- 目标用户画像和审美偏好
- 具体的传播目标和效果期望

视觉需求提取：
- 需要的图片/视频数量
- 每个视觉元素的具体作用
- 主体对象的详细描述要求
- 背景环境和氛围要求
- 色彩搭配和风格定位
```

### 2. 提示词结构设计
```
提示词层次结构：
1. 主体描述 (40%) - 核心视觉对象的详细描述
2. 环境背景 (25%) - 场景、氛围、环境描述
3. 风格定位 (20%) - 艺术风格、色彩风格、构图风格
4. 技术质量 (10%) - 分辨率、清晰度、专业度
5. 品牌元素 (5%) - 品牌色彩、logo、视觉识别

提示词权重分配：
- 核心元素：使用权重加强词汇
- 重要元素：放在提示词前部
- 辅助元素：适当描述不过度强调
- 禁止元素：明确在负面提示词中列出
```

### 3. 平台特化提示词生成

#### 抖音视觉提示词特点
```
关键要素：
- 垂直格式和移动端适配
- 年轻化和潮流感
- 强烈视觉冲击力
- 快节奏动态效果

提示词模板：
"[主体描述], vertical format 9:16, mobile-optimized composition, vibrant colors, bold visual impact, trending aesthetic, youthful dynamic style, eye-catching design, social media optimized, high engagement potential"

技术要求：
"high resolution mobile vertical video, 1080x1920 pixels, sharp focus, vibrant colors, professional quality, social media optimized"
```

#### 小红书视觉提示词特点
```
关键要素：
- 精致美观的生活方式风格
- 软性种草和生活化场景
- 高质量摄影风格
- Instagram风格构图

提示词模板：
"[主体描述], lifestyle photography style, Instagram-worthy composition, soft natural lighting, aesthetic flat lay, minimalist design, high-end product photography, aspirational lifestyle, Pinterest-style layout, premium visual quality"

技术要求：
"professional lifestyle photography, 4:3 aspect ratio, high definition, natural lighting, commercial grade quality, lifestyle blogger style"
```

#### 微信朋友圈视觉提示词特点
```
关键要素：
- 自然真实的生活化场景
- 亲和力强的视觉风格
- 易于分享的内容设计
- 温馨友好的氛围

提示词模板：
"[主体描述], casual lifestyle photography, natural authentic atmosphere, warm friendly lighting, relatable everyday scene, shareable content style, approachable design, comfortable home environment, genuine moment capture"

技术要求：
"natural photography style, square format 1:1 or 16:9, mobile-friendly, natural lighting, authentic lifestyle, high quality but approachable"
```

### 4. 提示词优化技巧

#### 描述精确化技巧
```
主体描述优化：
- 具体而非抽象：用具体的形容词替换抽象概念
- 细节丰富：包含材质、颜色、形状、大小等细节
- 动作状态：如果涉及人物，描述具体的动作和表情
- 空间关系：描述各元素在画面中的位置关系

示例优化：
❌ 一般描述："一个人在使用手机"
✅ 优化描述："A 29-year-old Chinese male in casual sportswear, sitting on football field sideline, holding smartphone with satisfied expression, natural outdoor lighting, medium shot composition"
```

#### 风格控制技巧
```
风格关键词组合：
- 摄影风格：professional photography, lifestyle shot, commercial grade
- 艺术风格：minimalist design, modern aesthetic, contemporary style
- 色彩风格：warm color palette, cool blue tones, vibrant colors
- 光线风格：soft natural lighting, dramatic lighting, golden hour

风格一致性：
- 建立项目专用的风格关键词库
- 在所有图像中使用一致的风格描述
- 避免风格冲突的关键词组合
```

#### 质量保证技巧
```
质量提升关键词：
"high resolution, 4K quality, professional photography, sharp focus, clean composition, commercial grade, premium quality, detailed, crisp, well-lit"

技术规格关键词：
"[specific resolution], [aspect ratio], [color mode], [file format requirements], mobile-optimized, web-ready"

专业度提升：
"professional, commercial photography, studio quality, marketing material grade, brand standard, publication ready"
```

### 5. 负面提示词策略

#### 通用负面提示词
```
技术质量问题：
"low quality, blurry, pixelated, distorted, watermark, amateur, poor lighting, overexposed, underexposed, noise, artifacts"

视觉问题：
"cluttered, messy composition, unbalanced, cropped faces, weird proportions, unrealistic, artificial, fake looking"

品牌风险：
"inappropriate content, controversial elements, competitor brands, copyright infringement, offensive material"

平台不适配：
"wrong aspect ratio, too complex for mobile, hard to read text, platform inappropriate, algorithm unfriendly"
```

#### 特定场景负面提示词
```
产品展示类：
"product distortion, unclear features, poor product visibility, confusing layout, unappealing presentation"

人物场景类：
"unnatural expressions, forced poses, inappropriate clothing, wrong demographics, cultural insensitivity"

生活方式类：
"overly staged, unrealistic lifestyle, inaccessible luxury, disconnected from target audience"
```

## 📋 AI提示词生成模板

### 标准提示词结构
```
[主体详细描述] + [环境背景描述] + [风格定位] + [技术质量要求] + [平台特化要求]

实际示例：
"29-year-old Chinese male product manager in casual athletic wear, sitting on community football field, holding smartphone showing data analytics, satisfied and slightly amazed expression, natural outdoor lighting at golden hour, medium shot composition, lifestyle photography style, warm natural colors, professional quality mobile photography, 16:9 aspect ratio, high resolution, social media optimized"
```

### 分类提示词库

#### 人物描述库
```
年龄群体：
- 年轻用户：young professional, millennial lifestyle, generation Z aesthetic
- 中年用户：mature professional, experienced individual, middle-aged lifestyle  
- 资深用户：senior expert, experienced professional, mature demographic

职业身份：
- 科技从业者：tech professional, IT worker, digital native
- 运动爱好者：sports enthusiast, fitness lover, active lifestyle
- 生活达人：lifestyle blogger, trendsetter, life enthusiast

表情情绪：
- 积极情绪：satisfied smile, confident expression, happy and content
- 专注状态：focused concentration, serious attention, thoughtful consideration
- 惊喜状态：amazed expression, pleasant surprise, delighted reaction
```

#### 环境场景库
```
室内环境：
- 办公场所：modern office environment, clean workspace, professional setting
- 家居环境：cozy home interior, comfortable living space, domestic setting
- 商业场所：retail environment, commercial space, business setting

户外环境：
- 运动场所：sports field, gym environment, outdoor exercise area
- 城市环境：urban landscape, city background, metropolitan setting
- 自然环境：natural outdoor setting, park environment, outdoor lifestyle

抽象背景：
- 简洁背景：clean white background, minimalist setting, simple backdrop
- 渐变背景：gradient background, abstract color flow, modern digital
- 纹理背景：subtle texture, sophisticated pattern, elegant surface
```

#### 产品展示库
```
科技产品：
- 手机APP：smartphone interface, mobile app display, digital screen, user interface
- 数据分析：data visualization, analytics dashboard, statistics display
- 软件界面：software interface, digital platform, tech solution

体育相关：
- 运动设备：sports equipment, athletic gear, fitness accessories
- 运动场景：sports activity, athletic performance, exercise environment
- 数据追踪：fitness tracking, performance analytics, sports data

生活用品：
- 日常产品：everyday item, household product, lifestyle accessory
- 使用场景：real-life usage, practical application, daily routine
- 效果展示：before and after, usage result, improvement demonstration
```

## 📊 质量验收标准

### AI生成图像验收清单
```
技术质量检查：
- [ ] 分辨率符合要求
- [ ] 画面清晰无模糊
- [ ] 色彩准确无偏差
- [ ] 比例尺寸正确
- [ ] 文件格式符合要求

内容准确性检查：
- [ ] 主体元素正确呈现
- [ ] 背景环境符合要求
- [ ] 整体风格一致
- [ ] 品牌元素正确融入
- [ ] 无不当或错误元素

传播适配性检查：
- [ ] 平台特性适配良好
- [ ] 目标用户审美匹配
- [ ] 传播目标支持有效
- [ ] 社交分享友好
- [ ] 移动端展示优化
```

### 提示词优化迭代
```
效果不佳时的优化策略：
1. 增加更具体的描述细节
2. 调整关键词的顺序和权重
3. 增强风格定位的描述
4. 优化负面提示词设置
5. 添加参考风格和案例

迭代记录要求：
- 记录每次提示词的调整内容
- 分析调整对生成效果的影响
- 建立最佳实践的提示词库
- 形成针对不同场景的标准模板
```

## 🤖 输出文件格式

### AI提示词文件格式
```
=== AI图像生成提示词包 ===
项目：[PROJECT_NAME]
内容：[内容主题]
平台：[目标平台]
创建日期：[YYYY-MM-DD]

=== 主要提示词 (Main Prompt) ===
[详细的英文主提示词，包含所有核心视觉元素]

=== 风格提示词 (Style Prompt) ===
[风格控制相关的提示词]

=== 质量提示词 (Quality Prompt) ===
[技术质量和专业度要求]

=== 负面提示词 (Negative Prompt) ===
[要避免的所有元素]

=== 平台特化提示词 (Platform-Specific) ===
[针对具体平台的特殊要求]

=== 技术参数 (Technical Parameters) ===
分辨率：[具体分辨率]
宽高比：[aspect ratio]
色彩模式：[color mode]
文件格式：[file format]
质量要求：[quality level]

=== 生成设置建议 ===
生成数量：[建议生成的图片数量]
迭代策略：[如果效果不佳的调整建议]
验收重点：[重点检查的质量要素]
```

### 视觉需求文档格式
```
参考模板：visual_requirements_template.md
包含完整的视觉描述、技术规格、品牌要求等
便于AI图像生成Agent理解和执行
```

---

**任务执行标准**：
✅ 每个社交媒体内容都生成对应的AI图像提示词
✅ 提示词精确、详细、技术规格明确
✅ 包含完整的质量控制和优化指导
✅ 便于AI图像生成Agent直接使用
✅ 建立标准化的协作流程