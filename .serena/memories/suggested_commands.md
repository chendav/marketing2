# BMad系统推荐命令集

## 系统启动命令
```
/bmad-start-marketing-strategy [PROJECT_NAME]  # 启动BMad营销策略层
/bmad-start-video-production [PROJECT_NAME]    # 启动BMad视频制作层  
/bmad-start-execution [PROJECT_NAME]           # 启动执行层
/bmad-final-delivery [PROJECT_NAME]            # 启动最终交付
```

## BMad Orchestrator命令 (需要*前缀)
```
*help                    # 显示完整命令指南
*agent [name]           # 转换为专业代理
*workflow [name]        # 启动特定工作流程
*workflow-guidance      # 获取工作流程选择指导
*status                 # 显示当前上下文和进度
*task [name]           # 运行特定任务
*plan                  # 创建详细工作流程计划
```

## 文件操作命令
```
ls                      # 列出目录内容
read [file_path]        # 读取文件内容
write [file_path]       # 写入文件内容
edit [file_path]        # 编辑文件内容
```

## 项目管理命令
```
git status             # 查看Git状态
git add .              # 添加所有更改
git commit -m "msg"    # 提交更改
```

## 质量控制
- 每个Stage完成后需要输出文件完整性检查
- 执行层启动前需要确认BMad策略层全部完成
- 需要在确认点暂停等待用户确认
- 严格遵循BMad原有用户定位和品牌调性