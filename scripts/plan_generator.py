#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
计划生成模块 - 根据任务分析生成执行计划和TodoWrite调用
"""

import json
import os
from typing import Dict, List, Any
from task_analyzer import TaskAnalyzer
from skill_recommender import SkillRecommender


class PlanGenerator:
    """计划生成器 - 创建结构化的任务执行计划"""
    
    def __init__(self, data_dir: str = None):
        """初始化生成器"""
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        
        self.data_dir = data_dir
        self.analyzer = TaskAnalyzer(data_dir)
        self.recommender = SkillRecommender(data_dir)
    
    def generate_plan(self, project_name: str, description: str) -> Dict[str, Any]:
        """
        生成完整的项目计划
        
        Args:
            project_name: 项目名称
            description: 项目描述
            
        Returns:
            包含计划详情、TodoWrite调用、Skill推荐的字典
        """
        # 分析任务
        analysis = self.analyzer.analyze(description)
        
        # 获取Skill推荐
        skill_recommendations = self.recommender.recommend(description)
        
        # 生成执行阶段
        phases = self._generate_phases(analysis, skill_recommendations)
        
        # 生成TodoWrite调用
        todo_write = self._generate_todo_write(project_name, phases, analysis)
        
        # 生成SOLO交互建议
        solo_suggestions = self._generate_solo_suggestions(analysis, skill_recommendations)
        
        return {
            "project_name": project_name,
            "description": description,
            "analysis": analysis,
            "phases": phases,
            "todo_write": todo_write,
            "skill_recommendations": skill_recommendations["recommendations"],
            "solo_suggestions": solo_suggestions
        }
    
    def _generate_phases(self, analysis: Dict, skill_recommendations: Dict) -> List[Dict]:
        """生成执行阶段"""
        phases = []
        task_type = analysis["primary_type"]
        complexity = analysis["complexity"]
        
        # 根据任务类型定义阶段模板
        phase_templates = {
            "document": [
                {
                    "name": "资料收集与调研",
                    "description": "收集相关资料和信息",
                    "default_tasks": ["收集背景资料", "整理参考文献"],
                    "suggested_skills": ["WebSearch", "WebFetch"]
                },
                {
                    "name": "内容规划",
                    "description": "确定文档结构和内容大纲",
                    "default_tasks": ["制定文档结构", "编写内容大纲"],
                    "suggested_skills": ["docx"]
                },
                {
                    "name": "文档撰写",
                    "description": "编写文档内容",
                    "default_tasks": ["撰写正文内容", "完善章节细节"],
                    "suggested_skills": ["docx"]
                },
                {
                    "name": "审阅与完善",
                    "description": "检查和完善文档",
                    "default_tasks": ["内容审校", "格式调整"],
                    "suggested_skills": ["docx"]
                }
            ],
            "presentation": [
                {
                    "name": "调研与资料收集",
                    "description": "收集演示所需的信息和数据",
                    "default_tasks": ["搜索相关资料", "整理关键数据"],
                    "suggested_skills": ["WebSearch", "WebFetch"]
                },
                {
                    "name": "内容规划",
                    "description": "确定PPT结构和内容大纲",
                    "default_tasks": ["设计PPT结构", "编写每页大纲"],
                    "suggested_skills": ["pptx"]
                },
                {
                    "name": "视觉素材准备",
                    "description": "准备图表、图片等视觉素材",
                    "default_tasks": ["生成数据图表", "收集/生成配图"],
                    "suggested_skills": ["chart-visualization", "GenerateImage"]
                },
                {
                    "name": "演示文稿制作",
                    "description": "使用pptx创建演示文稿",
                    "default_tasks": ["创建PPT文件", "完善排版设计"],
                    "suggested_skills": ["pptx"]
                }
            ],
            "data_analysis": [
                {
                    "name": "数据收集",
                    "description": "获取分析所需的数据",
                    "default_tasks": ["收集数据源", "数据导入"],
                    "suggested_skills": ["WebSearch", "xlsx"]
                },
                {
                    "name": "数据清洗",
                    "description": "处理和清洗原始数据",
                    "default_tasks": ["数据清洗", "格式标准化"],
                    "suggested_skills": ["xlsx", "data-analysis"]
                },
                {
                    "name": "数据分析",
                    "description": "执行统计分析和计算",
                    "default_tasks": ["统计分析", "数据计算"],
                    "suggested_skills": ["data-analysis", "xlsx"]
                },
                {
                    "name": "结果可视化",
                    "description": "生成图表展示分析结果",
                    "default_tasks": ["生成可视化图表", "制作数据看板"],
                    "suggested_skills": ["chart-visualization"]
                }
            ],
            "research": [
                {
                    "name": "信息搜索",
                    "description": "全面搜索相关信息",
                    "default_tasks": ["关键词搜索", "资料收集"],
                    "suggested_skills": ["WebSearch"]
                },
                {
                    "name": "深度调研",
                    "description": "深入分析关键信息源",
                    "default_tasks": ["详细阅读", "内容提取"],
                    "suggested_skills": ["WebFetch"]
                },
                {
                    "name": "信息整理",
                    "description": "整理和归纳调研结果",
                    "default_tasks": ["信息分类", "要点提炼"],
                    "suggested_skills": ["docx", "xlsx"]
                }
            ],
            "automation": [
                {
                    "name": "需求分析",
                    "description": "明确自动化需求和目标",
                    "default_tasks": ["分析现有流程", "确定自动化范围"],
                    "suggested_skills": []
                },
                {
                    "name": "方案设计",
                    "description": "设计自动化方案",
                    "default_tasks": ["设计自动化流程", "选择工具方案"],
                    "suggested_skills": ["Task"]
                },
                {
                    "name": "开发实现",
                    "description": "编写自动化脚本或配置",
                    "default_tasks": ["编写脚本", "配置定时任务"],
                    "suggested_skills": ["Schedule", "Task"]
                },
                {
                    "name": "测试部署",
                    "description": "测试和部署自动化方案",
                    "default_tasks": ["功能测试", "正式部署"],
                    "suggested_skills": []
                }
            ],
            "general": [
                {
                    "name": "需求理解",
                    "description": "深入理解任务需求",
                    "default_tasks": ["分析任务要求", "明确交付标准"],
                    "suggested_skills": []
                },
                {
                    "name": "方案规划",
                    "description": "制定执行方案",
                    "default_tasks": ["设计解决方案", "制定执行计划"],
                    "suggested_skills": []
                },
                {
                    "name": "执行实施",
                    "description": "按计划执行任务",
                    "default_tasks": ["执行任务", "阶段性检查"],
                    "suggested_skills": []
                },
                {
                    "name": "验收完善",
                    "description": "检查和完善交付物",
                    "default_tasks": ["质量检查", "最终完善"],
                    "suggested_skills": []
                }
            ]
        }
        
        # 获取对应类型的阶段模板
        templates = phase_templates.get(task_type, phase_templates["general"])
        
        # 根据复杂度调整阶段数量
        if complexity == "low":
            templates = templates[:2]  # 简单任务只保留前2个阶段
        elif complexity == "medium":
            templates = templates[:3]  # 中等任务保留前3个阶段
        # 复杂任务保留所有阶段
        
        # 构建阶段列表
        for i, template in enumerate(templates, 1):
            phase = {
                "phase_id": i,
                "name": template["name"],
                "description": template["description"],
                "tasks": []
            }
            
            # 添加默认任务
            for task_desc in template["default_tasks"]:
                phase["tasks"].append({
                    "content": task_desc,
                    "status": "pending",
                    "priority": "high" if i == 1 else "medium"
                })
            
            # 添加推荐的Skill
            phase["suggested_skills"] = template["suggested_skills"]
            
            phases.append(phase)
        
        return phases
    
    def _generate_todo_write(self, project_name: str, phases: List[Dict], analysis: Dict) -> Dict:
        """生成TodoWrite调用"""
        todos = []
        
        for phase in phases:
            for task in phase["tasks"]:
                todo = {
                    "id": f"phase{phase['phase_id']}_{len(todos)}",
                    "content": f"[{phase['name']}] {task['content']}",
                    "status": "pending",
                    "priority": task["priority"]
                }
                todos.append(todo)
        
        return {
            "merge": False,
            "todos": todos
        }
    
    def _generate_solo_suggestions(self, analysis: Dict, skill_recommendations: Dict) -> List[str]:
        """生成SOLO交互建议"""
        suggestions = []
        
        # 建议使用的Skill
        top_skills = skill_recommendations["recommendations"][:3]
        if top_skills:
            skill_names = [s["name"] for s in top_skills]
            suggestions.append(f"建议使用 Skill: {', '.join(skill_names)}")
        
        # 根据任务类型给出特定建议
        task_type = analysis["primary_type"]
        if task_type == "document":
            suggestions.append("文档任务：先规划大纲，再逐步填充内容")
        elif task_type == "presentation":
            suggestions.append("演示任务：先收集素材，再统一设计风格")
        elif task_type == "data_analysis":
            suggestions.append("数据分析：确保数据质量，再进行分析")
        elif task_type == "research":
            suggestions.append("调研任务：多源验证，确保信息准确")
        
        # 复杂度建议
        complexity = analysis["complexity"]
        if complexity == "high":
            suggestions.append("这是一个复杂任务，建议分阶段完成，及时保存进度")
        
        return suggestions
    
    def format_plan(self, plan: Dict, format_type: str = "markdown") -> str:
        """格式化计划输出"""
        if format_type == "json":
            return json.dumps(plan, ensure_ascii=False, indent=2)
        
        elif format_type == "solo":
            # 生成SOLO可以直接使用的格式
            lines = []
            lines.append("📋 任务分析完成")
            lines.append(f"类型: {', '.join(plan['analysis']['task_types'])}")
            lines.append(f"复杂度: {plan['analysis']['complexity']}")
            lines.append("")
            lines.append("📋 建议的计划表:")
            lines.append("```")
            lines.append("TodoWrite({")
            lines.append(f'  "merge": false,')
            lines.append(f'  "todos": [')
            for i, todo in enumerate(plan['todo_write']['todos']):
                comma = "," if i < len(plan['todo_write']['todos']) - 1 else ""
                lines.append(f'    {{"content": "{todo["content"]}", "status": "pending", "priority": "{todo["priority"]}", "id": "{todo["id"]}"}}{comma}')
            lines.append("  ]")
            lines.append("})")
            lines.append("```")
            lines.append("")
            lines.append("🔧 推荐使用的Skill:")
            for rec in plan['skill_recommendations'][:5]:
                lines.append(f"- {rec['name']}: {rec['description']}")
            
            return "\n".join(lines)
        
        else:  # markdown
            lines = [f"# {plan['project_name']} - 执行计划\n"]
            lines.append(f"**项目描述**: {plan['description']}\n")
            lines.append(f"**任务类型**: {', '.join(plan['analysis']['task_types'])}\n")
            lines.append(f"**复杂度**: {plan['analysis']['complexity']}\n")
            
            lines.append("## 执行阶段\n")
            for phase in plan['phases']:
                lines.append(f"### 阶段{phase['phase_id']}: {phase['name']}")
                lines.append(f"{phase['description']}\n")
                
                if phase['tasks']:
                    lines.append("**任务列表**:")
                    for task in phase['tasks']:
                        lines.append(f"- [ ] {task['content']} (优先级: {task['priority']})")
                    lines.append("")
                
                if phase['suggested_skills']:
                    lines.append(f"**建议Skill**: {', '.join(phase['suggested_skills'])}\n")
            
            lines.append("## 推荐的Skill\n")
            for rec in plan['skill_recommendations']:
                lines.append(f"- **{rec['name']}** (匹配度: {rec['match_score']})")
                lines.append(f"  - {rec['description']}")
                lines.append(f"  - 💡 {rec['reason']}\n")
            
            return "\n".join(lines)


def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='生成项目执行计划')
    parser.add_argument('--project', '-p', required=True, help='项目名称')
    parser.add_argument('--description', '-d', required=True, help='项目描述')
    parser.add_argument('--format', '-f', choices=['markdown', 'json', 'solo'], 
                       default='markdown', help='输出格式')
    args = parser.parse_args()
    
    generator = PlanGenerator()
    plan = generator.generate_plan(args.project, args.description)
    
    print(generator.format_plan(plan, args.format))


if __name__ == '__main__':
    main()
