#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
任务分析模块 - 分析用户输入的任务描述，识别任务类型和复杂度
"""

import json
import re
import os
from typing import Dict, List, Tuple, Any


class TaskAnalyzer:
    """任务分析器 - 解析任务描述并提取关键信息"""
    
    def __init__(self, data_dir: str = None):
        """初始化分析器，加载任务模式配置"""
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
        
        self.data_dir = data_dir
        self.patterns = self._load_patterns()
        self.skills_db = self._load_skills_db()
    
    def _load_patterns(self) -> Dict:
        """加载任务模式配置"""
        patterns_path = os.path.join(self.data_dir, 'task_patterns.json')
        try:
            with open(patterns_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return self._get_default_patterns()
    
    def _load_skills_db(self) -> Dict:
        """加载Skill数据库"""
        skills_path = os.path.join(self.data_dir, 'skills_db.json')
        try:
            with open(skills_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
    
    def _get_default_patterns(self) -> Dict:
        """返回默认的任务模式"""
        return {
            "task_types": {
                "document": {
                    "keywords": ["文档", "word", "报告", "论文"],
                    "default_skills": ["docx"]
                },
                "presentation": {
                    "keywords": ["ppt", "演示", "幻灯片"],
                    "default_skills": ["pptx"]
                },
                "data_analysis": {
                    "keywords": ["数据", "分析", "excel"],
                    "default_skills": ["xlsx", "data-analysis"]
                }
            },
            "complexity_indicators": {
                "high": ["复杂", "大型", "重要"],
                "medium": ["一般", "常规"],
                "low": ["简单", "快速", "草稿"]
            }
        }
    
    def analyze(self, task_description: str) -> Dict[str, Any]:
        """
        分析任务描述
        
        Args:
            task_description: 用户的任务描述
            
        Returns:
            包含任务类型、关键词、复杂度等信息的字典
        """
        task_lower = task_description.lower()
        
        # 识别任务类型
        task_types = self._identify_task_types(task_lower)
        
        # 提取关键词
        keywords = self._extract_keywords(task_lower)
        
        # 评估复杂度
        complexity = self._assess_complexity(task_lower, task_types)
        
        # 估算步骤数
        estimated_steps = self._estimate_steps(complexity)
        
        return {
            "task_description": task_description,
            "task_types": task_types,
            "primary_type": task_types[0] if task_types else "general",
            "keywords": keywords,
            "complexity": complexity,
            "estimated_steps": estimated_steps,
            "language": self._detect_language(task_description)
        }
    
    def _identify_task_types(self, task_lower: str) -> List[str]:
        """识别任务类型"""
        matched_types = []
        type_scores = {}
        
        for task_type, config in self.patterns.get("task_types", {}).items():
            score = 0
            
            # 关键词匹配
            for keyword in config.get("keywords", []):
                if keyword.lower() in task_lower:
                    score += 1
            
            # 正则模式匹配
            for pattern in config.get("patterns", []):
                if re.search(pattern, task_lower, re.IGNORECASE):
                    score += 2
            
            if score > 0:
                type_scores[task_type] = score
        
        # 按分数排序
        sorted_types = sorted(type_scores.items(), key=lambda x: x[1], reverse=True)
        return [t[0] for t in sorted_types[:3]]  # 返回前3个最匹配的类型
    
    def _extract_keywords(self, task_lower: str) -> List[str]:
        """提取关键词"""
        keywords = []
        
        # 从所有任务类型中收集匹配的关键词
        for task_type, config in self.patterns.get("task_types", {}).items():
            for keyword in config.get("keywords", []):
                if keyword.lower() in task_lower and keyword not in keywords:
                    keywords.append(keyword)
        
        # 从Skill数据库中匹配
        for skill_name, skill_info in self.skills_db.items():
            for trigger in skill_info.get("triggers", []):
                if trigger.lower() in task_lower and trigger not in keywords:
                    keywords.append(trigger)
        
        return keywords[:10]  # 限制关键词数量
    
    def _assess_complexity(self, task_lower: str, task_types: List[str]) -> str:
        """评估任务复杂度"""
        complexity_scores = {"high": 0, "medium": 0, "low": 0}
        
        # 基于复杂度指示词评分
        indicators = self.patterns.get("complexity_indicators", {})
        for level, words in indicators.items():
            for word in words:
                if word in task_lower:
                    complexity_scores[level] += 1
        
        # 基于任务类型调整
        for task_type in task_types:
            type_config = self.patterns.get("task_types", {}).get(task_type, {})
            complexity_factors = type_config.get("complexity_factors", {})
            for level, factors in complexity_factors.items():
                for factor in factors:
                    if factor in task_lower:
                        complexity_scores[level] += 1
        
        # 基于描述长度调整
        desc_length = len(task_lower)
        if desc_length > 100:
            complexity_scores["high"] += 1
        elif desc_length > 50:
            complexity_scores["medium"] += 1
        else:
            complexity_scores["low"] += 1
        
        # 返回最高分的复杂度
        return max(complexity_scores, key=complexity_scores.get) or "medium"
    
    def _estimate_steps(self, complexity: str) -> str:
        """估算任务步骤数"""
        return self.patterns.get("step_estimates", {}).get(complexity, "5-7")
    
    def _detect_language(self, text: str) -> str:
        """检测文本语言"""
        # 简单检测：如果包含中文字符，返回中文
        chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', text))
        total_chars = len(text)
        
        if chinese_chars > total_chars * 0.1:
            return "zh"
        return "en"


def main():
    """命令行入口"""
    import sys
    import argparse
    
    parser = argparse.ArgumentParser(description='分析任务描述')
    parser.add_argument('task', help='任务描述')
    parser.add_argument('--format', choices=['json', 'text'], default='text',
                       help='输出格式')
    args = parser.parse_args()
    
    analyzer = TaskAnalyzer()
    result = analyzer.analyze(args.task)
    
    if args.format == 'json':
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("\n📋 任务分析结果")
        print("=" * 50)
        print(f"任务描述: {result['task_description']}")
        print(f"主要类型: {result['primary_type']}")
        print(f"所有类型: {', '.join(result['task_types'])}")
        print(f"关键词: {', '.join(result['keywords'])}")
        print(f"复杂度: {result['complexity']}")
        print(f"预估步骤: {result['estimated_steps']}")
        print("=" * 50)


if __name__ == '__main__':
    main()
