---
name: skill-recommender
description: "Intelligent skill recommendation system that analyzes project tasks, generates execution plans, and recommends relevant skills. Use this when: (1) Starting a new project or task, (2) Need to create a structured plan, (3) Want to discover which skills might be helpful for your work"
license: MIT
---

# Skill Recommender

智能Skill推荐系统 - 分析项目任务，生成执行计划，并推荐相关Skill。

## 功能概述

这个Skill用于：
1. **任务分析** - 解析用户输入的任务描述
2. **计划生成** - 创建结构化的任务执行计划
3. **Skill推荐** - 根据任务类型推荐可能用到的Skill

## 快速使用

```bash
# 分析任务并生成计划
python scripts/analyze_task.py "你的任务描述"

# 获取特定任务的Skill推荐
python scripts/recommend_skills.py --task "任务描述" --format table

# 生成完整的项目计划
python scripts/generate_plan.py --project "项目名称" --description "项目描述"
```

## 核心概念

### 任务分类

系统会将任务自动分类为以下类型：

| 任务类型 | 说明 | 常用Skill |
|---------|------|----------|
| document | 文档处理任务 | docx, pdf |
| presentation | 演示文稿制作 | pptx |
| data_analysis | 数据分析 | xlsx, data-analysis |
| visualization | 数据可视化 | chart-visualization |
| web_development | Web开发 | 各种框架Skill |
| research | 研究调研 | WebSearch, WebFetch |
| automation | 自动化任务 | Schedule |

### Skill数据库

系统内置常见Skill的元数据：
- **docx**: Word文档创建和编辑
- **pptx**: PowerPoint演示文稿
- **xlsx**: Excel表格处理
- **pdf**: PDF文档操作
- **data-analysis**: 数据分析和统计
- **chart-visualization**: 图表可视化
- **WebSearch/WebFetch**: 网络搜索和信息获取
- **Schedule**: 定时任务管理

## 使用流程

### 1. 任务分析

```bash
python scripts/analyze_task.py "帮我创建一个关于AI趋势的报告PPT"
```

输出示例：
```json
{
  "task_type": "presentation",
  "keywords": ["AI", "趋势", "报告", "PPT"],
  "complexity": "medium",
  "estimated_steps": 5
}
```

### 2. 生成执行计划

```bash
python scripts/generate_plan.py --project "AI趋势报告" --description "创建一个关于2024年AI发展趋势的演示文稿"
```

输出示例：
```markdown
# AI趋势报告 - 执行计划

## 阶段1: 调研与资料收集
- [ ] 使用 WebSearch 搜索2024年AI发展趋势
- [ ] 使用 WebFetch 获取权威报告内容
- [ ] 整理关键数据和观点

## 阶段2: 内容规划
- [ ] 确定PPT结构和章节
- [ ] 编写每页的内容大纲
- [ ] 规划图表和可视化需求

## 阶段3: 演示文稿制作
- [ ] 使用 pptx Skill创建PPT
- [ ] 使用 chart-visualization 生成数据图表
- [ ] 完善排版和设计

## 推荐使用的Skill
- pptx: 演示文稿制作
- WebSearch: 信息搜索
- chart-visualization: 数据可视化
```

### 3. 获取Skill推荐

```bash
python scripts/recommend_skills.py --task "数据分析并生成可视化报告" --format json
```

## 在SOLO中使用

当你在SOLO中创建新任务时，系统会自动：

1. **解析任务描述** - 识别任务类型和关键需求
2. **创建计划表** - 生成TodoWrite工具调用建议
3. **推荐Skill** - 列出可能用到的Skill

示例交互：

```
用户: 我要做一个市场分析报告，包含数据图表

SOLO: 
📋 任务分析完成
类型: data_analysis + presentation
复杂度: 高

📋 建议的计划表:
TodoWrite({
  "todos": [
    {"content": "收集市场数据", "status": "pending", "priority": "high"},
    {"content": "数据分析处理", "status": "pending", "priority": "high"},
    {"content": "生成可视化图表", "status": "pending", "priority": "medium"},
    {"content": "制作分析报告", "status": "pending", "priority": "medium"}
  ]
})

🔧 推荐使用的Skill:
1. xlsx - 数据处理和分析
2. chart-visualization - 生成图表
3. docx - 创建分析报告文档
4. WebSearch - 搜索市场数据
```

## 扩展Skill数据库

你可以通过编辑 `data/skills_db.json` 来添加新的Skill：

```json
{
  "your-skill": {
    "name": "your-skill",
    "description": "Skill描述",
    "category": "category",
    "triggers": ["关键词1", "关键词2"],
    "related_tasks": ["task_type1", "task_type2"]
  }
}
```

## 配置文件

### skills_db.json

Skill数据库，包含所有可用Skill的元数据。

### task_patterns.json

任务模式匹配规则，用于识别任务类型。

## 依赖

- Python 3.8+
- 无外部依赖（仅使用标准库）

## 集成到SOLO

将本Skill放入SOLO的skills目录后，SOLO会自动识别并在适当时机调用。

---

**提示**: 这个Skill本身也是一个示例，展示了如何创建一个结构化的SOLO Skill。
