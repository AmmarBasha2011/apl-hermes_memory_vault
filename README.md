# مكتبة hermes_memory_vault للغة APL

مكتبة memory_vault للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `memory_vault`.

## التثبيت

```
عمار مكتبة تحميل hermes_memory_vault
```

أو من داخل مشروعك:

```apl
استورد memory_vault
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `memory_vault`، فلازم تكون متسطبة:

```
pip install hermes-memory-vault
```

## الكلمات اللي بتضيفها

**139 عنصراً عربياً** (الدوال: 119، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميموري_فاولت_كلي_مين_إعداد_جلب` | `memory_vault.cli.main.config_get` | دالة |
| `ميموري_فاولت_كلي_مين_إعداد_ضبط` | `memory_vault.cli.main.config_set` | دالة |
| `ميموري_فاولت_كلي_مين_إعداد_قائمة` | `memory_vault.cli.main.config_list` | دالة |
| `ميموري_فاولت_كلي_مين_بروس` | `memory_vault.cli.main.browse` | دالة |
| `ميموري_فاولت_كلي_مين_بروفيديرس` | `memory_vault.cli.main.providers` | دالة |
| `ميموري_فاولت_كلي_مين_بويلد_بروجيكت` | `memory_vault.cli.main.build_project` | دالة |
| `ميموري_فاولت_كلي_مين_بويلد_ديلي` | `memory_vault.cli.main.build_daily` | دالة |
| `ميموري_فاولت_كلي_مين_ديف` | `memory_vault.cli.main.diff` | دالة |
| `ميموري_فاولت_كلي_مين_ريندير` | `memory_vault.cli.main.render` | دالة |
| `ميموري_فاولت_كلي_مين_سيرتش` | `memory_vault.cli.main.search` | دالة |
| `ميموري_فاولت_كلي_مين_فهرس` | `memory_vault.cli.main.index` | دالة |
| `ميموري_فاولت_كلي_مين_فيرسيون_رد_نداء` | `memory_vault.cli.main.version_callback` | دالة |
| `ميموري_فاولت_كلي_مين_قائمة_باكس` | `memory_vault.cli.main.list_packs` | دالة |
| `ميموري_فاولت_كلي_مين_قائمة_سيسيونس` | `memory_vault.cli.main.list_sessions` | دالة |
| `ميموري_فاولت_كلي_مين_معلومات` | `memory_vault.cli.main.info` | دالة |
| `ميموري_فاولت_كلي_مين_مين` | `memory_vault.cli.main.main` | دالة |
| `ميموري_فاولت_كلي_مين_يكسبورت` | `memory_vault.cli.main.export` | دالة |
| `ميموري_فاولت_كلي_مين_يمبورت_باك` | `memory_vault.cli.main.import_pack` | دالة |
| `ميموري_فاولت_كور_إعداد_اقرأ_إعداد` | `memory_vault.core.config.read_config` | دالة |
| `ميموري_فاولت_كور_إعداد_اكتب_إعداد` | `memory_vault.core.config.write_config` | دالة |
| `ميموري_فاولت_كور_إعداد_جلب_إعداد_قيمة` | `memory_vault.core.config.get_config_value` | دالة |
| `ميموري_فاولت_كور_إعداد_جلب_لم_بروفيدير` | `memory_vault.core.config.get_llm_provider` | دالة |
| `ميموري_فاولت_كور_إعداد_ضبط_إعداد_قيمة` | `memory_vault.core.config.set_config_value` | دالة |
| `ميموري_فاولت_كور_باك_كونتيكست_باك` | `memory_vault.core.pack.ContextPack` | دالة |
| `ميموري_فاولت_كور_باك_كونتيكست_باك_اقرأ` | `memory_vault.core.pack.ContextPack.read` | دالة |
| `ميموري_فاولت_كور_باك_كونتيكست_باك_اكتب` | `memory_vault.core.pack.ContextPack.write` | دالة |
| `ميموري_فاولت_كور_باك_كونتيكست_باك_ريستور_إلى` | `memory_vault.core.pack.ContextPack.restore_to` | دالة |
| `ميموري_فاولت_كور_باك_كونتيكست_باك_سوماري` | `memory_vault.core.pack.ContextPack.summary` | دالة |
| `ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير` | `memory_vault.core.builder.ContextBuilder` | دالة |
| `ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_بويلد_بروجيكت_باك` | `memory_vault.core.builder.ContextBuilder.build_project_pack` | دالة |
| `ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_بويلد_ديلي_باك` | `memory_vault.core.builder.ContextBuilder.build_daily_pack` | دالة |
| `ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_بويلد_فروم_سيسيون` | `memory_vault.core.builder.ContextBuilder.build_from_session` | دالة |
| `ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_سيرتش_سيسيونس` | `memory_vault.core.builder.ContextBuilder.search_sessions` | دالة |
| `ميموري_فاولت_كور_بويلدير_كونتيكست_بويلدير_قائمة_سيسيونس` | `memory_vault.core.builder.ContextBuilder.list_sessions` | دالة |
| `ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB` | `memory_vault.core.builder.HermesSessionDB` | دالة |
| `ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB_جلب_سيسيون` | `memory_vault.core.builder.HermesSessionDB.get_session` | دالة |
| `ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB_جلب_ميساجيس` | `memory_vault.core.builder.HermesSessionDB.get_messages` | دالة |
| `ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB_سيرتش_سيسيونس` | `memory_vault.core.builder.HermesSessionDB.search_sessions` | دالة |
| `ميموري_فاولت_كور_بويلدير_هيرميس_سيسيون_DB_قائمة_سيسيونس` | `memory_vault.core.builder.HermesSessionDB.list_sessions` | دالة |
| `ميموري_فاولت_كور_توي_باك_بروسير` | `memory_vault.core.tui.PackBrowser` | دالة |
| `ميموري_فاولت_كور_توي_باك_بروسير_اكتيون_ريفريش` | `memory_vault.core.tui.PackBrowser.action_refresh` | دالة |
| `ميموري_فاولت_كور_توي_باك_بروسير_اكتيون_يمبورت_باك` | `memory_vault.core.tui.PackBrowser.action_import_pack` | دالة |
| `ميموري_فاولت_كور_توي_باك_بروسير_حمّل_باكس` | `memory_vault.core.tui.PackBrowser.load_packs` | دالة |
| `ميموري_فاولت_كور_توي_باك_بروسير_عند_قائمة_عرض_هيغليغتيد` | `memory_vault.core.tui.PackBrowser.on_list_view_highlighted` | دالة |
| `ميموري_فاولت_كور_توي_باك_بروسير_عند_ماونت` | `memory_vault.core.tui.PackBrowser.on_mount` | دالة |
| `ميموري_فاولت_كور_توي_باك_بروسير_كومبوس` | `memory_vault.core.tui.PackBrowser.compose` | دالة |
| `ميموري_فاولت_كور_توي_باك_عنصر` | `memory_vault.core.tui.PackItem` | دالة |
| `ميموري_فاولت_كور_توي_بروس` | `memory_vault.core.tui.browse` | دالة |
| `ميموري_فاولت_كور_توي_بروفيدير_ستاتوس` | `memory_vault.core.tui.ProviderStatus` | دالة |
| `ميموري_فاولت_كور_توي_بروفيدير_ستاتوس_ريفريش_ستاتوس` | `memory_vault.core.tui.ProviderStatus.refresh_status` | دالة |
| `ميموري_فاولت_كور_توي_بروفيدير_ستاتوس_عند_ماونت` | `memory_vault.core.tui.ProviderStatus.on_mount` | دالة |
| `ميموري_فاولت_كور_توي_ديتيل_بانيل` | `memory_vault.core.tui.DetailPanel` | دالة |
| `ميموري_فاولت_كور_توي_ديتيل_بانيل_شو_باك` | `memory_vault.core.tui.DetailPanel.show_pack` | دالة |
| `ميموري_فاولت_كور_توي_ديتيل_بانيل_شو_سيسيون` | `memory_vault.core.tui.DetailPanel.show_session` | دالة |
| `ميموري_فاولت_كور_توي_ديتيل_بانيل_شو_ميساج` | `memory_vault.core.tui.DetailPanel.show_message` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير` | `memory_vault.core.tui.SessionBrowser` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير_اكتيون_ريفريش` | `memory_vault.core.tui.SessionBrowser.action_refresh` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير_اكتيون_رينديكس` | `memory_vault.core.tui.SessionBrowser.action_reindex` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير_اكتيون_يكسبورت` | `memory_vault.core.tui.SessionBrowser.action_export` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير_حمّل_سيسيونس` | `memory_vault.core.tui.SessionBrowser.load_sessions` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير_عند_قائمة_عرض_هيغليغتيد` | `memory_vault.core.tui.SessionBrowser.on_list_view_highlighted` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير_عند_ماونت` | `memory_vault.core.tui.SessionBrowser.on_mount` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير_عند_ينبوت_تشانجيد` | `memory_vault.core.tui.SessionBrowser.on_input_changed` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_بروسير_كومبوس` | `memory_vault.core.tui.SessionBrowser.compose` | دالة |
| `ميموري_فاولت_كور_توي_سيسيون_عنصر` | `memory_vault.core.tui.SessionItem` | دالة |
| `ميموري_فاولت_كور_توي_ميموري_فاولت_TUI` | `memory_vault.core.tui.MemoryVaultTUI` | دالة |
| `ميموري_فاولت_كور_توي_ميموري_فاولت_TUI_عند_ماونت` | `memory_vault.core.tui.MemoryVaultTUI.on_mount` | دالة |
| `ميموري_فاولت_كور_رينديرير_ريندير_ماركدون` | `memory_vault.core.renderer.render_markdown` | دالة |
| `ميموري_فاولت_كور_رينديرير_ريندير_هتمل` | `memory_vault.core.renderer.render_html` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس` | `memory_vault.core.session_index.SessionIndex` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_احذف` | `memory_vault.core.session_index.SessionIndex.remove` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_امسح` | `memory_vault.core.session_index.SessionIndex.clear` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_جلب` | `memory_vault.core.session_index.SessionIndex.get` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_سوماري_إحصاءات` | `memory_vault.core.session_index.SessionIndex.summary_stats` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_ضبط_موديل` | `memory_vault.core.session_index.SessionIndex.set_model` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_ضبط_وركيرس` | `memory_vault.core.session_index.SessionIndex.set_workers` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_عدد` | `memory_vault.core.session_index.SessionIndex.count` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_فهرس_جديد` | `memory_vault.core.session_index.SessionIndex.index_new` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_فهرس_سيسيون` | `memory_vault.core.session_index.SessionIndex.index_session` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_فهرس_كل` | `memory_vault.core.session_index.SessionIndex.index_all` | دالة |
| `ميموري_فاولت_كور_سيسيون_فهرس_سيسيون_فهرس_قائمة_ينديكسيد` | `memory_vault.core.session_index.SessionIndex.list_indexed` | دالة |
| `ميموري_فاولت_كور_لم_LLM_بروفيدير` | `memory_vault.core.llm.LLMProvider` | دالة |
| `ميموري_فاولت_كور_لم_LLM_بروفيدير_افتراضي_موديل` | `memory_vault.core.llm.LLMProvider.default_model` | دالة |
| `ميموري_فاولت_كور_لم_LLM_بروفيدير_افيلابل` | `memory_vault.core.llm.LLMProvider.available` | دالة |
| `ميموري_فاولت_كور_لم_LLM_بروفيدير_تشات` | `memory_vault.core.llm.LLMProvider.chat` | دالة |
| `ميموري_فاولت_كور_لم_افتح_AI_كومباتيبل_بروفيدير` | `memory_vault.core.llm.OpenAICompatibleProvider` | دالة |
| `ميموري_فاولت_كور_لم_افتح_AI_كومباتيبل_بروفيدير_افتراضي_موديل` | `memory_vault.core.llm.OpenAICompatibleProvider.default_model` | دالة |
| `ميموري_فاولت_كور_لم_افتح_AI_كومباتيبل_بروفيدير_افيلابل` | `memory_vault.core.llm.OpenAICompatibleProvider.available` | دالة |
| `ميموري_فاولت_كور_لم_افتح_AI_كومباتيبل_بروفيدير_تشات` | `memory_vault.core.llm.OpenAICompatibleProvider.chat` | دالة |
| `ميموري_فاولت_كور_لم_انثروبيك_بروفيدير` | `memory_vault.core.llm.AnthropicProvider` | دالة |
| `ميموري_فاولت_كور_لم_انثروبيك_بروفيدير_افتراضي_موديل` | `memory_vault.core.llm.AnthropicProvider.default_model` | دالة |
| `ميموري_فاولت_كور_لم_انثروبيك_بروفيدير_افيلابل` | `memory_vault.core.llm.AnthropicProvider.available` | دالة |
| `ميموري_فاولت_كور_لم_انثروبيك_بروفيدير_تشات` | `memory_vault.core.llm.AnthropicProvider.chat` | دالة |
| `ميموري_فاولت_كور_لم_جلب_بروفيدير` | `memory_vault.core.llm.get_provider` | دالة |
| `ميموري_فاولت_كور_لم_ريجيستير_بروفيدير` | `memory_vault.core.llm.register_provider` | دالة |
| `ميموري_فاولت_كور_لم_قائمة_بروفيديرس` | `memory_vault.core.llm.list_providers` | دالة |
| `ميموري_فاولت_كور_لم_كلاودفلار_AI` | `memory_vault.core.llm.CloudflareAI` | دالة |
| `ميموري_فاولت_كور_لم_كلاودفلار_AI_افتراضي_موديل` | `memory_vault.core.llm.CloudflareAI.default_model` | دالة |
| `ميموري_فاولت_كور_لم_كلاودفلار_AI_افيلابل` | `memory_vault.core.llm.CloudflareAI.available` | دالة |
| `ميموري_فاولت_كور_لم_كلاودفلار_AI_تشات` | `memory_vault.core.llm.CloudflareAI.chat` | دالة |
| `ميموري_فاولت_كور_لم_وفيريد` | `memory_vault.core.llm.override` | دالة |
| `ميموري_فاولت_كور_مانيفيست_ارتيفاكت_فهرس` | `memory_vault.core.manifest.ArtifactIndex` | دالة |
| `ميموري_فاولت_كور_مانيفيست_تول_وساج` | `memory_vault.core.manifest.ToolUsage` | دالة |
| `ميموري_فاولت_كور_مانيفيست_مانيفيست` | `memory_vault.core.manifest.Manifest` | دالة |
| `ميموري_فاولت_كور_مانيفيست_مانيفيست_إلى_جسون` | `memory_vault.core.manifest.Manifest.to_json` | دالة |
| `ميموري_فاولت_كور_مانيفيست_مانيفيست_إلى_قاموس` | `memory_vault.core.manifest.Manifest.to_dict` | دالة |
| `ميموري_فاولت_كور_مانيفيست_مانيفيست_فاليدات` | `memory_vault.core.manifest.Manifest.validate` | دالة |
| `ميموري_فاولت_كور_مانيفيست_مانيفيست_فروم_جسون` | `memory_vault.core.manifest.Manifest.from_json` | دالة |
| `ميموري_فاولت_كور_مانيفيست_مانيفيست_فروم_قاموس` | `memory_vault.core.manifest.Manifest.from_dict` | دالة |
| `ميموري_فاولت_كور_مانيفيست_مانيفيست_هل_فاليد` | `memory_vault.core.manifest.Manifest.is_valid` | دالة |
| `ميموري_فاولت_كور_مانيفيست_ناراتيف_فهرس` | `memory_vault.core.manifest.NarrativeIndex` | دالة |
| `ميموري_فاولت_كور_ناراتور_سيسيون_ناراتور` | `memory_vault.core.narrator.SessionNarrator` | دالة |
| `ميموري_فاولت_كور_ناراتور_سيسيون_ناراتور_سوماريز` | `memory_vault.core.narrator.SessionNarrator.summarize` | دالة |
| `ميموري_فاولت_كور_ناراتور_ناراتيف_نتيجة` | `memory_vault.core.narrator.NarrativeResult` | دالة |
| `ميموري_فاولت_ويبهوك_سيرف` | `memory_vault.webhook.serve` | دالة |
| `ميموري_فاولت_ويبهوك_ويبهوك_هاندلير` | `memory_vault.webhook.WebhookHandler` | دالة |
| `ميموري_فاولت_ويبهوك_ويبهوك_هاندلير_دو_GET` | `memory_vault.webhook.WebhookHandler.do_GET` | دالة |
| `ميموري_فاولت_ويبهوك_ويبهوك_هاندلير_دو_POST` | `memory_vault.webhook.WebhookHandler.do_POST` | دالة |
| `ميموري_فاولت_ويبهوك_ويبهوك_هاندلير_سجل_ميساج` | `memory_vault.webhook.WebhookHandler.log_message` | دالة |
| `ميموري_فاولت_PACK_TYPE_كونتيكست` | `memory_vault.PACK_TYPE_CONTEXT` | ثابت |
| `ميموري_فاولت_كلي_مين_هيرميس_ميموري_يكستينسيون` | `memory_vault.cli.main.HERMES_MEMORY_EXTENSION` | ثابت |
| `ميموري_فاولت_كور_باك_هيرميس_ميموري_يكستينسيون` | `memory_vault.core.pack.HERMES_MEMORY_EXTENSION` | ثابت |
| `ميموري_فاولت_كور_بويلدير_PACK_TYPE_DAILY` | `memory_vault.core.builder.PACK_TYPE_DAILY` | ثابت |
| `ميموري_فاولت_كور_بويلدير_PACK_TYPE_بروجيكت` | `memory_vault.core.builder.PACK_TYPE_PROJECT` | ثابت |
| `ميموري_فاولت_كور_توي_ميموري_فاولت_TUI_CSS` | `memory_vault.core.tui.MemoryVaultTUI.CSS` | ثابت |
| `ميموري_فاولت_كور_توي_ميموري_فاولت_TUI_SUB_TITLE` | `memory_vault.core.tui.MemoryVaultTUI.SUB_TITLE` | ثابت |
| `ميموري_فاولت_كور_توي_ميموري_فاولت_TUI_TITLE` | `memory_vault.core.tui.MemoryVaultTUI.TITLE` | ثابت |
| `ميموري_فاولت_كور_توي_هيرميس_ميموري_يكستينسيون` | `memory_vault.core.tui.HERMES_MEMORY_EXTENSION` | ثابت |
| `ميموري_فاولت_كور_سيسيون_فهرس_TITLE_برومبت` | `memory_vault.core.session_index.TITLE_PROMPT` | ثابت |
| `ميموري_فاولت_كور_لم_DEEP_MODEL` | `memory_vault.core.llm.DEEP_MODEL` | ثابت |
| `ميموري_فاولت_كور_لم_FAST_MODEL` | `memory_vault.core.llm.FAST_MODEL` | ثابت |
| `ميموري_فاولت_كور_مانيفيست_PACK_TYPE_DAILY` | `memory_vault.core.manifest.PACK_TYPE_DAILY` | ثابت |
| `ميموري_فاولت_كور_مانيفيست_PACK_TYPE_بروجيكت` | `memory_vault.core.manifest.PACK_TYPE_PROJECT` | ثابت |
| `ميموري_فاولت_كور_مانيفيست_PACK_TYPE_كونتيكست` | `memory_vault.core.manifest.PACK_TYPE_CONTEXT` | ثابت |
| `ميموري_فاولت_كور_مانيفيست_PACK_TYPE_ميموري` | `memory_vault.core.manifest.PACK_TYPE_MEMORY` | ثابت |
| `ميموري_فاولت_كور_مانيفيست_كورينت_فورمات_فيرسيون` | `memory_vault.core.manifest.CURRENT_FORMAT_VERSION` | ثابت |
| `ميموري_فاولت_كور_ناراتور_DEEP_MODEL` | `memory_vault.core.narrator.DEEP_MODEL` | ثابت |
| `ميموري_فاولت_كور_ناراتور_FAST_MODEL` | `memory_vault.core.narrator.FAST_MODEL` | ثابت |
| `ميموري_فاولت_كورينت_فورمات_فيرسيون` | `memory_vault.CURRENT_FORMAT_VERSION` | ثابت |
