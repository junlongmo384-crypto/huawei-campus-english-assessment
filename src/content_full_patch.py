# -*- coding: utf-8 -*-
"""为篇幅偏短的示例各补一段（插在让步段/感悟段之前），让每篇都到 175 词以上
补的内容是真实的第三个小论点或细节，不是凑字数的水句。
"""

EXTRA = {
    # ---- 原题库 ----
    10: "And home teaches something a school cannot: how to live with people you did not choose.",
    12: "And I still go back to that site about once a month, even when I do not need a map.",
    18: "And my parents still teach me now, at twenty-two. Last month my father taught me how to say no to "
        "a friend without hurting him.",
    19: "And with family I do not have to explain myself. That is not a small thing.",
    20: "I also think one class about this should be required at school. It is as useful as mathematics.",
    22: "And for me, English opened a door. Without it, I could not read the materials for my own subject.",
    24: "And I always tell my foreign friends: bring an empty bag, because you will want to carry a bowl "
        "home.",
    27: "And a film is not a lesson. If it teaches you something, it does it through a story, not a "
        "speech.",
    28: "And I think the people around you matter more than the salary after three or four years.",
    32: "And young people need time. If rent takes all their money, they cannot save and they cannot rest.",
    34: "And I would tell him one more thing: be kind to the quiet children in your class. You do not know "
        "what is happening at their home.",
    37: "And we should not be afraid to say that some progress can wait.",
    38: "And a good teacher can change a whole class, so the school matters too.",
    39: "And my hope is that in ten years this question will sound old.",
    40: "And parents should play with their children sometimes, not only say no.",
    42: "And school meals matter more than shop signs. A child eats five lunches a week at school.",
    46: "And I think small cities will surprise us. Some of them are already building good bus systems.",
    48: "And with friends the trip is decided by four people, so nobody carries the whole plan alone.",
    50: "And I think we should say this more often, because many young people blame themselves too much.",

    # ---- 提纲题 ----
    "Q1": "And a failure at twenty-five is a story. At forty it is a crisis.",
    "Q2": "And a new job is also a new teacher. Every company teaches you one thing you could not learn "
          "alone.",
    "Q3": "And there is one more small thing. A handwritten note is hard to ignore. An email is easy to "
          "forget.",
    "Q4": "And a student who understands money will also understand time. Both are limited.",
    "Q5": "And a good manager can turn competition into learning. That is the whole job.",
    "Q6": "And learning is also a way to meet people. A class, a club, a reading group.",
    "Q7": "And I think a company should test the person, not only read a paper. A short task says more than "
          "a degree.",
    "Q8": "And teachers need new rules, not old ones. If everyone uses AI, then the task itself should "
          "change.",
    "Q9": "And one person can be brilliant, but a team can be steady. Companies need steady most of the "
          "time.",
    "Q10": "And if students choose, they should also see the result. Show them what real jobs need before "
           "they choose.",
    "Q11": "And a job you love is not always an easy job. It is a job whose hard parts you do not mind.",
    "Q12": "And a paper book is also a rest for the eyes. After eight hours of screens, paper feels soft.",
    "Q13": "And roommates teach you how to talk about small problems before they turn into big ones.",
    "Q14": "And sometimes the best thing is to walk to the other desk. But that is not always possible.",
    "Q15": "And the city teaches you things the village cannot. It also takes things away from you.",
    "Q16": "And flexible hours are fairer to parents. A mother should not have to choose between work and a "
           "sick child.",
    "Q17": "And I try to praise my friends the same way. Not you are so smart, but you really worked on "
           "that.",
    "Q18": "And the night is quiet, which is nice. But quiet is not the same as awake.",
    "Q19": "And a strict boss also shows you what good work looks like. That is worth the hard first "
           "month.",
    "Q20": "And I try not to buy on the same day. If I still want it next week, I buy it.",
}


def apply_extra(ans, extra):
    """把补充段插在让步段（Of course / 当然）或感悟段（From this / 我学到了）之前"""
    ps = [p.strip() for p in ans.split("\n") if p.strip()]
    idx = None
    for i, p in enumerate(ps):
        if p.startswith("Of course") or p.startswith("From this"):
            idx = i
            break
    if idx is None:
        idx = max(1, len(ps) - 1)
    # 接在上一段末尾而不是另起一段：口语里更自然，段落数也保持不变
    ps[idx - 1] = ps[idx - 1].rstrip() + " " + extra.strip()
    return "\n".join(ps)

# 第二段补充：给仍不足 165 词的提纲题再补一句
EXTRA2 = {
    "Q4": "And it is cheap to teach. One teacher, one classroom, one hour a week.",
    "Q5": "So the rule is simple: compare the work, not the person.",
    "Q6": "And it keeps you interested in your own life. A person who stops learning slowly gets boring.",
    "Q7": "And honestly, a good interview with two small tasks tells you more than any paper.",
    "Q9": "And teamwork can be learned, while talent cannot. So it is also the fairer thing to teach.",
    "Q10": "And students also need someone to talk to. A short meeting with a teacher once a term is enough.",
    "Q12": "So I keep both. Paper at home, screen on the train.",
    "Q14": "And I try never to send bad news by message. That is a rule I keep.",
    "Q15": "And a big city is hard too. Rent, noise, long hours. I know that very well.",
    "Q16": "And the rule is simple: be online when the team is online, and finish your work.",
    "Q17": "So I try to praise my friends the same way, and I notice it changes how they work.",
    "Q18": "And a good night of sleep fixes more problems than one extra hour of work.",
    "Q19": "And I learn faster from someone who tells me the truth than from someone who never does.",
    "Q20": "And I keep a list, so I do not buy things I do not need.",
}
