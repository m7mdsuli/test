<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/aixplain-logo-light.png">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/aixplain-logo-dark.png">
    <img src="docs/assets/aixplain-logo-dark.png" alt="aiXplain" width="520">
  </picture>
</p>

<h1 align="center">حزمة تطوير برمجيات aiXplain</h1>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-2ea44f?style=flat-square" alt="الرخصة"></a>
  <a href="https://studio.aixplain.com/browse"><img src="https://img.shields.io/badge/Marketplace-900%2B%20models%20%26%20tools-0b74de?style=flat-square" alt="حجم السوق"></a>
  <a href="https://console.aixplain.com/settings/keys"><img src="https://img.shields.io/badge/%F0%9F%94%91%20PAYG%20API%20key-Console-0b74de?style=flat-square" alt="مفتاح API"></a>
  <a href="https://discord.gg/aixplain"><img src="https://img.shields.io/badge/Discord-Join-5865F2?style=flat-square&logo=discord&logoColor=white" alt="Discord"></a>
</p>

**ابنِ وانشر وأدِر وكلاء ذكاء اصطناعي مستقلين لعمليات أعمالك.**

توفر حزمة تطوير برمجيات aiXplain واجهات Python وREST APIs لوكلاء يخططون ويستخدمون الأدوات ويستدعون النماذج والبيانات وينفذون الشيفرة ويتكيفون في وقت التشغيل. كما تعمل بشكل أصيل مع وكلاء الترميز المتوافقين مع MCP وبيئات التطوير المتكاملة (IDEs).

