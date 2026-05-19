#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Skill推荐模块 - 根据任务分析结果推荐合适的Skill
"""

import json
import os
from typing import Dict, List, Any, Tuple
from task_analyzer import TaskAnalyzer


class SkillRecommender:
    """Skill推荐器 - 基于任务分析推荐合适的Skill"""
    
    def __init__(self, data_dir: str = None):
        """初始化推荐器"""
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        
        self.data_dir = data_dir
        self.skills_db = self._load_skills_db()
        self.patterns = self._load_patterns()
        self.analyzer = TaskAnalyzer(data_dir)
    
    def _load_skills_db(self) -> Dict:
        """加载Skill数据库"""
        skills_path = os.path.join(self.data_dir, 'skills_db.json')
        try:
            with open(skills_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
    
    def _load_patterns(self) -> Dict:
        """加载任务模式"""
        patterns_path = os.path.join(self.data_dir, 'task_patterns.json')
        try:
            with open(patterns_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
    
    def recommend(self, task_description: str, top_n: int = 5) -> Dict[str, Any]:
        """
        为任务推荐Skill
        
        Args:
            task_description: 任务描述
            top_n: 返回前N个推荐
            
        Returns:
            包含推荐Skill列表和说明的字典
        """
        # 先分析任务
        analysis = self.analyzer.analyze(task_description)
        
        # 计算每个Skill的匹配分数
        skill_scores = {}
        
        for skill_name, skill_info in self.skills_db.items():
            score = self._calculate_skill_score(skill_info, analysis)
            if score > 0:
                skill_scores[skill_name] = {
                    "score": score,
                    "info": skill_info
                }
        
        # 按分数排序
        sorted_skills = sorted(
            skill_scores.items(),
            key=lambda x: (x[1]["score"], x[1]["info"].get("priority", 99)),
            reverse=True
        )
        
        # 构建推荐结果
        recommendations = []
        for skill_name, data in sorted_skills[:top_n]:
            recommendations.append({
                "name": skill_name,
                "description": data["info"]["description"],
                "category": data["info"]["category"],
                "match_score": data["score"],
                "reason": self._generate_reason(data["info"], analysis)
            })
        
        # 添加默认推荐
        default_skills = self._get_default_skills(analysis["task_types"])
        for skill_name in default_skills:
            if skill_name not in [r["name"] for r in recommendations]:
                skill_info = self.skills_db.get(skill_name, {})
                if skill_info:
                    recommendations.append({
                        "name": skill_name,
                        "description": skill_info["description"],
                        "category": skill_info["category"],
                        "match_score": 0.5,
                        "reason": "该任务类型的常用Skill"
                    })
        
        return {
            "task_analysis": analysis,
            "recommendations": recommendations[:top_n],
            "total_matches": len(sorted_skills)
        }
    
    def _calculate_skill_score(self, skill_info: Dict, analysis: Dict) -> float:
        """计算Skill与任务的匹配分数"""
        score = 0.0
        task_lower = analysis["task_description"].lower()
        
        # 1. 触发词匹配
        triggers = skill_info.get("triggers", [])
        for trigger in triggers:
            if trigger.lower() in task_lower:
                score += 1.0
        
        # 2. 任务类型关联
        related_tasks = skill_info.get("related_tasks", [])
        for task_type in analysis["task_types"]:
            if task_type in related_tasks:
                score += 2.0
        
        # 3. 关键词匹配
        keywords = analysis["keywords"]
        skill_name_lower = skill_info["name"].lower()
        for keyword in keywords:
            if keyword.lower() in skill_name_lower or skill_name_lower in keyword.lower():
                score += 0.5
        
        # 4. 优先级调整
        priority = skill_info.get("priority", 5)
        score = score * (1 + (6 - priority) * 0.1)  # 优先级越高，分数加成越多
        
        return round(score, 2)
    
    def _generate_reason(self, skill_info: Dict, analysis: Dict) -> str:
        """生成推荐理由"""
        reasons = []
        task_lower = analysis["task_description"].lower()
        
        # 检查触发词匹配
        matched_triggers = []
        for trigger in skill_info.get("triggers", []):
            if trigger.lower() in task_lower:
                matched_triggers.append(trigger)
        
        if matched_triggers:
            reasons.append(f"匹配关键词: {', '.join(matched_triggers[:3])}")
        
        # 检查任务类型关联
        related_tasks = skill_info.get("related_tasks", [])
        for task_type in analysis["task_types"]:
            if task_type in related_tasks:
                reasons.append(f"适用于{task_type}类型任务")
                break
        
        return "; ".join(reasons) if reasons else "根据任务特征推荐"
    
    def _get_default_skills(self, task_types: List[str]) -> List[str]:
        """获取任务类型的默认Skill"""
        defaults = []
        for task_type in task_types:
            type_config = self.patterns.get("task_types", {}).get(task_type, {})
            defaults.extend(type_config.get("default_skills", []))
        return list(set(defaults))  # 去重
    
    def format_recommendations(self, result: Dict, format_type: str = "text") -> str:
        """格式化推荐结果"""
        if format_type == "json":
            return json.dumps(result, ensure_ascii=False, indent=2)
        
        elif format_type == "markdown":
            lines = ["# Skill推荐结果\n"]
            lines.append(f"**任务描述**: {result['task_analysis']['task_description']}\n")
            lines.append(f"**任务类型**: {', '.join(result['task_analysis']['task_types'])}\n")
            lines.append(f"**复杂度**: {result['task_analysis']['complexity']}\n")
            lines.append("## 推荐的Skill\n")
            
            for i, rec in enumerate(result['recommendations'], 1):
                lines.append(f"{i}. **{rec['name']}** (匹配度: {rec['match_score']})")
                lines.append(f"   - {rec['description']}")
                lines.append(f"   - 💡 {rec['reason']}\n")
            
            return "\n".join(lines)
        
        else:  # text format
            lines = ["\n🔧 Skill推荐", "=" * 50]
            lines.append(f"任务: {result['task_analysis']['task_description']}")
            lines.append(f"类型: {', '.join(result['task_analysis']['task_types'])}")
            lines.append(f"复杂度: {result['task_analysis']['complexity']}")
            lines.append("\n推荐Skill:")
            
            for i, rec in enumerate(result['recommendations'], 1):
                lines.append(f"\n{i}. {rec['name']} (匹配度: {rec['match_score']})")
                lines.append(f"   {rec['description']}")
                lines.append(f"   💡 {rec['reason']}")
            
            lines.append("=" * 50)
            return "\n".join(lines)


def main():
    """命令行入口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='推荐适合任务的Skill')
    parser.add_argument('--task', '-t', required=True, help='任务描述')
    parser.add_argument('--format', '-f', choices=['text', 'json', 'markdown'], 
                       default='text', help='输出格式')
    parser.add_argument('--top', '-n', type=int, default=5, help='推荐数量')
    args = parser.parse_args()
    
    recommender = SkillRecommender()
    result = recommender.recommend(args.task, top_n=args.top)
    
    print(recommender.format_recommendations(result, args.format))


if __name__ == '__main__':
    main()
