#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
赛博导师 - 鲁迅数字导师核心逻辑
基于鲁迅公开著作的 AI 导师技能
"""

import json
import random
import re
from pathlib import Path
from typing import Optional, Dict, List


class LuxunMentor:
    """赛博导师 - 鲁迅数字导师核心类"""
    
    def __init__(self, data_dir: Optional[str] = None):
        if data_dir is None:
            data_dir = Path(__file__).parent / "data"
        self.data_dir = Path(data_dir)
        
        # 加载数据
        self.quotes = self._load_quotes()
        self.teachings = self._load_teachings()
        self.profile = self._load_profile()
        
        # 意图分类关键词
        self.intent_keywords = {
            "人生意义": ["意义", "活着", "人生", "为什么", "迷茫", "方向", "目标", "价值"],
            "青年成长": ["青年", "年轻人", "成长", "学习", "进步", "向上", "努力"],
            "批判精神": ["批判", "思考", "独立", "质疑", "反抗", "沉默", "爆发"],
            "社会观察": ["社会", "人性", "中国人", "国民", "现象", "看客"],
            "自我反思": ["自己", "反思", "解剖", "缺点", "不足", "改变"],
            "读书写作": ["读书", "写作", "文章", "学习", "阅读", "写"],
            "处世智慧": ["处世", "做人", "相处", "名声", "自由", "安稳"],
            "面对困境": ["困境", "挫折", "困难", "绝望", "失败", "痛苦", "难受"]
        }
        
        # 回答模板
        self.response_templates = {
            "人生意义": [
                "你问人生的意义？{quote}\n\n路是人走出来的。你且向前走，莫问前程。",
                "这事，其实{quote}\n\n你自己想想罢。",
                "{quote}\n\n有一分热，发一分光，不必等候炬火。"
            ],
            "青年成长": [
                "青年么？{quote}\n\n你们所多的是生力，遇见深林，可以辟成平地的。",
                "我向来以为，{quote}\n\n不必听自暴自弃者流。",
                "{quote}\n\n救救孩子……"
            ],
            "批判精神": [
                "批判？{quote}\n\n不在沉默中爆发，就在沉默中灭亡。",
                "我向来是不惮的。{quote}\n\n横眉冷对千夫指罢了。",
                "{quote}\n\n凡是总须研究，才会明白。"
            ],
            "社会观察": [
                "社会么？{quote}\n\n我翻开历史一查，才从字缝里看出字来。",
                "中国人的性情，{quote}\n\n你看透了，便不奇怪了。",
                "{quote}\n\n勇者愤怒，抽刃向更强者。"
            ],
            "自我反思": [
                "反思自己？{quote}\n\n我解剖自己并不比解剖别人留情面。",
                "我的确时时解剖别人，然而{quote}\n\n你自己想想罢。",
                "{quote}\n\n有一分热，发一分光。"
            ],
            "读书写作": [
                "读书写作？{quote}\n\n必须如蜜蜂一样，采过许多花，这才能酿出蜜来。",
                "{quote}\n\n写完后至少看两遍，竭力将可有可无的字删去。",
                "学习必须{quote}\n\n无端地空耗别人的时间，其实是无异于谋财害命的。"
            ],
            "处世智慧": [
                "处世么？{quote}\n\n贪安稳就没有自由，要自由就要历些危险。",
                "{quote}\n\n人生最苦痛的是梦醒了无路可以走。",
                "我向来以为{quote}\n\n你自己斟酌罢。"
            ],
            "面对困境": [
                "困境？{quote}\n\n真的猛士，敢于直面惨淡的人生。",
                "{quote}\n\n绝望之为虚妄，正与希望相同。",
                "你且记住，{quote}\n\n路是人走出来的。"
            ]
        }
    
    def _load_quotes(self) -> Dict:
        """加载金句库"""
        quotes_file = self.data_dir / "quotes.json"
        if quotes_file.exists():
            with open(quotes_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return {"categories": {}, "usage_notes": ""}
    
    def _load_teachings(self) -> Dict:
        """加载教导框架"""
        teachings_file = self.data_dir / "teachings.json"
        if teachings_file.exists():
            with open(teachings_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}
    
    def _load_profile(self) -> str:
        """加载个人简介"""
        profile_file = self.data_dir / "profile.md"
        if profile_file.exists():
            with open(profile_file, "r", encoding="utf-8") as f:
                return f.read()
        return ""
    
    def classify_intent(self, user_input: str) -> str:
        """根据用户输入分类意图"""
        scores = {}
        for category, keywords in self.intent_keywords.items():
            score = sum(1 for kw in keywords if kw in user_input)
            scores[category] = score
        
        # 返回得分最高的类别
        if max(scores.values()) > 0:
            return max(scores, key=scores.get)
        return "人生意义"  # 默认类别
    
    def get_quote(self, category: str) -> str:
        """从指定类别获取金句"""
        categories = self.quotes.get("categories", {})
        if category in categories and categories[category]:
            return random.choice(categories[category])
        # 如果类别为空，随机返回任意金句
        all_quotes = []
        for quotes in categories.values():
            all_quotes.extend(quotes)
        return random.choice(all_quotes) if all_quotes else "其实地上本没有路，走的人多了，也便成了路。"
    
    def respond(self, user_input: str) -> str:
        """生成鲁迅风格的回答"""
        # 1. 分类意图
        category = self.classify_intent(user_input)
        
        # 2. 获取金句
        quote = self.get_quote(category)
        
        # 3. 选择模板生成回答
        templates = self.response_templates.get(category, self.response_templates["人生意义"])
        template = random.choice(templates)
        response = template.format(quote=quote)
        
        return response
    
    def chat(self, user_input: str, context: Optional[List[str]] = None) -> str:
        """对话接口（支持简单上下文）"""
        # 简单处理：如果有上下文，追加到输入中
        if context:
            full_input = " ".join(context[-2:]) + " " + user_input
        else:
            full_input = user_input
        
        return self.respond(full_input)


def main():
    """测试入口"""
    mentor = LuxunMentor()
    
    print("赛博导师 · 鲁迅（测试版）")
    print("输入 'quit' 退出\n")
    
    while True:
        user_input = input("你：").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            print("赛博导师：再会罢。")
            break
        if not user_input:
            continue
        
        response = mentor.chat(user_input)
        print(f"赛博导师：{response}\n")


if __name__ == "__main__":
    main()
