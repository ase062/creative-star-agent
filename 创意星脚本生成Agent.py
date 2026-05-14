import json
import re
import random
import copy
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum

class Industry(Enum):
    """行业枚举"""
    CATERING = "餐饮"
    CLOTHING = "服装"
    USED_CAR = "二手车"
    BNB = "民宿"
    GENERAL = "通用"

@dataclass
class Questionnaire:
    """问卷数据类"""
    industry: Industry
    advantages: str           # 优势
    customer_group: str      # 客群
    shooting_capability: str # 拍摄能力
    show_face: bool         # 是否露脸
    frequency: str          # 发布频率
    goal: str              # 目标
    positioning: str       # 定位

@dataclass
class VideoScript:
    """视频脚本数据类"""
    title: str              # 标题
    hook_3s: str           # 3秒钩子
    full_script: str       # 完整口播
    shooting_points: List[str]  # 拍摄要点
    storyboards: Optional[List[str]] = None  # 分镜（可选）

@dataclass
class ProfileSuggestion:
    """账号资料建议"""
    nickname: str          # 昵称
    bio: str              # 简介
    avatar_suggestion: str # 头像建议
    one_line_positioning: str  # 一句话定位

class IndustryPlaybook:
    """行业Playbook"""
    
    # 行业维度规则注册表
    _dimension_rules: Dict[str, Dict[str, Any]] = {
        "餐饮": {
            "hook_templates": [
                "这家店{advantage}，客人排到马路对面！",
                "老板亲自揭秘：为什么我们的{product}这么好吃？",
                "后厨实拍：{advantage}的制作过程全公开！"
            ],
            "key_elements": ["食材", "口味", "卫生", "性价比"],
            "scene_keywords": ["探店", "试吃", "制作过程", "顾客反馈"]
        },
        "服装": {
            "hook_templates": [
                "这件衣服{advantage}，闺蜜看了都问链接！",
                "店主自留款：{advantage}，上身效果绝了！",
                "揭秘服装店：为什么我们的衣服{advantage}？"
            ],
            "key_elements": ["版型", "面料", "搭配", "价格"],
            "scene_keywords": ["上身展示", "搭配教程", "面料特写", "店面实拍"]
        },
        "二手车": {
            "hook_templates": [
                "这辆{car_type}{advantage}，同行都想来收！",
                "实拍检测：{advantage}的车到底值不值？",
                "老板说漏嘴：二手车{advantage}的秘诀是..."
            ],
            "key_elements": ["车况", "价格", "保养记录", "配置"],
            "scene_keywords": ["外观展示", "内饰细节", "路试实拍", "检测过程"]
        },
        "民宿": {
            "hook_templates": [
                "这个民宿{advantage}，网友催我发定位！",
                "民宿主理人带你逛：{advantage}的秘密空间",
                "睡醒就能看到{advantage}，这样的民宿你打几分？"
            ],
            "key_elements": ["环境", "设施", "服务", "特色"],
            "scene_keywords": ["房间展示", "周边环境", "特色体验", "客人互动"]
        }
    }
    
    @classmethod
    def get_industry_rules(cls, industry: Industry) -> Dict[str, Any]:
        """获取行业规则"""
        industry_name = industry.value
        if industry_name in cls._dimension_rules:
            return cls._dimension_rules[industry_name]
        # Fallback通用规则
        return {
            "hook_templates": [
                "我们的{advantage}，客户都说好！",
                "揭秘：我们如何做到{advantage}？",
                "实地探访：{advantage}的背后故事"
            ],
            "key_elements": ["品质", "服务", "价格", "体验"],
            "scene_keywords": ["工作现场", "客户反馈", "产品特写", "团队展示"]
        }
    
    @classmethod
    def generate_hook(cls, industry: Industry, advantage: str, **extra_kwargs) -> str:
        """生成3秒钩子"""
        rules = cls.get_industry_rules(industry)
        template = random.choice(rules["hook_templates"])
        # 合并所有参数，缺失的占位符用优势兜底
        format_args = {"advantage": advantage}
        format_args.update(extra_kwargs)
        format_args.setdefault("product", advantage)
        format_args.setdefault("car_type", advantage)
        format_args.setdefault("view", advantage)
        return template.format(**format_args)

