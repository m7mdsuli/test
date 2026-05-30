from uuid import uuid4
from aixplain import Aixplain
from dotenv import set_key
import config


def _load_instructions() -> str:
    with open("prompts/news_researcher.txt", "r", encoding="utf-8") as f:
        return f.read()


def _get_or_create_agent(aix: Aixplain):
    if config.NEWS_AGENT_ID:
        try:
            return aix.Agent.get(config.NEWS_AGENT_ID)
        except Exception:
            pass

    search_tool = aix.Tool.get("tavily/tavily-web-search/tavily")
    search_tool.allowed_actions = ["search"]

    agent = aix.Agent(
        name=f"Arabic News Researcher {uuid4().hex[:8]}",
        description="Searches AI and tech news for Arabic content creators",
        instructions=_load_instructions(),
        tools=[search_tool],
    )
    agent.save()

    if config.ENV_FILE.exists():
        set_key(str(config.ENV_FILE), "NEWS_AGENT_ID", agent.id)

    return agent


def fetch_trending_topics() -> str:
    aix = Aixplain(api_key=config.AIXPLAIN_API_KEY)
    agent = _get_or_create_agent(aix)

    result = agent.run(
        query=(
            "ابحث الآن عن أحدث أخبار الذكاء الاصطناعي والتقنية من الأسبوع الماضي. "
            "أحتاج 3 أخبار AI عالمية، خبر عربي/سوري واحد، وترند تقني واحد. "
            "لكل موضوع: عنوان، وصف، ليش مهم للجمهور العربي، والزاوية المقترحة للمحتوى."
        )
    )

    return result.data.output
