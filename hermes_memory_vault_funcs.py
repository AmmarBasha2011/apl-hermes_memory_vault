"""مولّد تلقائياً — مكتبة hermes_memory_vault لـ APL.

مكتبة memory_vault للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية memory_vault، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HERMES_MEMORY_VAULT_FUNCS = {
    "ميموري_فاولت_كلي_مين_إعداد_جلب": "memory_vault.cli.main.config_get",
    "ميموري_فاولت_كلي_مين_إعداد_ضبط": "memory_vault.cli.main.config_set",
    "ميموري_فاولت_كلي_مين_إعداد_قائمة": "memory_vault.cli.main.config_list",
    "ميموري_فاولت_كلي_مين_بروس": "memory_vault.cli.main.browse",
    "ميموري_فاولت_كلي_مين_بروفيديرس": "memory_vault.cli.main.providers",
    "ميموري_فاولت_كلي_مين_بويلد_بروجيكت": "memory_vault.cli.main.build_project",
    "ميموري_فاولت_كلي_مين_بويلد_ديلي": "memory_vault.cli.main.build_daily",
    "ميموري_فاولت_كلي_مين_ديف": "memory_vault.cli.main.diff",
    "ميموري_فاولت_كلي_مين_ريندير": "memory_vault.cli.main.render",
    "ميموري_فاولت_كلي_مين_سيرتش": "memory_vault.cli.main.search",
    "ميموري_فاولت_كلي_مين_فهرس": "memory_vault.cli.main.index",
    "ميموري_فاولت_كلي_مين_فيرسيون_رد_نداء": "memory_vault.cli.main.version_callback",
    "ميموري_فاولت_كلي_مين_قائمة_باكس": "memory_vault.cli.main.list_packs",
    "ميموري_فاولت_كلي_مين_قائمة_سيسيونس": "memory_vault.cli.main.list_sessions",
    "ميموري_فاولت_كلي_مين_معلومات": "memory_vault.cli.main.info",
    "ميموري_فاولت_كلي_مين_مين": "memory_vault.cli.main.main",
    "ميموري_فاولت_كلي_مين_يكسبورت": "memory_vault.cli.main.export",
    "ميموري_فاولت_كلي_مين_يمبورت_باك": "memory_vault.cli.main.import_pack",
    "ميموري_فاولت_كور_إعداد_اقرأ_إعداد": "memory_vault.core.config.read_config",
    "ميموري_فاولت_كور_إعداد_اكتب_إعداد": "memory_vault.core.config.write_config",
    "ميموري_فاولت_كور_إعداد_جلب_إعداد_قيمة": "memory_vault.core.config.get_config_value",
    "ميموري_فاولت_كور_إعداد_جلب_لم_بروفيدير": "memory_vault.core.config.get_llm_provider",
    "ميموري_فاولت_كور_إعداد_ضبط_إعداد_قيمة": "memory_vault.core.config.set_config_value",
    "ميموري_فاولت_كور_باك_كونتيكست_باك": "memory_vault.core.pack.ContextPack",
    "ميموري_فاولت_كور_باك_كونتيكست_باك_اقرأ": "memory_vault.core.pack.ContextPack.read",
    "ميموري_فاولت_كور_باك_كونتيكست_باك_اكتب": "memory_vault.core.pack.ContextPack.write",
    "ميموري_فاولت_كور_باك_كونتيكست_باك_ريستور_إلى": "memory_vault.core.pack.ContextPack.restore_to",
    "ميموري_فاولت_كور_باك_كونتيكست_باك_سوماري": "memory_vault.core.pack.ContextPack.summary",
    "ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير": "memory_vault.core.builder.ContextBuilder",
    "ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_بويلد_بروجيكت_باك": "memory_vault.core.builder.ContextBuilder.build_project_pack",
    "ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_بويلد_ديلي_باك": "memory_vault.core.builder.ContextBuilder.build_daily_pack",
    "ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_بويلد_فروم_سيسيون": "memory_vault.core.builder.ContextBuilder.build_from_session",
    "ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_سيرتش_سيسيونس": "memory_vault.core.builder.ContextBuilder.search_sessions",
    "ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_قائمة_سيسيونس": "memory_vault.core.builder.ContextBuilder.list_sessions",
    "ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB": "memory_vault.core.builder.HermesSessionDB",
    "ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB_جلب_سيسيون": "memory_vault.core.builder.HermesSessionDB.get_session",
    "ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB_جلب_ميساجيس": "memory_vault.core.builder.HermesSessionDB.get_messages",
    "ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB_سيرتش_سيسيونس": "memory_vault.core.builder.HermesSessionDB.search_sessions",
    "ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB_قائمة_سيسيونس": "memory_vault.core.builder.HermesSessionDB.list_sessions",
    "ميموري_فاولت_كور_توي_باك_بروسير": "memory_vault.core.tui.PackBrowser",
    "ميموري_فاولت_كور_توي_باك_بروسير_اكتيون_ريفريش": "memory_vault.core.tui.PackBrowser.action_refresh",
    "ميموري_فاولت_كور_توي_باك_بروسير_اكتيون_يمبورت_باك": "memory_vault.core.tui.PackBrowser.action_import_pack",
    "ميموري_فاولت_كور_توي_باك_بروسير_حمّل_باكس": "memory_vault.core.tui.PackBrowser.load_packs",
    "ميموري_فاولت_كور_توي_باك_بروسير_عند_قائمة_عرض_هيغليغتيد": "memory_vault.core.tui.PackBrowser.on_list_view_highlighted",
    "ميموري_فاولت_كور_توي_باك_بروسير_عند_ماونت": "memory_vault.core.tui.PackBrowser.on_mount",
    "ميموري_فاولت_كور_توي_باك_بروسير_كومبوس": "memory_vault.core.tui.PackBrowser.compose",
    "ميموري_فاولت_كور_توي_باك_عنصر": "memory_vault.core.tui.PackItem",
    "ميموري_فاولت_كور_توي_بروس": "memory_vault.core.tui.browse",
    "ميموري_فاولت_كور_توي_بروفيدير_ستاتوس": "memory_vault.core.tui.ProviderStatus",
    "ميموري_فاولت_كور_توي_بروفيدير_ستاتوس_ريفريش_ستاتوس": "memory_vault.core.tui.ProviderStatus.refresh_status",
    "ميموري_فاولت_كور_توي_بروفيدير_ستاتوس_عند_ماونت": "memory_vault.core.tui.ProviderStatus.on_mount",
    "ميموري_فاولت_كور_توي_ديتيل_بانيل": "memory_vault.core.tui.DetailPanel",
    "ميموري_فاولت_كور_توي_ديتيل_بانيل_شو_باك": "memory_vault.core.tui.DetailPanel.show_pack",
    "ميموري_فاولت_كور_توي_ديتيل_بانيل_شو_سيسيون": "memory_vault.core.tui.DetailPanel.show_session",
    "ميموري_فاولت_كور_توي_ديتيل_بانيل_شو_ميساج": "memory_vault.core.tui.DetailPanel.show_message",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير": "memory_vault.core.tui.SessionBrowser",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير_اكتيون_ريفريش": "memory_vault.core.tui.SessionBrowser.action_refresh",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير_اكتيون_رينديكس": "memory_vault.core.tui.SessionBrowser.action_reindex",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير_اكتيون_يكسبورت": "memory_vault.core.tui.SessionBrowser.action_export",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير_حمّل_سيسيونس": "memory_vault.core.tui.SessionBrowser.load_sessions",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير_عند_قائمة_عرض_هيغليغتيد": "memory_vault.core.tui.SessionBrowser.on_list_view_highlighted",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير_عند_ماونت": "memory_vault.core.tui.SessionBrowser.on_mount",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير_عند_ينبوت_تشانجيد": "memory_vault.core.tui.SessionBrowser.on_input_changed",
    "ميموري_فاولت_كور_توي_سيسيون_بروسير_كومبوس": "memory_vault.core.tui.SessionBrowser.compose",
    "ميموري_فاولت_كور_توي_سيسيون_عنصر": "memory_vault.core.tui.SessionItem",
    "ميموري_فاولت_كور_توي_ميموري_فاولت_TUI": "memory_vault.core.tui.MemoryVaultTUI",
    "ميموري_فاولت_كور_توي_ميموري_فاولت_TUI_عند_ماونت": "memory_vault.core.tui.MemoryVaultTUI.on_mount",
    "ميموري_فاولت_كور_رينديرير_ريندير_ماركدون": "memory_vault.core.renderer.render_markdown",
    "ميموري_فاولت_كور_رينديرير_ريندير_هتمل": "memory_vault.core.renderer.render_html",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس": "memory_vault.core.session_index.SessionIndex",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_احذف": "memory_vault.core.session_index.SessionIndex.remove",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_امسح": "memory_vault.core.session_index.SessionIndex.clear",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_جلب": "memory_vault.core.session_index.SessionIndex.get",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_سوماري_إحصاءات": "memory_vault.core.session_index.SessionIndex.summary_stats",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_ضبط_موديل": "memory_vault.core.session_index.SessionIndex.set_model",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_ضبط_وركيرس": "memory_vault.core.session_index.SessionIndex.set_workers",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_عدد": "memory_vault.core.session_index.SessionIndex.count",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_فهرس_جديد": "memory_vault.core.session_index.SessionIndex.index_new",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_فهرس_سيسيون": "memory_vault.core.session_index.SessionIndex.index_session",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_فهرس_كل": "memory_vault.core.session_index.SessionIndex.index_all",
    "ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_قائمة_ينديكسيد": "memory_vault.core.session_index.SessionIndex.list_indexed",
    "ميموري_فاولت_كور_لم_LLM_بروفيدير": "memory_vault.core.llm.LLMProvider",
    "ميموري_فاولت_كور_لم_LLM_بروفيدير_افتراضي_موديل": "memory_vault.core.llm.LLMProvider.default_model",
    "ميموري_فاولت_كور_لم_LLM_بروفيدير_افيلابل": "memory_vault.core.llm.LLMProvider.available",
    "ميموري_فاولت_كور_لم_LLM_بروفيدير_تشات": "memory_vault.core.llm.LLMProvider.chat",
    "ميموري_فاولت_كور_لم_افتح_AI_كومباتيبل_بروفيدير": "memory_vault.core.llm.OpenAICompatibleProvider",
    "ميموري_فاولت_كور_لم_افتح_AI_كومباتيبل_بروفيدير_افتراضي_موديل": "memory_vault.core.llm.OpenAICompatibleProvider.default_model",
    "ميموري_فاولت_كور_لم_افتح_AI_كومباتيبل_بروفيدير_افيلابل": "memory_vault.core.llm.OpenAICompatibleProvider.available",
    "ميموري_فاولت_كور_لم_افتح_AI_كومباتيبل_بروفيدير_تشات": "memory_vault.core.llm.OpenAICompatibleProvider.chat",
    "ميموري_فاولت_كور_لم_انثروبيك_بروفيدير": "memory_vault.core.llm.AnthropicProvider",
    "ميموري_فاولت_كور_لم_انثروبيك_بروفيدير_افتراضي_موديل": "memory_vault.core.llm.AnthropicProvider.default_model",
    "ميموري_فاولت_كور_لم_انثروبيك_بروفيدير_افيلابل": "memory_vault.core.llm.AnthropicProvider.available",
    "ميموري_فاولت_كور_لم_انثروبيك_بروفيدير_تشات": "memory_vault.core.llm.AnthropicProvider.chat",
    "ميموري_فاولت_كور_لم_جلب_بروفيدير": "memory_vault.core.llm.get_provider",
    "ميموري_فاولت_كور_لم_ريجيستير_بروفيدير": "memory_vault.core.llm.register_provider",
    "ميموري_فاولت_كور_لم_قائمة_بروفيديرس": "memory_vault.core.llm.list_providers",
    "ميموري_فاولت_كور_لم_كلاودفلار_AI": "memory_vault.core.llm.CloudflareAI",
    "ميموري_فاولت_كور_لم_كلاودفلار_AI_افتراضي_موديل": "memory_vault.core.llm.CloudflareAI.default_model",
    "ميموري_فاولت_كور_لم_كلاودفلار_AI_افيلابل": "memory_vault.core.llm.CloudflareAI.available",
    "ميموري_فاولت_كور_لم_كلاودفلار_AI_تشات": "memory_vault.core.llm.CloudflareAI.chat",
    "ميموري_فاولت_كور_لم_وفيريد": "memory_vault.core.llm.override",
    "ميموري_فاولت_كور_مانيفيست_ارتيفاكت_فهرس": "memory_vault.core.manifest.ArtifactIndex",
    "ميموري_فاولت_كور_مانيفيست_تول_وساج": "memory_vault.core.manifest.ToolUsage",
    "ميموري_فاولت_كور_مانيفيست_مانيفيست": "memory_vault.core.manifest.Manifest",
    "ميموري_فاولت_كور_مانيفيست_مانيفيست_إلى_جسون": "memory_vault.core.manifest.Manifest.to_json",
    "ميموري_فاولت_كور_مانيفيست_مانيفيست_إلى_قاموس": "memory_vault.core.manifest.Manifest.to_dict",
    "ميموري_فاولت_كور_مانيفيست_مانيفيست_فاليدات": "memory_vault.core.manifest.Manifest.validate",
    "ميموري_فاولت_كور_مانيفيست_مانيفيست_فروم_جسون": "memory_vault.core.manifest.Manifest.from_json",
    "ميموري_فاولت_كور_مانيفيست_مانيفيست_فروم_قاموس": "memory_vault.core.manifest.Manifest.from_dict",
    "ميموري_فاولت_كور_مانيفيست_مانيفيست_هل_فاليد": "memory_vault.core.manifest.Manifest.is_valid",
    "ميموري_فاولت_كور_مانيفيست_ناراتيف_فهرس": "memory_vault.core.manifest.NarrativeIndex",
    "ميموري_فاولت_كور_ناراتور_سيسيون_ناراتور": "memory_vault.core.narrator.SessionNarrator",
    "ميموري_فاولت_كور_ناراتور_سيسيون_ناراتور_سوماريز": "memory_vault.core.narrator.SessionNarrator.summarize",
    "ميموري_فاولت_كور_ناراتور_ناراتيف_نتيجة": "memory_vault.core.narrator.NarrativeResult",
    "ميموري_فاولت_ويبهوك_سيرف": "memory_vault.webhook.serve",
    "ميموري_فاولت_ويبهوك_ويبهوك_هاندلير": "memory_vault.webhook.WebhookHandler",
    "ميموري_فاولت_ويبهوك_ويبهوك_هاندلير_دو_GET": "memory_vault.webhook.WebhookHandler.do_GET",
    "ميموري_فاولت_ويبهوك_ويبهوك_هاندلير_دو_POST": "memory_vault.webhook.WebhookHandler.do_POST",
    "ميموري_فاولت_ويبهوك_ويبهوك_هاندلير_سجل_ميساج": "memory_vault.webhook.WebhookHandler.log_message",
}

HERMES_MEMORY_VAULT_CONSTS = {
    "ميموري_فاولت_PACK_TYPE_كونتيكست": "memory_vault.PACK_TYPE_CONTEXT",
    "ميموري_فاولت_كلي_مين_هيرميس_ميموري_يكستينسيون": "memory_vault.cli.main.HERMES_MEMORY_EXTENSION",
    "ميموري_فاولت_كور_باك_هيرميس_ميموري_يكستينسيون": "memory_vault.core.pack.HERMES_MEMORY_EXTENSION",
    "ميموري_فاولت_كور_بويلدير_PACK_TYPE_DAILY": "memory_vault.core.builder.PACK_TYPE_DAILY",
    "ميموري_فاولت_كور_بويلدير_PACK_TYPE_بروجيكت": "memory_vault.core.builder.PACK_TYPE_PROJECT",
    "ميموري_فاولت_كور_توي_ميموري_فاولت_TUI_CSS": "memory_vault.core.tui.MemoryVaultTUI.CSS",
    "ميموري_فاولت_كور_توي_ميموري_فاولت_TUI_SUB_TITLE": "memory_vault.core.tui.MemoryVaultTUI.SUB_TITLE",
    "ميموري_فاولت_كور_توي_ميموري_فاولت_TUI_TITLE": "memory_vault.core.tui.MemoryVaultTUI.TITLE",
    "ميموري_فاولت_كور_توي_هيرميس_ميموري_يكستينسيون": "memory_vault.core.tui.HERMES_MEMORY_EXTENSION",
    "ميموري_فاولت_كور_سيسيون_فهرس_TITLE_برومبت": "memory_vault.core.session_index.TITLE_PROMPT",
    "ميموري_فاولت_كور_لم_DEEP_MODEL": "memory_vault.core.llm.DEEP_MODEL",
    "ميموري_فاولت_كور_لم_FAST_MODEL": "memory_vault.core.llm.FAST_MODEL",
    "ميموري_فاولت_كور_مانيفيست_PACK_TYPE_DAILY": "memory_vault.core.manifest.PACK_TYPE_DAILY",
    "ميموري_فاولت_كور_مانيفيست_PACK_TYPE_بروجيكت": "memory_vault.core.manifest.PACK_TYPE_PROJECT",
    "ميموري_فاولت_كور_مانيفيست_PACK_TYPE_كونتيكست": "memory_vault.core.manifest.PACK_TYPE_CONTEXT",
    "ميموري_فاولت_كور_مانيفيست_PACK_TYPE_ميموري": "memory_vault.core.manifest.PACK_TYPE_MEMORY",
    "ميموري_فاولت_كور_مانيفيست_كورينت_فورمات_فيرسيون": "memory_vault.core.manifest.CURRENT_FORMAT_VERSION",
    "ميموري_فاولت_كور_ناراتور_DEEP_MODEL": "memory_vault.core.narrator.DEEP_MODEL",
    "ميموري_فاولت_كور_ناراتور_FAST_MODEL": "memory_vault.core.narrator.FAST_MODEL",
    "ميموري_فاولت_كورينت_فورمات_فيرسيون": "memory_vault.CURRENT_FORMAT_VERSION",
}

IMPORT_MODULES = ['memory_vault', 'memory_vault.cli.main', 'memory_vault.core.builder', 'memory_vault.core.config', 'memory_vault.core.llm', 'memory_vault.core.manifest', 'memory_vault.core.narrator', 'memory_vault.core.pack', 'memory_vault.core.renderer', 'memory_vault.core.session_index', 'memory_vault.core.tui', 'memory_vault.webhook']
IMPORT_CHECK = r"(?<![\w.])(?:memory_vault)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HERMES_MEMORY_VAULT_HELP = [
    "# hermes_memory_vault - مكتبة memory_vault للغة APL",
]

_HERMES_MEMORY_VAULT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hermes_memory_vault_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HERMES_MEMORY_VAULT_CONSTS:
        return HERMES_MEMORY_VAULT_CONSTS[word]
    if word in HERMES_MEMORY_VAULT_FUNCS:
        return HERMES_MEMORY_VAULT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HERMES_MEMORY_VAULT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HERMES_MEMORY_VAULT_TOKEN.sub(_hermes_memory_vault_replace, text)
