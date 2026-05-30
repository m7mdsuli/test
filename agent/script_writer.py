from uuid import uuid4
from aixplain import Aixplain
from dotenv import set_key
import config

SHORT_DURATION = "60-90 ثانية"
LONG_DURATION = "8-12 دقيقة"


def _load_instructions() -> str:
    with open("prompts/script_writer.txt", "r", encoding="utf-8") as f:
        return f.read()


def _get_or_create_agent(aix: Aixplain):
    if config.SCRIPT_AGENT_ID:
        try:
            return aix.Agent.get(config.SCRIPT_AGENT_ID)
        except Exception:
            pass

    tools = []

    # Use the mohammadmhsuliman skill as a brand-voice tool if configured
    if config.MOHAMMADMHSULIMAN_SKILL_ID:
        try:
            brand_tool = aix.Tool.get(config.MOHAMMADMHSULIMAN_SKILL_ID)
            tools.append(brand_tool)
        except Exception:
            pass

    agent = aix.Agent(
        name=f"Arabic Script Writer {uuid4().hex[:8]}",
        description="Writes Arabic video scripts in Syrian dialect for social media",
        instructions=_load_instructions(),
        tools=tools,
    )
    agent.save()

    if config.ENV_FILE.exists():
        set_key(str(config.ENV_FILE), "SCRIPT_AGENT_ID", agent.id)

    return agent


def write_script(topic: str, script_type: str = "both", existing_topics: list = None) -> dict:
    """
    Returns {"short": "...", "long": "..."} with whichever types were requested.
    """
    aix = Aixplain(api_key=config.AIXPLAIN_API_KEY)
    agent = _get_or_create_agent(aix)

    already_covered = ""
    if existing_topics:
        already_covered = (
            f"\n⚠️ المواضيع التالية غُطّيت مسبقاً، لا تكررها أو تشابهها:\n"
            + "\n".join(f"- {t}" for t in existing_topics[-30:])  # last 30 only
            + "\n"
        )

    scripts = {}

    if script_type in ("short", "both"):
        result = agent.run(
            query=(
                f"اكتب سكريبت فيديو قصير ({SHORT_DURATION}) بالعامية الشامية عن الموضوع التالي:\n\n"
                f"{topic}\n"
                f"{already_covered}\n"
                "النوع: ريلز إنستغرام + يوتيوب شورتس\n"
                "اتبع هيكل السكريبت القصير بالكامل مع ثلاثة خيارات هوك."
            )
        )
        scripts["short"] = result.data.output

    if script_type in ("long", "both"):
        result = agent.run(
            query=(
                f"اكتب سكريبت فيديو طويل ({LONG_DURATION}) بالعامية الشامية عن الموضوع التالي:\n\n"
                f"{topic}\n"
                f"{already_covered}\n"
                "النوع: يوتيوب + لينكدإن\n"
                "اتبع هيكل السكريبت الطويل بالكامل مع أقسام واضحة وفكرة ثمبنيل."
            )
        )
        scripts["long"] = result.data.output

    return scripts


def extract_title(script_text: str) -> str:
    """Pull the title line from the script output (format: 'العنوان: ...')"""
    for line in script_text.splitlines():
        line = line.strip()
        if line.startswith("العنوان:"):
            return line.replace("العنوان:", "").strip()
    # Fallback: use first non-empty line, stripped of emoji/symbols
    for line in script_text.splitlines():
        cleaned = line.strip().lstrip("🎬📱🎥#*━ ").strip()
        if cleaned:
            return cleaned[:80]
    return "سكريبت جديد"
