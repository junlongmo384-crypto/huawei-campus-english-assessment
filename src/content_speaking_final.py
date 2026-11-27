# -*- coding: utf-8 -*-
"""口语最终稿：合并中等版 A/B 两部分，并把篇幅偏短的 6 篇补写到 185—200 词，
保证中等语速（约 110 词/分）也能讲到 1 分 45 秒以上，再补一句万能加长句即满 2 分钟。"""
from content_medium_a import MEDIUM_ANS as _A
from content_medium_b import MEDIUM_ANS_B as _B, EASY_KW, PHRASES, UPGRADE, STRETCH, MEDIUM_ANS_B

# 只对篇幅不足 175 词、或结构偏薄的 6 篇做扩写，其余沿用原稿
EXTENDED = {}

EXTENDED["B4"] = (
    "Today I want to talk about where to live. Would you choose a city with a long history, or a very "
    "modern city? For me, I choose the old city.\n"
    "First, history gives a city a face that you cannot build in ten years. Old streets, small temples and "
    "local food tell you who lived there before you. For example, I spent one summer in an old town. Every "
    "morning I walked past the same old gate to the market. After two weeks I felt that I belonged there. "
    "That feeling is very hard to find in a new city.\n"
    "Second, old cities are usually easy to walk in. The streets were made for people, so there are small "
    "shops, trees and places to sit. In a new city, most roads are made for cars, and you need a bus for "
    "every small thing.\n"
    "Of course, a modern city has good points too. Better jobs, faster trains, newer hospitals. I know "
    "that very well. And maybe when I am older, I will want the hospital more than the old gate.\n"
    "But for daily happiness right now, I choose the old city. Thank you for listening."
)

EXTENDED["B7"] = (
    "Today I want to talk about being a leader or a team member. Some people like to stay a member "
    "because it is calm. I choose to be a leader.\n"
    "First, responsibility makes you grow fast. When the result depends on you, you learn to plan, to ask "
    "for help, and to decide with very little information. For example, in my third year I led a team of "
    "five for a contest. The hard part was not the technology. The hard part was telling a friend that his "
    "part was not good enough. That one talk taught me a lot.\n"
    "Second, a leader can choose the direction, not only do the work. I could decide to spend two weeks on "
    "a simple working version instead of one month on a perfect plan. That choice saved our project.\n"
    "Also, when something goes wrong, a leader must stand in front of the team and say: this is my "
    "problem. That is not fun at all. But it changes you quickly.\n"
    "Of course, being a member has good points too: deep focus and much less stress.\n"
    "So I choose to be a leader, at least for a few years. Thank you for listening."
)

EXTENDED["B8"] = (
    "Today I want to talk about starting a new job. Do you want a clear training plan, or do you want to "
    "start working on day one? I want the plan first.\n"
    "First, a plan gives you a map before you touch anything. Without a map, you often fix today's problem "
    "and make a bigger one next month. For example, in my first internship I was asked to fix a bug on day "
    "two. I changed a file I did not understand, and that afternoon another feature broke. My mentor spent "
    "a whole day cleaning it up.\n"
    "Second, a plan comes with feedback from a person who has done it before. My mentor could correct my "
    "habits while they were still small. That is much easier than changing them after two years.\n"
    "Of course, learning by doing is faster, and it feels exciting. I understand why some people like it. "
    "Some of my friends learn best that way.\n"
    "But in the first month, I do not want to break things. So my answer is this: training plan first, and "
    "real work very soon after that. Thank you for listening."
)

EXTENDED["B9"] = (
    "Today I want to talk about free time. Do you stay inside, or do you go outside? I go outside.\n"
    "First, being outside helps my tired head. After a week of screens and meetings, my mind is tired in a "
    "special way. A long walk fixes it better than a sleep. For example, last autumn I studied until "
    "midnight every day for a whole month. The only thing that kept me calm was a forty-minute run by the "
    "river every evening. My sleep got better too, and I did not expect that.\n"
    "Second, outside there are small surprises that give me ideas. I have solved more than one problem "
    "while watching people at a crossing or in a bus queue. And when I walk with a friend, we talk in a "
    "way we never do in a chat.\n"
    "Of course, staying inside has good points too. Deep reading, real rest, and no rain or cold wind.\n"
    "So I choose to go outside whenever I can, even for twenty minutes. And I always feel better when I "
    "come back in. Thank you for listening."
)

EXTENDED["B10"] = (
    "Today I want to talk about pets. Some people like a home with no animals. I like to have a pet.\n"
    "First, a pet is always there. After a hard day, a dog that is happy to see you changes your mood in "
    "one second. No message can do that. For example, my family got a cat when I was in high school. In "
    "the months before the entrance exam, ten minutes with her was the only quiet part of my night.\n"
    "Second, a pet gives you a daily routine. Someone must feed it and walk it, even when you are tired. "
    "That makes you a more reliable person. Later, at work, people can feel this difference.\n"
    "Of course, a home without pets is much freer. You can travel next week, and you spend less money. I "
    "know that very well. My cousin travels four times a year, and she says a pet is impossible for her.\n"
    "So my answer is this. A pet, but only when my life is steady enough to take care of it. Thank you for "
    "listening."
)

EXTENDED["C8"] = (
    "Today I want to talk about a book that changed how I think about success: The Three-Body Problem.\n"
    "I read it in my last year of high school. At that time I believed success was personal. I thought the "
    "cleverest and hardest-working person always wins.\n"
    "The most impressive part was not the science. It was the people who made terrible choices for reasons "
    "that were almost reasonable. I remember one character who gave up everything in a way that looked "
    "like betrayal. Only later did I understand his thinking. And the idea that a whole civilisation can be "
    "limited by its own thinking stayed with me for weeks.\n"
    "At that moment I put the book down and sat in the dark for a while. I did not feel excited. I felt "
    "small, and that was a good thing.\n"
    "From this I learned that big achievements are not only about one hero. They are about how people are "
    "organised. And it taught me to be humble, because the universe is not built around my ideas. I have "
    "read it twice, and the second time was even better. Thank you for listening."
)

EXTENDED["B5"] = (
    "Today I want to talk about working in a team or working alone. Some people like to work alone "
    "because it is quiet. I choose a team.\n"
    "First, big problems today are too big for one person. A real product needs hardware, software, "
    "testing and design at the same time. No one person can do all of that. For example, in my graduation "
    "project I did the data part. The model only worked after a teammate who knew signal processing "
    "changed one small part. I could not have done that alone.\n"
    "Second, a team gives you feedback every day. When I show an idea to four people, I find out in five "
    "minutes which part is not clear. If I work alone, I may not find out for weeks.\n"
    "Also, when I am tired or stuck, someone in the team can take over for a day. That is a kind of safety "
    "net that you never have when you work alone.\n"
    "Of course, working alone has good points too. You can focus for a long time, and there is no meeting.\n"
    "So I choose a team, but I keep some quiet hours for my own work. Thank you for listening."
)

# ---------------- 合并成唯一数据源 ----------------
ANS = dict(_A)
ANS.update(_B)
ANS.update(EXTENDED)

SPEAKING_ORDER = list(_A.keys()) + ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10"]

if __name__ == "__main__":
    wc = [(k, len(v.split())) for k, v in ANS.items()]
    print("count:", len(ANS))
    print("words min/max/avg:", min(w for _, w in wc), max(w for _, w in wc),
          round(sum(w for _, w in wc) / len(wc)))
    print("under 175:", [(k, w) for k, w in wc if w < 175])
    print("est minutes at 110 wpm:", round(sum(w for _, w in wc) / len(wc) / 110, 2))
