#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用示例 - 展示如何使用Skill Recommender
"""

import sys
import os

# 添加scripts目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from task_analyzer import TaskAnalyzer
from skill_recommender import SkillRecommender
from plan_generator import PlanGenerator


def example_1_task_analysis():
    """示例1: 任务分析"""
    print("=" * 60)
    print("示例1: 任务分析")
    print("=" * 60)
    
    analyzer = TaskAnalyzer()
    
    tasks = [
        "帮我创建一个关于人工智能发展趋势的PPT",
        "需要分析销售数据并生成可视化报告",
        "撰写一份产品市场调研报告",
        "设置一个每天自动备份数据的定时任务"
    ]
    
    for task in tasks:
        print(f"\n任务: {task}")
        result = analyzer.analyze(task)
        print(f"  类型: {result['primary_type']}")
        print(f"  复杂度: {result['complexity']}")
        print(f"  关键词: {', '.join(result['keywords'][:5])}")


def example_2_skill_recommendation():
    """示例2: Skill推荐"""
    print("\n" + "=" * 60)
    print("示例2: Skill推荐")
    print("=" * 60)
    
    recommender = SkillRecommender()
    
    tasks = [
        "创建一个包含数据图表的业务报告PPT",
        "分析CSV数据并生成统计报告",
        "搜索最新的AI技术发展趋势"
    ]
    
    for task in tasks:
        print(f"\n任务: {task}")
        result = recommender.recommend(task, top_n=3)
        print("推荐的Skill:")
        for rec in result['recommendations']:
            print(f"  - {rec['name']} (匹配度: {rec['match_score']})")
            print(f"    {rec['description']}")


def example_3_plan_generation():
    """示例3: 计划生成"""
    print("\n" + "=" * 60)
    print("示例3: 计划生成")
    print("=" * 60)
    
    generator = PlanGenerator()
    
    # 生成SOLO格式的建议
    plan = generator.generate_plan(
        project_name="2024年AI趋势报告",
        description="创建一个关于2024年人工智能发展趋势的演示文稿，包含市场数据和技术分析"
    )
    
    print("\nSOLO交互格式:")
    print(generator.format_plan(plan, format_type="solo"))


def example_4_custom_workflow():
    """示例4: 自定义工作流"""
    print("\n" + "=" * 60)
    print("示例4: 自定义工作流")
    print("=" * 60)
    
    # 模拟SOLO接收到用户任务
    user_input = "帮我做一个产品发布会的PPT，需要包含市场数据和竞品分析"
    
    print(f"用户输入: {user_input}")
    print("\nSOLO处理流程:")
    
    # 1. 分析任务
    analyzer = TaskAnalyzer()
    analysis = analyzer.analyze(user_input)
    print(f"\n1. 任务分析完成")
    print(f"   - 识别类型: {analysis['primary_type']}")
    print(f"   - 评估复杂度: {analysis['complexity']}")
    
    # 2. 推荐Skill
    recommender = SkillRecommender()
    skill_result = recommender.recommend(user_input, top_n=3)
    print(f"\n2. Skill推荐完成")
    for rec in skill_result['recommendations']:
        print(f"   - {rec['name']}: {rec['reason']}")
    
    # 3. 生成计划
    generator = PlanGenerator()
    plan = generator.generate_plan(
        project_name="产品发布会PPT",
        description=user_input
    )
    print(f"\n3. 计划生成完成")
    print(f"   - 生成 {len(plan['todo_write']['todos'])} 个任务")
    print(f"   - 分为 {len(plan['phases'])} 个阶段")
    
    # 4. 输出SOLO建议
    print(f"\n4. SOLO建议输出:")
    print("-" * 40)
    print(generator.format_plan(plan, format_type="solo"))


def main():
    """运行所有示例"""
    print("\n" + "🚀 Skill Recommender 使用示例".center(60))
    print()
    
    example_1_task_analysis()
    example_2_skill_recommendation()
    example_3_plan_generation()
    example_4_custom_workflow()
    
    print("\n" + "=" * 60)
    print("所有示例运行完成!")
    print("=" * 60)


if __name__ == '__main__':
    main()
