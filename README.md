# Skill Recommender for SOLO

一个智能Skill推荐系统，用于SOLO AI助手。分析项目任务，生成执行计划，并推荐相关Skill。

## 功能特点

- **任务智能分析**: 自动识别任务类型、复杂度和关键词
- **Skill推荐**: 根据任务特征推荐最适合的Skill
- **计划生成**: 自动生成结构化的执行计划和TodoWrite调用
- **SOLO集成**: 专为SOLO AI助手设计，提供交互式建议

## 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/skill-recommender.git
cd skill-recommender

# 无需安装依赖，仅使用Python标准库
```

## 使用方法

### 1. 命令行工具

```bash
# 分析任务
python scripts/task_analyzer.py "创建一个关于AI趋势的报告PPT"

# 推荐Skill
python scripts/skill_recommender.py --task "数据分析并生成可视化报告" --format table

# 生成完整计划
python scripts/plan_generator.py --project "AI趋势报告" --description "创建关于2024年AI发展趋势的演示文稿"
```

### 2. 在Python中使用

```python
from scripts.task_analyzer import TaskAnalyzer
from scripts.skill_recommender import SkillRecommender
from scripts.plan_generator import PlanGenerator

# 任务分析
analyzer = TaskAnalyzer()
analysis = analyzer.analyze("创建一个市场分析报告")
print(f"任务类型: {analysis['task_types']}")
print(f"复杂度: {analysis['complexity']}")

# Skill推荐
recommender = SkillRecommender()
recommendations = recommender.recommend("数据分析并生成可视化报告")
for rec in recommendations['recommendations']:
    print(f"{rec['name']}: {rec['description']}")

# 生成计划
generator = PlanGenerator()
plan = generator.generate_plan(
    project_name="市场分析报告",
    description="分析2024年市场趋势并生成报告"
)
print(generator.format_plan(plan, format_type="solo"))
```

### 3. 在SOLO中使用

将本Skill放入SOLO的skills目录后，SOLO会自动识别并在适当时机调用。

当用户创建新任务时，系统会：
1. 解析任务描述，识别任务类型
2. 生成TodoWrite工具调用建议
3. 列出可能用到的Skill

## 项目结构

```
skill-recommender/
├── SKILL.md                    # Skill文档（SOLO读取）
├── README.md                   # 项目说明
├── LICENSE                     # 许可证
├── data/
│   ├── skills_db.json         # Skill数据库
│   └── task_patterns.json     # 任务模式配置
└── scripts/
    ├── __init__.py
    ├── task_analyzer.py       # 任务分析模块
    ├── skill_recommender.py   # Skill推荐模块
    └── plan_generator.py      # 计划生成模块
```

## 配置说明

### Skill数据库 (data/skills_db.json)

定义所有可用的Skill及其元数据：

```json
{
  "skill-name": {
    "name": "skill-name",
    "description": "Skill描述",
    "category": "类别",
    "triggers": ["触发关键词"],
    "related_tasks": ["相关任务类型"],
    "priority": 1
  }
}
```

### 任务模式 (data/task_patterns.json)

定义任务类型识别规则和复杂度评估标准。

## 支持的Task类型

| 任务类型 | 说明 | 默认Skill |
|---------|------|----------|
| document | 文档处理 | docx, pdf |
| presentation | 演示文稿 | pptx, chart-visualization |
| data_analysis | 数据分析 | xlsx, data-analysis |
| visualization | 数据可视化 | chart-visualization |
| research | 研究调研 | WebSearch, WebFetch |
| automation | 自动化任务 | Schedule, Task |
| web_development | Web开发 | browser, Task |
| creative | 创意设计 | GenerateImage |

## 扩展开发

### 添加新的Skill

1. 在 `data/skills_db.json` 中添加Skill定义
2. 设置合适的触发词和相关任务类型
3. 调整优先级（1-5，数字越小优先级越高）

### 添加新的任务类型

1. 在 `data/task_patterns.json` 中添加任务类型定义
2. 配置关键词、匹配模式和默认Skill
3. 定义复杂度评估因子

## 示例输出

### 任务分析

```json
{
  "task_description": "创建一个关于AI趋势的报告PPT",
  "task_types": ["presentation", "research"],
  "primary_type": "presentation",
  "keywords": ["PPT", "演示", "报告", "AI", "趋势"],
  "complexity": "medium",
  "estimated_steps": "5-7"
}
```

### Skill推荐

```json
{
  "recommendations": [
    {
      "name": "pptx",
      "description": "PowerPoint演示文稿创建和编辑",
      "match_score": 3.5,
      "reason": "匹配关键词: PPT, 演示; 适用于presentation类型任务"
    },
    {
      "name": "WebSearch",
      "description": "网络搜索 - 获取实时信息",
      "match_score": 2.0,
      "reason": "适用于research类型任务"
    }
  ]
}
```

### 计划生成

```markdown
# AI趋势报告 - 执行计划

## 阶段1: 调研与资料收集
- [ ] 使用 WebSearch 搜索2024年AI发展趋势
- [ ] 使用 WebFetch 获取权威报告内容

## 阶段2: 内容规划
- [ ] 确定PPT结构和章节
- [ ] 编写每页的内容大纲

## 阶段3: 演示文稿制作
- [ ] 使用 pptx Skill创建PPT
- [ ] 使用 chart-visualization 生成数据图表
```

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

## 作者

Your Name - your.email@example.com