class CreativeStarAgent:
    """创意星核心Agent"""
    
    def __init__(self):
        self.playbook = IndustryPlaybook()
    
    def generate_profile_suggestion(self, questionnaire: Questionnaire) -> ProfileSuggestion:
        """生成账号资料建议"""
        industry_name = questionnaire.industry.value
        
        # 生成昵称（简化版）
        if questionnaire.positioning:
            base_nickname = questionnaire.positioning.replace(" ", "")
        else:
            base_nickname = industry_name
            
        nickname = f"{base_nickname}主理人"
        
        # 生成简介
        bio_parts = []
        bio_parts.append(f"深耕{industry_name}行业")
        bio_parts.append(f"擅长：{questionnaire.advantages}")
        bio_parts.append(f"服务客群：{questionnaire.customer_group}")
        bio = " | ".join(bio_parts)
        
        # 头像建议
        if questionnaire.show_face:
            avatar_suggestion = "建议使用真人头像，展现自信微笑，背景与行业相关"
        else:
            avatar_suggestion = "建议使用品牌Logo或特色产品图片，突出专业感"
        
        # 一句话定位
        positioning_phrase = f"让您的{industry_name}生意在抖音上火起来！"
        
        return ProfileSuggestion(
            nickname=nickname,
            bio=bio,
            avatar_suggestion=avatar_suggestion,
            one_line_positioning=positioning_phrase
        )
    
    def generate_video_script(self, questionnaire: Questionnaire, 
                             script_index: int = 1) -> VideoScript:
        """生成单期视频脚本"""
        industry = questionnaire.industry
        
        # 生成标题
        title = f"{industry.value}人的一天｜第{script_index}期"
        
        # 生成3秒钩子
        hook_3s = self.playbook.generate_hook(industry, questionnaire.advantages)
        
        # 生成完整口播
        full_script_parts = []
        full_script_parts.append(hook_3s)
        full_script_parts.append(f"大家好，我是一名{industry.value}人。")
        full_script_parts.append(f"我们的优势是：{questionnaire.advantages}")
        full_script_parts.append(f"主要服务：{questionnaire.customer_group}")
        full_script_parts.append(f"我们的目标是：{questionnaire.goal}")
        
        if questionnaire.positioning:
            full_script_parts.append(f"我们的定位是：{questionnaire.positioning}")
            
        full_script = "\n".join(full_script_parts)
        
        # 拍摄要点
        shooting_points = []
        rules = self.playbook.get_industry_rules(industry)
        
        shooting_points.append(f"突出表现：{questionnaire.advantages}")
        
        if questionnaire.show_face:
            shooting_points.append("店主需要出镜，展现亲和力")
        else:
            shooting_points.append("重点拍摄产品/场景，避免人物特写")
            
        shooting_points.append(f"拍摄能力：{questionnaire.shooting_capability}")
        
        for keyword in rules["scene_keywords"][:2]:  # 取前2个关键词
            shooting_points.append(f"包含{keyword}场景")
        
        # 分镜（按需生成）
        storyboards = None
        if "实拍" in questionnaire.shooting_capability or "专业" in questionnaire.shooting_capability:
            storyboards = [
                "开场3秒钩子镜头",
                "店主介绍镜头",
                "优势展示镜头",
                "客户互动镜头",
                "结尾号召镜头"
            ]
        
        return VideoScript(
            title=title,
            hook_3s=hook_3s,
            full_script=full_script,
            shooting_points=shooting_points,
            storyboards=storyboards
        )
    
    def generate_batch_scripts(self, questionnaire: Questionnaire, 
                              batch_size: int = 5) -> List[VideoScript]:
        """批量生成脚本"""
        scripts = []
        for i in range(1, batch_size + 1):
            script = self.generate_video_script(questionnaire, i)
            scripts.append(script)
        return scripts
    
    def rewrite_script(self, original_script: VideoScript,
                      direction: str) -> VideoScript:
        """文案工坊：一键改写，多个方向用 / 或 , 分隔"""
        new_script = copy.deepcopy(original_script)

        # 解析改写方向
        directions = [d.strip() for d in direction.replace("，", ",").replace("/", ",").split(",") if d.strip()]

        for d in directions:
            if "更短" in d:
                sentences = new_script.full_script.split('\n')
                if len(sentences) > 3:
                    new_script.full_script = '\n'.join(sentences[:3]) + "..."

            if "加反差" in d:
                contrast_phrase = "但是你知道吗？其实我们最开始..."
                new_script.full_script = new_script.full_script.replace(
                    "大家好，我是一名",
                    f"大家好，我是一名{contrast_phrase} "
                )

            if "强调下班场景" in d:
                new_script.full_script += "\n\n特别适合下班后放松时刻！"

        return new_script

