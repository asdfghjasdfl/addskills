# Skill Recommender for SOLO

智能Skill推荐系统 — 分析任务、生成计划、推荐Skill。

## 快速开始

```bash
git clone https://github.com/asdfghjasdfl/addskills.git
cd addskills
```

无需安装额外依赖，仅使用Python标准库。

## 命令行使用

```bash
# 分析任务
python scripts/task_analyzer.py "创建一个AI趋势报告PPT"

# 推荐Skill
python scripts/skill_recommender.py --task "数据分析并生成可视化报告"

# 生成完整计划（SOLO格式）
python scripts/plan_generator.py --project "项目名" --description "任务描述" --format solo
```

## Python调用

```python
from scripts.task_analyzer import TaskAnalyzer
from scripts.skill_recommender import SkillRecommender
from scripts.plan_generator import PlanGenerator

# 分析任务
analysis = TaskAnalyzer().analyze("创建市场分析报告")

# 推荐Skill
result = SkillRecommender().recommend("数据分析并生成报告")

# 生成计划
plan = PlanGenerator().generate_plan("项目名", "任务描述")
print(PlanGenerator().format_plan(plan, "solo"))
```

## 项目结构

```
addskills/
├── SKILL.md                  # SOLO Skill文档
├── data/
│   ├── skills_db.json       # Skill数据库（可扩展）
│   └── task_patterns.json   # 任务匹配规则
└── scripts/
    ├── task_analyzer.py     # 任务分析
    ├── skill_recommender.py # Skill推荐
    └── plan_generator.py    # 计划生成
```

## 支持的任务类型

| 类型 | 说明 | 默认Skill |
|------|------|----------|
| document | 文档/报告 | docx, pdf |
| presentation | 演示文稿 | pptx, chart-visualization |
| data_analysis | 数据分析 | xlsx, data-analysis |
| visualization | 可视化 | chart-visualization |
| research | 调研 | WebSearch, WebFetch |
| automation | 自动化 | Schedule, Task |
| web_development | Web开发 | browser, Task |
| creative | 创意设计 | GenerateImage |

## 扩展

在 `data/skills_db.json` 中添加新Skill：

```json
{
  "your-skill": {
    "name": "your-skill",
    "description": "Skill描述",
    "category": "类别",
    "triggers": ["关键词1", "关键词2"],
    "related_tasks": ["相关任务类型"],
    "priority": 1
  }
}
```

在 `data/task_patterns.json` 中添加新任务类型。

## 许可证

MIT License