> **كن منظمة تعتمد الوكلاء أساساً**
>
> مصممة لعمليات الأعمال: مستقلة، محكومة، متوافقة مع MCP، ومبنية لإدارة السياق. مساعدك الذكي التفاعلي [على بُعد نقرة واحدة](https://auth.aixplain.com/).
>
> _نحن ندير أعمالنا بوكلاء aiXplain، ونستخدمهم عبر المنتج وتطوير الأعمال والتسويق._

## لماذا aiXplain

- **حلقة تشغيل مستقلة** — تخطيط واستدعاء أدوات ونماذج والتأمل والمتابعة دون مخططات تدفق ثابتة.
- **تنفيذ متعدد الوكلاء** — تفويض العمل إلى وكلاء فرعيين متخصصين في وقت التشغيل.
- **الحوكمة افتراضياً** — تطبيق سياسات وصول وقت التشغيل على كل تشغيل.
- **قابلية ملاحظة في الإنتاج** — فحص تتبعات مستوى الخطوات ومكالمات الأدوات والنتائج لتصحيح الأخطاء.
- **قابلية نقل النماذج والأدوات** — استبدال الموارد دون إعادة كتابة شيفرة الربط بالتطبيق.
- **وصول أصيل لـ MCP** — ربط عملاء MCP بـ[أكثر من 900 مورد مستضاف على aiXplain](#mcp-servers) بمفتاح API واحد.
- **نشر مرن** — تشغيل تعريف الوكيل نفسه بأسلوب serverless أو نشر خاص.

| | حزمة تطوير aiXplain | أطر عمل الوكلاء الأخرى |
|---|---|---|
| الحوكمة | تطبيق وصول وقت التشغيل والسياسات مدمج | عادةً شيفرة مخصصة أو ضمانات خارجية |
| النماذج والأدوات | أكثر من 900 نموذج وأداة بمفتاح API واحد | إعداد لكل مزود على حدة |
| النشر | سحابي (فوري) أو على الخوادم المحلية | عادةً وقت تشغيل وبنية تحتية مُجمَّعة ذاتياً |
| قابلية الملاحظة | تتبعات ولوحات معلومات مدمجة | تتفاوت بحسب الإطار |
| سير عمل وكيل الترميز | يعمل بشكل أصيل مع وكلاء الترميز المتوافقين مع MCP وبيئات التطوير | عادةً ليس هدفاً أساسياً لسير العمل |

## AgenticOS

AgenticOS هو منصة وقت التشغيل القابلة للنقل التي تقف خلف وكلاء aiXplain. يُنسّق AgentEngine التخطيط والتنفيذ والتفويض للوكلاء المستقلين. يربط AssetServing الوكلاء بالنماذج والأدوات والبيانات عبر طبقة وقت تشغيل محكومة. تلتقط قابلية الملاحظة التتبعات والمقاييس والمراقبة لكل تشغيل إنتاجي عبر النشر السحابي (الفوري) وعلى الخوادم المحلية.

<div align="center">
  <img src="docs/assets/aixplain-agentic-os-architecture.svg" alt="بنية aiXplain AgenticOS" title="aiXplain"/>
</div>

---

## سوق خوادم MCP

يعرض [سوق aiXplain](https://studio.aixplain.com/browse) الآن أيضاً خوادم MCP لأكثر من **900 نموذج وأداة**، مما يتيح للعملاء الخارجيين الوصول إلى **موارد الأدوات والتكاملات والنماذج** المختارة، مثل **Opus 4.6 وKimi وQwen وAirtable وSlack**، عبر **نقاط نهاية MCP المستضافة على aiXplain** بمفتاح API واحد 🔑.

اطلع على الدليل الكامل لإعداد MCP في [توثيقات خوادم MCP](https://docs.aixplain.com/api-reference/mcp-servers).

```json
{
  "ms1": {
    "url": "https://models-mcp.aixplain.com/mcp/<AIXPLAIN_ASSET_ID>",
    "headers": {
      "Authorization": "Bearer <AIXPLAIN_APIKEY>",
      "Accept": "application/json, text/event-stream"
    }
  }
}
```

---

## دليل البدء السريع

```bash
pip install aixplain
```

احصل على مفتاح API الخاص بك من [حساب aiXplain](https://console.aixplain.com/settings/keys).

<details open>
  <summary><strong>الإصدار v2 (الافتراضي)</strong></summary>

### أنشئ وكيلك الأول وشغّله (v2)

```python
from uuid import uuid4
from aixplain import Aixplain

aix = Aixplain(api_key="<AIXPLAIN_API_KEY>")

search_tool = aix.Tool.get("tavily/tavily-web-search/tavily")
search_tool.allowed_actions = ["search"]

agent = aix.Agent(
    name=f"Research agent {uuid4().hex[:8]}",
    description="Answers questions with concise web-grounded findings.",
    instructions="Use the search tool when needed and cite key findings.",
    tools=[search_tool],
)
agent.save()

result = agent.run(
    query="Who is the CEO of OpenAI? Answer in one sentence.",
)
print(result.data.output)
```

### ابنِ فريقاً من الوكلاء المتعددين (v2)

```python
from uuid import uuid4
from aixplain import Aixplain
from aixplain.v2 import EditorConfig, EvaluatorConfig, EvaluatorType, Inspector, InspectorAction, InspectorActionConfig, InspectorSeverity, InspectorTarget

aix = Aixplain(api_key="<AIXPLAIN_API_KEY>")
search_tool = aix.Tool.get("tavily/tavily-web-search/tavily")
search_tool.allowed_actions = ["search"]

def never_edit(text: str) -> bool:
    return False

def passthrough(text: str) -> str:
    return text

noop_inspector = Inspector(
    name=f"noop-output-inspector-{uuid4().hex[:8]}",
    severity=InspectorSeverity.LOW,
    targets=[InspectorTarget.OUTPUT],
    action=InspectorActionConfig(type=InspectorAction.EDIT),
    evaluator=EvaluatorConfig(
        type=EvaluatorType.FUNCTION,
        function=never_edit,
    ),
    editor=EditorConfig(
        type=EvaluatorType.FUNCTION,
        function=passthrough,
    ),
)

researcher = aix.Agent(
    name=f"Researcher {uuid4().hex[:8]}",
    instructions="Find and summarize reliable sources.",
    tools=[search_tool],
)

team_agent = aix.Agent(
    name=f"Research team {uuid4().hex[:8]}",
    instructions="Research the topic and return exactly 5 concise bullet points.",
    subagents=[researcher],
    inspectors=[noop_inspector],
)
team_agent.save(save_subcomponents=True)

response = team_agent.run(
    query="Compare OpenAI and Anthropic in exactly 5 concise bullet points.",
)
print(response.data.output)
```

<div align="center">
  <img src="docs/assets/aixplain-workflow-teamagent.png" alt="تدفق وقت تشغيل فريق وكلاء aiXplain" title="aiXplain"/>
</div>

ترتيب التنفيذ:

```text
Human prompt: "Compare OpenAI and Anthropic in exactly 5 concise bullet points."

Team agent
├── Planner: breaks the goal into research and synthesis steps
├── Orchestrator: routes work to the right subagent
├── Researcher subagent
│   └── Tavily search tool: finds and summarizes reliable sources
├── Inspector: checks the final output through a simple runtime policy
├── Orchestrator: decides whether another pass is needed
└── Responder: returns one final answer
```
</details>

<details>
  <summary><strong>الإصدار v1 (القديم)</strong></summary>

### أنشئ وكيلك الأول وشغّله (v1)

```python
from aixplain.factories import AgentFactory, ModelFactory

weather_tool = ModelFactory.get("66f83c216eb563266175e201")

agent = AgentFactory.create(
    name="Weather Agent",
    description="Answers weather queries.",
    instructions="Use the weather tool to answer user questions.",
    tools=[weather_tool],
)

result = agent.run("What is the weather in Liverpool, UK?")
print(result["data"]["output"])
```

لا يزال بإمكانك الوصول إلى التوثيقات القديمة على [docs.aixplain.com/1.0](https://docs.aixplain.com/1.0/).

</details>

---

## معالجة البيانات والنشر

تُطبّق aiXplain حوكمة وقت التشغيل وضوابط المؤسسات افتراضياً:

- **لا نُدرّب على بياناتك** — بياناتك لا تُستخدم لتدريب النماذج الأساسية.
- **لا يُحتفظ بالبيانات افتراضياً** — ذاكرة الوكيل اشتراكية (قصيرة وطويلة الأمد).
- **شهادة SOC 2 Type II** — وضعية أمنية واستيفاء معايير المؤسسات.
- **تطبيق سياسات وقت التشغيل** — يُحكم Inspector وBodyguard كل تنفيذ للوكيل.
- **خيارات النشر المحمول** — سحابي (فوري) أو على الخوادم المحلية (بما في ذلك VPC والأنظمة المعزولة عن الشبكة).
- **التشفير** — بروتوكول TLS 1.2+ أثناء النقل وتشفير التخزين في حالة السكون.

اطلع على المزيد في [أمان aiXplain](https://aixplain.com/security/) و[تسعير aiXplain](https://aixplain.com/pricing/).

---

## التسعير

ابدأ مجاناً، ثم توسّع وفق نموذج التسعير القائم على الاستخدام.

- **الدفع حسب الاستخدام** — رصيد مدفوع مسبقاً دون فواتير زيادة مفاجئة.
- **خطط الاشتراك** — خفض معدلات الاستهلاك الفعلي.
- **تسعير مخصص للمؤسسات** — متاح للاحتياجات المتقدمة من الحجم والنشر.

اطلع على المزيد في [تسعير aiXplain](https://aixplain.com/pricing/).

---

## المجتمع والدعم

- **التوثيقات:** [docs.aixplain.com](https://docs.aixplain.com)
- **أمثلة على الوكلاء:** [https://github.com/aixplain/cookbook](https://github.com/aixplain/cookbook)
- **تعلّم كيفية بناء الوكلاء:** [https://academy.aixplain.com/student-registration/](https://academy.aixplain.com/student-registration/)
- **انضم إلينا على Discord:** [discord.gg/aixplain](https://discord.gg/aixplain)
- **تواصل مع فريقنا:** [care@aixplain.com](mailto:care@aixplain.com)

---

## الرخصة

يخضع هذا المشروع لرخصة Apache 2.0. راجع ملف [`LICENSE`](LICENSE) للاطلاع على التفاصيل.
