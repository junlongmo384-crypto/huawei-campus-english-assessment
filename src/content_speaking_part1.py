# -*- coding: utf-8 -*-
"""口语扩写题库（上）：观点论述 A1—A10 + 二选一 B1—B5
每题配：中文思路、关键词、可直接背诵的 2 分钟范文（240—270 词 ≈ 130 词/分语速下的 2 分钟）
"""

PART1 = [
    # ---------------- 类型 A：观点论述 ----------------
    dict(id="A1", type="A",
         q="Should university students be required to live on campus?",
         qzh="大学生是否应该被要求住校？",
         outline="立场：大一必须住校，之后自愿。理由1：过渡期需要支持系统；理由2：宿舍是社交与团队协作的第一课堂。让步：高年级需要独立空间与实习便利。",
         kw=["transition", "support system", "peer learning", "independence"],
         ans="When it comes to living on campus, different people hold quite different opinions. Some people believe that students should be free to rent an apartment from the very first day, while others argue the opposite. As far as I'm concerned, I firmly believe that universities should require first-year students to live on campus, though this rule should not cover all four years.\n"
             "First and foremost, the first year is a transition period, and students need a support system nearby. What I mean is that most eighteen-year-olds have never managed their own meals, money or time before. Living in a dormitory means that when something goes wrong, a roommate or a resident adviser is only a door away. For example, in my own first semester, my roommate noticed I was skipping breakfast and simply started waking me up. From this example, we can clearly see that a dormitory is more than a place to sleep.\n"
             "In addition, living together is the first real lesson in teamwork. This is especially true when you share a small room with three people who all have different habits. To be more specific, you learn to negotiate, to compromise and to speak up without starting a fight, and these are exactly the skills a future engineer or manager needs.\n"
             "Admittedly, some people may argue that senior students need privacy and may have internships far from campus. It sounds reasonable at first. However, if we think about it more carefully, we will find that this problem can be easily solved by allowing them to apply to move out after their second year.\n"
             "So, all in all, taking all these factors into account, I firmly believe that living on campus should be a requirement at the beginning, not a rule for the whole four years. That's my opinion. Thank you very much for listening."),

    dict(id="A2", type="A",
         q="Do you agree that money is the best measure of success?",
         qzh="你同意“金钱是衡量成功的最好标准”吗？",
         outline="立场：不同意。理由1：成功是多维的（成长、影响、关系）；理由2：只看钱会扭曲选择（短视）。让步：钱是重要保障，但不是尺子。",
         kw=["multi-dimensional", "personal growth", "short-sighted", "security"],
         ans="When it comes to measuring success, different people hold quite different opinions. Some people believe that the size of your bank account says everything about how well you have done, while others argue the opposite. As far as I'm concerned, I firmly believe that money is an important part of success but never the best measure of it.\n"
             "First and foremost, success is multi-dimensional. What I mean is that a person can grow enormously in a job that pays modestly, and that growth may later be worth far more than the salary. For example, a young engineer who spends two years on a difficult project may earn less than a classmate who sells insurance, but the skills and confidence she gains will stay with her for decades. From this example, we can clearly see that money captures only one small part of what we achieve.\n"
             "In addition, using money as the main yardstick makes people short-sighted. This is especially true when someone is choosing between a quick, well-paid job and a slower path with real learning. To be more specific, if we only ask how much a job pays, we will quietly give up the things that actually make a career meaningful, such as meaningful work, good colleagues and a sense of contribution.\n"
             "Admittedly, some people may argue that without money you cannot support a family or take care of your parents. It sounds reasonable at first. However, if we think about it more carefully, we will find that money is a floor we all need, not a ceiling that defines us.\n"
             "So, all in all, taking all these factors into account, I firmly believe that money should be a means, never the final measure, of success. That's my opinion. Thank you very much for listening."),

    dict(id="A3", type="A",
         q="Should companies allow employees to work from home permanently?",
         qzh="公司是否应该允许员工永久远程办公？",
         outline="立场：混合办公，不赞成永久全远程。理由1：远程提升效率与生活平衡；理由2：创新与新人培养依赖面对面。让步：远程对某些岗位可行。",
         kw=["flexibility", "focus time", "spontaneous collaboration", "onboarding"],
         ans="When it comes to working from home, different people hold quite different opinions. Some people believe that offices belong to the past and everyone should work remotely forever, while others argue the opposite. As far as I'm concerned, I firmly believe that companies should adopt a hybrid model rather than a permanently remote one.\n"
             "First and foremost, remote work offers real benefits that no company should give up. What I mean is that it removes commuting time and gives people long, uninterrupted focus hours. For example, during my internship, the two days I worked from home each week were the only days I could finish a full design document without being pulled into meetings. From this example, we can clearly see that flexibility is not a luxury but a productivity tool.\n"
             "In addition, however, we must admit that innovation and training depend on being in the same room. This is especially true for new employees, who learn most of what they know by overhearing, asking small questions and copying the habits of experienced colleagues. To be more specific, a new hire who has never sat next to a mentor for a month will take far longer to understand how the team really works.\n"
             "Admittedly, some people may argue that some roles, such as writing code or handling customer tickets, need no office at all. It sounds reasonable at first. However, if we think about it more carefully, we will find that these roles still need occasional face-to-face time to stay connected to the team.\n"
             "So, all in all, taking all these factors into account, I firmly believe that two or three office days a week is the model that keeps both efficiency and culture alive. That's my opinion. Thank you very much for listening."),

    dict(id="A4", type="A",
         q="Is social media making young people worse at face-to-face communication?",
         qzh="社交媒体是否让年轻人面对面的沟通能力变差？",
         outline="立场：部分同意——削弱了面对面，但也创造了新的表达方式。理由1：线上交流替代了练习机会；理由2：注意力被切碎，共情变弱。让步：不能全怪平台。",
         kw=["substitute", "practice", "attention span", "empathy", "tool not cause"],
         ans="When it comes to social media and communication, different people hold quite different opinions. Some people believe that young people today can no longer hold a real conversation, while others argue the opposite. As far as I'm concerned, I partly agree: I think social media has weakened face-to-face skills without destroying them completely.\n"
             "First and foremost, people become good at what they practise, and young people now practise texting far more than talking. What I mean is that a message can be edited, delayed or deleted, but a real conversation has to be handled in real time. For example, many of my classmates can write a long, warm message but freeze when they have to comfort a friend in person. From this example, we can clearly see that the medium shapes the skill.\n"
             "In addition, social media trains us to jump between short rewards, which harms the patience that deep conversation needs. This is especially true in a group of friends where everyone is half-listening and half-scrolling. To be more specific, when attention is divided like this, people stop noticing small signals such as a change in tone or a hesitation, and that is where empathy begins to fade.\n"
             "Admittedly, some people may argue that we should not blame the platform for how we use it. It sounds reasonable at first. However, if we think about it more carefully, we will find that the answer is not to quit but to set clear rules, such as phone-free meals and real meetings that matter.\n"
             "So, all in all, taking all these factors into account, I firmly believe that social media is a powerful tool, but a poor substitute for sitting down and talking. That's my opinion. Thank you very much for listening."),

    dict(id="A5", type="A",
         q="Are exams the fairest way to evaluate students?",
         qzh="考试是评价学生最公平的方式吗？",
         outline="立场：考试是目前最公平、但远不完美的工具。理由1：统一标准减少主观偏见；理由2：考试只测一部分能力。让步：可加过程性评价。",
         kw=["objective standard", "bias", "one dimension", "pressure", "add project assessment"],
         ans="When it comes to evaluating students, different people hold quite different opinions. Some people believe that exams are cold, narrow and unfair, while others argue the opposite. As far as I'm concerned, I firmly believe that exams are the fairest tool we have, even though they are far from perfect.\n"
             "First and foremost, an exam gives every student exactly the same questions and the same time, which limits bias. What I mean is that a teacher's impression of a student can be influenced by many small, unfair things, but a sealed paper cannot see who you are. For example, two students from very different families can sit the same test and be judged only by their answers. From this example, we can clearly see that fairness is exactly what standardisation buys us.\n"
             "In addition, however, we must be honest that an exam measures only one dimension of a person. This is especially true for teamwork, creativity and the ability to keep going when a project fails. To be more specific, a student who organises a volunteer programme for two years may score lower than a classmate who simply memorises well, and that is a real weakness of the system.\n"
             "Admittedly, some people may argue that we should simply replace exams with projects and continuous assessment. It sounds reasonable at first. However, if we think about it more carefully, we will find that this problem can be easily solved by combining the two: exams for a common standard, projects for the rest.\n"
             "So, all in all, taking all these factors into account, I firmly believe that exams are the fairest starting point, not the final word, on a student's ability. That's my opinion. Thank you very much for listening."),

    dict(id="A6", type="A",
         q="Should we spend money exploring space when there are serious problems on Earth?",
         qzh="地球上有严重问题时，我们是否还应该花钱探索太空？",
         outline="立场：应该，但比例要合理。理由1：太空投入带来真实技术回报（材料、通信、气象）；理由2：探索塑造长期视角。让步：不能拿民生预算做牺牲。",
         kw=["spinoff technology", "weather satellites", "long-term thinking", "budget priority"],
         ans="When it comes to space exploration, different people hold quite different opinions. Some people believe that every yuan spent on rockets should be spent on hospitals, while others argue the opposite. As far as I'm concerned, I firmly believe that space exploration is worth the money, as long as its share of the budget stays reasonable.\n"
             "First and foremost, money spent on space returns to Earth in the form of everyday technology. What I mean is that the research needed to survive in space pushes materials, sensors and communication to their limits. For example, the weather satellites that warn us about a typhoon three days in advance, and the lightweight materials in a modern car, both grew out of space programmes. From this example, we can clearly see that this is not money thrown into the sky; it is an investment that comes back.\n"
             "In addition, exploration gives a society a long-term horizon. This is especially true for young people choosing what to study. To be more specific, when a country announces that it will land on the moon or build a new telescope, thousands of students decide to study physics, engineering and mathematics because they can see a future in it.\n"
             "Admittedly, some people may argue that no rocket should be funded while some children still lack clean water. It sounds reasonable at first. However, if we think about it more carefully, we will find that this problem can be easily solved by setting a clear budget priority rather than by cancelling exploration altogether.\n"
             "So, all in all, taking all these factors into account, I firmly believe that we can afford both, and that giving up the sky would make us poorer in the long run. That's my opinion. Thank you very much for listening."),

    dict(id="A7", type="A",
         q="Is it necessary for young people to learn a second foreign language?",
         qzh="年轻人是否有必要学习第二外语？",
         outline="立场：不是人人必需，但对有国际业务意向的人价值极高。理由1：语言重塑思维方式；理由2：职业差异化优势。让步：AI 翻译正在进步。",
         kw=["cognitive flexibility", "cultural empathy", "differentiation", "AI translation limits"],
         ans="When it comes to learning a second foreign language, different people hold quite different opinions. Some people believe that translation apps have made it unnecessary, while others argue the opposite. As far as I'm concerned, I firmly believe that a second foreign language is not a must for everyone, but for anyone who wants to work across borders it is a serious advantage.\n"
             "First and foremost, learning another language changes how you think, not just what you can say. What I mean is that every language cuts the world in a slightly different way, and noticing that difference makes you more flexible in your own reasoning. For example, when I studied Japanese, I had to learn to change my sentence according to who I was speaking to, and that made me far more careful about tone in Chinese and English too. From this example, we can clearly see that the benefit goes beyond vocabulary.\n"
             "In addition, in a job market full of similar CVs, a second language is a clear point of difference. This is especially true for students who want to join a company with overseas business. To be more specific, if you can hold a fifteen-minute meeting in Spanish or French without an interpreter, you become the person the team sends abroad.\n"
             "Admittedly, some people may argue that AI translation is improving every year. It sounds reasonable at first. However, if we think about it more carefully, we will find that machines still struggle with jokes, politeness and trust, which is exactly where relationships are built.\n"
             "So, all in all, taking all these factors into account, I firmly believe that a second foreign language is an investment, not a requirement. That's my opinion. Thank you very much for listening."),

    dict(id="A8", type="A",
         q="Do you agree that failure teaches more than success?",
         qzh="你同意“失败比成功教给我们的更多”吗？",
         outline="立场：同意，但有条件——必须复盘。理由1：失败暴露真实边界；理由2：成功容易归因错误。让步：一味失败也会摧毁信心。",
         kw=["feedback", "root cause", "survivorship", "confidence", "review"],
         ans="When it comes to learning from experience, different people hold quite different opinions. Some people believe that a smooth success is the best teacher, while others argue the opposite. As far as I'm concerned, I firmly believe that failure usually teaches more, provided that we actually stop and analyse it.\n"
             "First and foremost, failure gives precise information about where your limit is. What I mean is that a success tells you that something worked, but not always why, so it is easy to repeat the success by accident and impossible to repeat it on purpose. For example, when my team lost a competition in my second year, we spent a whole week finding out that our presentation failed because we had answered a question nobody had asked. From this example, we can clearly see that the failure pointed straight at the root cause, which success would have hidden.\n"
             "In addition, success often leads to the wrong conclusion. This is especially true when a project goes well because of luck, good timing or a generous client. To be more specific, a team that wins once may decide that its method is perfect, and then refuse to change anything until the market moves.\n"
             "Admittedly, some people may argue that a person who fails again and again may simply lose confidence. It sounds reasonable at first. However, if we think about it more carefully, we will find that this problem can be easily solved by reviewing each failure quickly and celebrating the lesson, not the outcome.\n"
             "So, all in all, taking all these factors into account, I firmly believe that failure is the better teacher, as long as we are willing to be its student. That's my opinion. Thank you very much for listening."),

    dict(id="A9", type="A",
         q="Should cities limit the number of private cars to reduce pollution?",
         qzh="城市是否应该限制私家车数量以减少污染？",
         outline="立场：应该限制，但要配套公交与替代方案。理由1：拥堵与污染的外部成本；理由2：限车能倒逼公共交通升级。让步：不能一刀切影响生计。",
         kw=["external cost", "congestion", "public transport", "license plate lottery", "fairness"],
         ans="When it comes to private cars in cities, different people hold quite different opinions. Some people believe that owning a car is a basic freedom, while others argue that cities must put a limit on them. As far as I'm concerned, I firmly believe that limits are necessary, but only when they come together with a good public transport system.\n"
             "First and foremost, a private car creates costs that the driver does not pay. What I mean is that every extra car on the road slows everyone else down and adds pollution that the whole neighbourhood breathes. For example, in my city, the ten kilometres to the airport take twenty minutes at six in the morning and seventy minutes at eight, and the difference is almost entirely caused by cars. From this example, we can clearly see that a limit is simply a way of making people pay for what they use.\n"
             "In addition, a limit forces the city to improve its alternatives. This is especially true where the subway is crowded and the bus is slow. To be more specific, once the number of cars is capped, the government has both the money and the pressure to run more trains and more reliable buses, which benefits everyone, including drivers.\n"
             "Admittedly, some people may argue that a strict limit could hurt people who need a car to earn a living. It sounds reasonable at first. However, if we think about it more carefully, we will find that this problem can be easily solved by exempting delivery vehicles and offering cheap park-and-ride options.\n"
             "So, all in all, taking all these factors into account, I firmly believe that limitation plus investment is the only workable combination. That's my opinion. Thank you very much for listening."),

    dict(id="A10", type="A",
         q="Is it a good idea for students to take a gap year before university?",
         qzh="学生在大学前休学一年（gap year）是好主意吗？",
         outline="立场：支持，但要有计划。理由1：清楚自己为什么学；理由2：真实社会经验提升成熟度。让步：无计划的空档年容易变成浪费。",
         kw=["direction", "burnout", "real-world exposure", "momentum", "plan"],
         ans="When it comes to taking a gap year, different people hold quite different opinions. Some people believe that a year away from study will only make students lazy, while others argue the opposite. As far as I'm concerned, I firmly believe that a well-planned gap year is one of the best investments a young person can make.\n"
             "First and foremost, a gap year helps students understand why they are studying. What I mean is that many eighteen-year-olds choose a major simply because it sounded impressive or because their parents suggested it, and then spend four years half-hearted. For example, a friend of mine spent a year working in a hospital before applying for medical school, and she came back knowing exactly what she wanted. From this example, we can clearly see that one year of clarity can save four years of drifting.\n"
             "In addition, a gap year gives real-world exposure that no classroom can provide. This is especially true when the year includes work, travel or volunteering. To be more specific, a student who has handled a difficult customer or organised an event for two hundred people arrives at university with a kind of confidence that cannot be taught.\n"
             "Admittedly, some people may argue that a year without a plan easily becomes a year of sleeping late and playing games. It sounds reasonable at first. However, if we think about it more carefully, we will find that this problem can be easily solved by requiring students to write a simple plan and a short report at the end.\n"
             "So, all in all, taking all these factors into account, I firmly believe that a gap year is a powerful tool, as long as it is used on purpose. That's my opinion. Thank you very much for listening."),

    # ---------------- 类型 B：二选一 ----------------
    dict(id="B1", type="B",
         q="Would you rather work for a company that pays well but is stressful, or one that pays less but offers a good work-life balance?",
         qzh="你更愿意去薪水高但压力大的公司，还是薪水低但工作生活平衡的公司？",
         outline="选后者（或明确选一个即可）。理由1：长期产出依赖持续状态；理由2：有余力才能成长与陪伴家人。让步：年轻时可以接受短期高压。",
         kw=["sustainable pace", "burnout", "room to grow", "short-term trade-off"],
         ans="When choosing between a high-paying but stressful job and a lower-paying job with a good work-life balance, different people may have different preferences. Some people prefer the high salary because of the security and the fast career start it offers. However, if I have to make a choice, I would definitely prefer the job with a better balance. There are two main reasons for my choice.\n"
             "First of all, a balanced job offers a sustainable pace, which means I can keep producing good work for many years instead of burning out in two. Take myself as an example. During my senior year I worked on a competition project for three months with almost no rest, and by the last month I was making silly mistakes that I would never have made in a normal week. This experience made me realise how important a sustainable rhythm really is.\n"
             "Second, compared with a high-stress job, a balanced job allows me to keep learning and to stay close to the people I care about. For instance, I could study a new skill in the evening or simply have dinner with my parents. In the long run, I believe this will make a big difference to my career and my life.\n"
             "Of course, I have to admit that a high salary also has its own advantages, such as faster financial independence and better opportunities later. But for someone like me who values long-term growth over a short rush, the balanced option is clearly a better fit for my needs. Of course, if I were twenty-two and had nothing to lose, I might take the harder job for one or two years on purpose.\n"
             "Therefore, after weighing the two choices carefully, my answer is definitely the job with a good work-life balance. That's all. Thank you."),

    dict(id="B2", type="B",
         q="When facing a difficult decision, do you prefer to make it alone or ask others for advice?",
         qzh="面对艰难决定时，你更喜欢自己决定还是征求别人意见？",
         outline="选先问再自己定。理由1：别人能补你看不到的信息；理由2：最终责任必须自己承担。让步：问太多会失去判断。",
         kw=["blind spots", "ownership", "too many opinions", "decide at the end"],
         ans="When choosing between making a difficult decision alone and asking others for advice, different people may have different preferences. Some people prefer to decide completely by themselves because it is faster and keeps everything private. However, if I have to make a choice, I would definitely prefer to gather advice first and then decide on my own. There are two main reasons for my choice.\n"
             "First of all, other people can see the parts of a situation that I cannot see myself. What I mean is that every person has blind spots, and a friend who has already faced a similar problem can save me months of guessing. Take myself as an example. When I was choosing between two internship offers last year, I had almost decided on the larger company, but my professor pointed out that the smaller team would let me touch the whole product instead of one module. I changed my mind, and it turned out to be the right call. This experience made me realise how valuable a second pair of eyes really is.\n"
             "Second, compared with deciding in complete isolation, asking for advice also forces me to explain my reasoning out loud, and I often discover what I really want while I am talking. For instance, I have more than once started asking a friend and ended up answering my own question. In the long run, I believe this habit will make my decisions both faster and more careful.\n"
             "Of course, I have to admit that deciding alone also has its own advantages, such as speed and full ownership. But for someone like me who would rather be slow and right than fast and sorry, asking around is clearly a better fit for my needs.\n"
             "Therefore, after weighing the two choices carefully, my answer is definitely to collect advice and then make the call myself. That's all. Thank you."),

    dict(id="B3", type="B",
         q="Do you prefer to learn new skills from books and videos, or from hands-on practice?",
         qzh="你更喜欢通过书本和视频学习新技能，还是通过动手实践？",
         outline="选动手为主、资料为辅。理由1：动手暴露真实问题；理由2：肌肉记忆与调试能力只能练出来。让步：基础理论先看资料更省时间。",
         kw=["theory gap", "debugging", "muscle memory", "tutorial hell"],
         ans="When choosing between learning from books and videos and learning by doing, different people may have different preferences. Some people prefer to watch a complete course first because it feels safe and structured. However, if I have to make a choice, I would definitely prefer hands-on practice, using books only as a reference. There are two main reasons for my choice.\n"
             "First of all, real practice exposes the problems that a tutorial quietly hides. What I mean is that a video always shows a clean, successful path, while your own attempt runs into errors the teacher never mentions. Take myself as an example. I once watched six hours of videos about building a small website and felt confident, but when I actually tried, my page stayed blank for two days because of one missing file. This experience made me realise how much faster I learn from my own mistakes.\n"
             "Second, compared with reading, doing builds the kind of memory you cannot get any other way. For instance, after I had rebuilt that website three times, I stopped needing to look things up at all. In the long run, I believe this is what separates people who understand a skill from people who can only talk about it.\n"
             "Of course, I have to admit that books and videos also have their own advantages, such as a clear structure and saving you from obvious dead ends. But for someone like me who learns best by getting my hands dirty, practice is clearly a better fit for my needs.\n"
             "Therefore, after weighing the two choices carefully, my answer is definitely practice first, and the book when I get stuck. That's all. Thank you."),

    dict(id="B4", type="B",
         q="Would you rather live in a city with a rich history or a city that is highly modern?",
         qzh="你更愿意住在历史底蕴深厚的城市，还是高度现代化的城市？",
         outline="选有历史的城市（可反向，但立场要稳）。理由1：历史给城市性格与归属感；理由2：老街区的慢节奏更宜居。让步：现代化城市机会更多。",
         kw=["character", "belonging", "walkable", "opportunity", "trade-off"],
         ans="When choosing between a city with a rich history and a highly modern city, different people may have different preferences. Some people prefer the modern city because of its convenience, its jobs and its fast pace. However, if I have to make a choice, I would definitely prefer a city with a rich history. There are two main reasons for my choice.\n"
             "First of all, history gives a city a character that cannot be built in ten years. What I mean is that old streets, small temples and local food tell you who lived there before you and why the place looks the way it does. Take myself as an example. I spent one summer in a small historic town, and simply walking to the market every morning past the same old gate made me feel that I belonged there. This experience made me realise how important a sense of belonging really is.\n"
             "Second, compared with a brand-new city, an old city tends to be walkable and human in scale. For instance, the streets were designed for people on foot, so there are small shops, trees and places to sit, rather than six lanes of traffic. In the long run, I believe this will make a big difference to my daily happiness.\n"
             "Of course, I have to admit that a modern city also has its own advantages, such as better jobs, faster trains and newer hospitals. But for someone like me who values atmosphere and a slower rhythm, a historic city is clearly a better fit for my needs.\n"
             "Therefore, after weighing the two choices carefully, my answer is definitely the city with a rich history. That's all. Thank you."),

    dict(id="B5", type="B",
         q="Do you prefer to work in a team or to work independently?",
         qzh="你更喜欢团队协作还是独立工作？",
         outline="选团队（但要说明独立能力也在）。理由1：复杂问题超出个人边界；理由2：协作中成长最快。让步：独立工作专注度更高。",
         kw=["complementary skills", "feedback loop", "focus", "coordination cost"],
         ans="When choosing between working in a team and working independently, different people may have different preferences. Some people prefer to work alone because it is quiet, focused and free of meetings. However, if I have to make a choice, I would definitely prefer working in a team. There are two main reasons for my choice.\n"
             "First of all, real problems today are simply too large for one person. What I mean is that any serious product needs hardware, software, testing and design at the same time, and no single person can hold all of that. Take myself as an example. In my graduation project I handled the data analysis, but the model only worked after a teammate who knew signal processing rewrote one part of it. This experience made me realise how much complementary skills really matter.\n"
             "Second, compared with working alone, a team gives you a feedback loop that makes you improve much faster. For instance, when I present an idea to four people, I usually find out within five minutes which parts are unclear. In the long run, I believe this will make a big difference to how quickly I grow.\n"
             "Of course, I have to admit that working independently also has its own advantages, such as deep focus and no coordination cost. But for someone like me who learns fastest from other people, a team is clearly a better fit for my needs.\n"
             "Therefore, after weighing the two choices carefully, my answer is definitely working in a team, while keeping enough quiet hours to do my own part well. That's all. Thank you."),
]