# 测试用例
def main():
    """测试CreativeStarAgent"""
    import sys
    
    print("=== 创意星Agent测试 ===\n")
    
    # 创建测试问卷
    test_questionnaire = Questionnaire(
        industry=Industry.CATERING,
        advantages="食材新鲜，价格实惠",
        customer_group="周边上班族和居民",
        shooting_capability="手机拍摄，有一定剪辑基础",
        show_face=True,
        frequency="每周3-4次",
        goal="提升店铺知名度，增加客流量",
        positioning="社区良心餐馆"
    )
    
    # 创建Agent
    agent = CreativeStarAgent()
    
    # 测试1：生成账号资料建议
    print("1. 账号资料建议生成测试：")
    profile = agent.generate_profile_suggestion(test_questionnaire)
    print(f"   昵称: {profile.nickname}")
    print(f"   简介: {profile.bio}")
    print(f"   头像建议: {profile.avatar_suggestion}")
    print(f"   一句话定位: {profile.one_line_positioning}\n")
    
    # 测试2：生成单期脚本
    print("2. 单期视频脚本生成测试：")
    script = agent.generate_video_script(test_questionnaire, 1)
    print(f"   标题: {script.title}")
    print(f"   3秒钩子: {script.hook_3s}")
    print(f"   拍摄要点: {script.shooting_points}")
    if script.storyboards:
        print(f"   分镜: {script.storyboards}")
    print()
    
    # 测试3：批量生成脚本
    print("3. 批量脚本生成测试（3期）：")
    batch_scripts = agent.generate_batch_scripts(test_questionnaire, 3)
    print(f"   成功生成 {len(batch_scripts)} 期脚本")
    for i, s in enumerate(batch_scripts, 1):
        print(f"   第{i}期标题: {s.title}")
    print()
    
    # 测试4：文案改写
    print("4. 文案工坊改写测试：")
    original_script = batch_scripts[0]
    rewritten = agent.rewrite_script(original_script, "更短/加反差/强调下班场景")
    print(f"   原脚本长度: {len(original_script.full_script)} 字符")
    print(f"   改写后长度: {len(rewritten.full_script)} 字符")
    print(f"   改写后结尾: {rewritten.full_script[-20:] if len(rewritten.full_script) > 20 else rewritten.full_script}")
    print()
    
    # 测试5：不同行业测试
    print("5. 多行业钩子生成测试：")
    industries_to_test = [Industry.CLOTHING, Industry.USED_CAR, Industry.BNB]
    for industry in industries_to_test:
        test_questionnaire.industry = industry
        hook = agent.playbook.generate_hook(industry, "品质优良")
        print(f"   {industry.value}: {hook}")
    
    print("\n=== 测试完成 ===")

if __name__ == "__main__":
    main()
