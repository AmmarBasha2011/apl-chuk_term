"""مولّد تلقائياً — مكتبة chuk_term لـ APL.

مكتبة chuk_term للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chuk_term، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHUK_TERM_FUNCS = {
    "تشوك_تيرم_كلي_مين": "chuk_term.cli.main",
    "تشوك_تيرم_وي_اوتبوت_امسح": "chuk_term.ui.output.clear",
    "تشوك_تيرم_وي_اوتبوت_برينت": "chuk_term.ui.output.print",
    "تشوك_تيرم_وي_اوتبوت_برينت_ستاتوس_سطر": "chuk_term.ui.output.print_status_line",
    "تشوك_تيرم_وي_اوتبوت_تيب": "chuk_term.ui.output.tip",
    "تشوك_تيرم_وي_اوتبوت_خطأ": "chuk_term.ui.output.error",
    "تشوك_تيرم_وي_اوتبوت_ديبوج": "chuk_term.ui.output.debug",
    "تشوك_تيرم_وي_اوتبوت_رول": "chuk_term.ui.output.rule",
    "تشوك_تيرم_وي_اوتبوت_ستاتوس": "chuk_term.ui.output.status",
    "تشوك_تيرم_وي_اوتبوت_سوكسيس": "chuk_term.ui.output.success",
    "تشوك_تيرم_وي_اوتبوت_فاتال": "chuk_term.ui.output.fatal",
    "تشوك_تيرم_وي_اوتبوت_كوماند": "chuk_term.ui.output.command",
    "تشوك_تيرم_وي_اوتبوت_معلومات": "chuk_term.ui.output.info",
    "تشوك_تيرم_وي_اوتبوت_هينت": "chuk_term.ui.output.hint",
    "تشوك_تيرم_وي_اوتبوت_وارنينج": "chuk_term.ui.output.warning",
    "تشوك_تيرم_وي_بانيرس_بانير_ستيل": "chuk_term.ui.banners.BannerStyle",
    "تشوك_تيرم_وي_بانيرس_ديسبلي_تشات_بانير": "chuk_term.ui.banners.display_chat_banner",
    "تشوك_تيرم_وي_بانيرس_ديسبلي_خطأ_بانير": "chuk_term.ui.banners.display_error_banner",
    "تشوك_تيرم_وي_بانيرس_ديسبلي_دياجنوستيك_بانير": "chuk_term.ui.banners.display_diagnostic_banner",
    "تشوك_تيرم_وي_بانيرس_ديسبلي_سوكسيس_بانير": "chuk_term.ui.banners.display_success_banner",
    "تشوك_تيرم_وي_بانيرس_ديسبلي_سيسيون_بانير": "chuk_term.ui.banners.display_session_banner",
    "تشوك_تيرم_وي_بانيرس_ديسبلي_ويلكوم_بانير": "chuk_term.ui.banners.display_welcome_banner",
    "تشوك_تيرم_وي_بانيرس_ديسبلي_ينتيراكتيف_بانير": "chuk_term.ui.banners.display_interactive_banner",
    "تشوك_تيرم_وي_برومبتس_إنشاء_مينو": "chuk_term.ui.prompts.create_menu",
    "تشوك_تيرم_وي_برومبتس_اسك": "chuk_term.ui.prompts.ask",
    "تشوك_تيرم_وي_برومبتس_اسك_رقم": "chuk_term.ui.prompts.ask_number",
    "تشوك_تيرم_وي_برومبتس_برومبت_ستيل": "chuk_term.ui.prompts.PromptStyle",
    "تشوك_تيرم_وي_برومبتس_برومبت_فور_إعادة_محاولة": "chuk_term.ui.prompts.prompt_for_retry",
    "تشوك_تيرم_وي_برومبتس_برومبت_فور_تول_كونفيرماتيون": "chuk_term.ui.prompts.prompt_for_tool_confirmation",
    "تشوك_تيرم_وي_برومبتس_سيليكت_فروم_قائمة": "chuk_term.ui.prompts.select_from_list",
    "تشوك_تيرم_وي_برومبتس_سيليكت_مولتيبل": "chuk_term.ui.prompts.select_multiple",
    "تشوك_تيرم_وي_برومبتس_كونفيرم": "chuk_term.ui.prompts.confirm",
    "تشوك_تيرم_وي_تيرمينال_التيرنات_سكرين": "chuk_term.ui.terminal.alternate_screen",
    "تشوك_تيرم_وي_تيرمينال_امسح_أسطر": "chuk_term.ui.terminal.clear_lines",
    "تشوك_تيرم_وي_تيرمينال_امسح_سطر": "chuk_term.ui.terminal.clear_line",
    "تشوك_تيرم_وي_تيرمينال_امسح_سكرين": "chuk_term.ui.terminal.clear_screen",
    "تشوك_تيرم_وي_تيرمينال_بيل": "chuk_term.ui.terminal.bell",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير": "chuk_term.ui.terminal.TerminalManager",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_التيرنات_سكرين": "chuk_term.ui.terminal.TerminalManager.alternate_screen",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_امسح": "chuk_term.ui.terminal.TerminalManager.clear",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_امسح_أسطر": "chuk_term.ui.terminal.TerminalManager.clear_lines",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_امسح_سطر": "chuk_term.ui.terminal.TerminalManager.clear_line",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_برينت_هيبيرلينك": "chuk_term.ui.terminal.TerminalManager.print_hyperlink",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_بيل": "chuk_term.ui.terminal.TerminalManager.bell",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_جلب_تيرمينال_بروجرام": "chuk_term.ui.terminal.TerminalManager.get_terminal_program",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_جلب_تيرمينال_معلومات": "chuk_term.ui.terminal.TerminalManager.get_terminal_info",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_جلب_حجم": "chuk_term.ui.terminal.TerminalManager.get_size",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_جلب_كولور_ليفيل": "chuk_term.ui.terminal.TerminalManager.get_color_level",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_ريستور": "chuk_term.ui.terminal.TerminalManager.restore",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_ريستور_كورسور_بوسيتيون": "chuk_term.ui.terminal.TerminalManager.restore_cursor_position",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_ريسيت": "chuk_term.ui.terminal.TerminalManager.reset",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_ساف_كورسور_بوسيتيون": "chuk_term.ui.terminal.TerminalManager.save_cursor_position",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_سوبورتس_256_كولورس": "chuk_term.ui.terminal.TerminalManager.supports_256_colors",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_سوبورتس_ترويكولور": "chuk_term.ui.terminal.TerminalManager.supports_truecolor",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_سوبورتس_كولور": "chuk_term.ui.terminal.TerminalManager.supports_color",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_شو_كورسور": "chuk_term.ui.terminal.TerminalManager.show_cursor",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_ضبط_تيتل": "chuk_term.ui.terminal.TerminalManager.set_title",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_ضبط_تيتل_بروجريس": "chuk_term.ui.terminal.TerminalManager.set_title_progress",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_كلينوب_اسينسيو": "chuk_term.ui.terminal.TerminalManager.cleanup_asyncio",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_موف_كورسور_دون": "chuk_term.ui.terminal.TerminalManager.move_cursor_down",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_موف_كورسور_وب": "chuk_term.ui.terminal.TerminalManager.move_cursor_up",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_هل_تموكس": "chuk_term.ui.terminal.TerminalManager.is_tmux",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_هل_سش": "chuk_term.ui.terminal.TerminalManager.is_ssh",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_هل_سكرين": "chuk_term.ui.terminal.TerminalManager.is_screen",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_هيبيرلينك": "chuk_term.ui.terminal.TerminalManager.hyperlink",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_هيد_كورسور": "chuk_term.ui.terminal.TerminalManager.hide_cursor",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_يكسيت_التيرنات_سكرين": "chuk_term.ui.terminal.TerminalManager.exit_alternate_screen",
    "تشوك_تيرم_وي_تيرمينال_تيرمينال_ماناجير_ينتير_التيرنات_سكرين": "chuk_term.ui.terminal.TerminalManager.enter_alternate_screen",
    "تشوك_تيرم_وي_تيرمينال_جلب_تيرمينال_حجم": "chuk_term.ui.terminal.get_terminal_size",
    "تشوك_تيرم_وي_تيرمينال_جلب_تيرمينال_معلومات": "chuk_term.ui.terminal.get_terminal_info",
    "تشوك_تيرم_وي_تيرمينال_ريستور_تيرمينال": "chuk_term.ui.terminal.restore_terminal",
    "تشوك_تيرم_وي_تيرمينال_ريستور_كورسور_بوسيتيون": "chuk_term.ui.terminal.restore_cursor_position",
    "تشوك_تيرم_وي_تيرمينال_ريسيت_تيرمينال": "chuk_term.ui.terminal.reset_terminal",
    "تشوك_تيرم_وي_تيرمينال_ساف_كورسور_بوسيتيون": "chuk_term.ui.terminal.save_cursor_position",
    "تشوك_تيرم_وي_تيرمينال_شو_كورسور": "chuk_term.ui.terminal.show_cursor",
    "تشوك_تيرم_وي_تيرمينال_ضبط_تيرمينال_تيتل": "chuk_term.ui.terminal.set_terminal_title",
    "تشوك_تيرم_وي_تيرمينال_موف_كورسور_دون": "chuk_term.ui.terminal.move_cursor_down",
    "تشوك_تيرم_وي_تيرمينال_موف_كورسور_وب": "chuk_term.ui.terminal.move_cursor_up",
    "تشوك_تيرم_وي_تيرمينال_هيبيرلينك": "chuk_term.ui.terminal.hyperlink",
    "تشوك_تيرم_وي_تيرمينال_هيد_كورسور": "chuk_term.ui.terminal.hide_cursor",
    "تشوك_تيرم_وي_ثيم_ابلي_ثيم_إلى_اوتبوت": "chuk_term.ui.theme.apply_theme_to_output",
    "تشوك_تيرم_وي_ثيم_تيرمينال_كولور_ستشيم": "chuk_term.ui.theme.TerminalColorScheme",
    "تشوك_تيرم_وي_ثيم_ثيم": "chuk_term.ui.theme.Theme",
    "تشوك_تيرم_وي_ثيم_ثيم_جلب_كومبونينت_ستيل": "chuk_term.ui.theme.Theme.get_component_style",
    "تشوك_تيرم_وي_ثيم_ثيم_ستيل": "chuk_term.ui.theme.Theme.style",
    "تشوك_تيرم_وي_ثيم_ثيم_شاولد_شو_بانيرس": "chuk_term.ui.theme.Theme.should_show_banners",
    "تشوك_تيرم_وي_ثيم_ثيم_شاولد_شو_بوكسيس": "chuk_term.ui.theme.Theme.should_show_boxes",
    "تشوك_تيرم_وي_ثيم_ثيم_شاولد_شو_يكونس": "chuk_term.ui.theme.Theme.should_show_icons",
    "تشوك_تيرم_وي_ثيم_ثيم_فورمات": "chuk_term.ui.theme.Theme.format",
    "تشوك_تيرم_وي_ثيم_ثيم_هل_مينيمال": "chuk_term.ui.theme.Theme.is_minimal",
    "تشوك_تيرم_وي_ثيم_جلب_افيلابل_ثيميس": "chuk_term.ui.theme.get_available_themes",
    "تشوك_تيرم_وي_ثيم_جلب_ثيم": "chuk_term.ui.theme.get_theme",
    "تشوك_تيرم_وي_ثيم_جلب_ستيل_فور_ليفيل": "chuk_term.ui.theme.get_style_for_level",
    "تشوك_تيرم_وي_ثيم_دارك_كولور_ستشيم": "chuk_term.ui.theme.DarkColorScheme",
    "تشوك_تيرم_وي_ثيم_ضبط_ثيم": "chuk_term.ui.theme.set_theme",
    "تشوك_تيرم_وي_ثيم_فورمات_ويث_ثيم": "chuk_term.ui.theme.format_with_theme",
    "تشوك_تيرم_وي_ثيم_كولور_ستشيم": "chuk_term.ui.theme.ColorScheme",
    "تشوك_تيرم_وي_ثيم_ليغت_كولور_ستشيم": "chuk_term.ui.theme.LightColorScheme",
    "تشوك_تيرم_وي_ثيم_مينيمال_كولور_ستشيم": "chuk_term.ui.theme.MinimalColorScheme",
    "تشوك_تيرم_وي_ثيم_مينيمال_يكونس": "chuk_term.ui.theme.MinimalIcons",
    "تشوك_تيرم_وي_ثيم_وس_ثيم": "chuk_term.ui.theme.use_theme",
    "تشوك_تيرم_وي_ثيم_يكونس": "chuk_term.ui.theme.Icons",
    "تشوك_تيرم_وي_ستريمينج_ستريمينج_اسيستانت": "chuk_term.ui.streaming.StreamingAssistant",
    "تشوك_تيرم_وي_ستريمينج_ستريمينج_اسيستانت_بدء": "chuk_term.ui.streaming.StreamingAssistant.start",
    "تشوك_تيرم_وي_ستريمينج_ستريمينج_اسيستانت_حدّث": "chuk_term.ui.streaming.StreamingAssistant.update",
    "تشوك_تيرم_وي_ستريمينج_ستريمينج_اسيستانت_فيناليز": "chuk_term.ui.streaming.StreamingAssistant.finalize",
    "تشوك_تيرم_وي_ستريمينج_ستريمينج_ميساج": "chuk_term.ui.streaming.StreamingMessage",
    "تشوك_تيرم_وي_ستريمينج_ستريمينج_ميساج_حدّث": "chuk_term.ui.streaming.StreamingMessage.update",
    "تشوك_تيرم_وي_ستريمينج_ستريمينج_ميساج_ضبط_كونتينت": "chuk_term.ui.streaming.StreamingMessage.set_content",
    "تشوك_تيرم_وي_ستريمينج_ستريمينج_ميساج_فيناليز": "chuk_term.ui.streaming.StreamingMessage.finalize",
    "تشوك_تيرم_وي_ستريمينج_ليف_ستاتوس": "chuk_term.ui.streaming.LiveStatus",
    "تشوك_تيرم_وي_ستريمينج_ليف_ستاتوس_إيقاف": "chuk_term.ui.streaming.LiveStatus.stop",
    "تشوك_تيرم_وي_ستريمينج_ليف_ستاتوس_بدء": "chuk_term.ui.streaming.LiveStatus.start",
    "تشوك_تيرم_وي_ستريمينج_ليف_ستاتوس_حدّث": "chuk_term.ui.streaming.LiveStatus.update",
    "تشوك_تيرم_وي_فورماتيرس_فورمات_تابل": "chuk_term.ui.formatters.format_table",
    "تشوك_تيرم_وي_فورماتيرس_فورمات_تري": "chuk_term.ui.formatters.format_tree",
    "تشوك_تيرم_وي_فورماتيرس_فورمات_تول_استدعاء": "chuk_term.ui.formatters.format_tool_call",
    "تشوك_تيرم_وي_فورماتيرس_فورمات_تول_نتيجة": "chuk_term.ui.formatters.format_tool_result",
    "تشوك_تيرم_وي_فورماتيرس_فورمات_تيميستامب": "chuk_term.ui.formatters.format_timestamp",
    "تشوك_تيرم_وي_فورماتيرس_فورمات_جسون": "chuk_term.ui.formatters.format_json",
    "تشوك_تيرم_وي_فورماتيرس_فورمات_خطأ": "chuk_term.ui.formatters.format_error",
    "تشوك_تيرم_وي_فورماتيرس_فورمات_ديف": "chuk_term.ui.formatters.format_diff",
    "تشوك_تيرم_وي_كود_ديسبلي_ديف": "chuk_term.ui.code.display_diff",
    "تشوك_تيرم_وي_كود_ديسبلي_سيد_حسب_سيد": "chuk_term.ui.code.display_side_by_side",
    "تشوك_تيرم_وي_كود_ديسبلي_كود": "chuk_term.ui.code.display_code",
    "تشوك_تيرم_وي_كود_ديسبلي_كود_اناليسيس": "chuk_term.ui.code.display_code_analysis",
    "تشوك_تيرم_وي_كود_ديسبلي_كود_ريفيو": "chuk_term.ui.code.display_code_review",
    "تشوك_تيرم_وي_كود_ديسبلي_ملف_تري": "chuk_term.ui.code.display_file_tree",
    "تشوك_تيرم_وي_كود_فورمات_كود_سنيبيت": "chuk_term.ui.code.format_code_snippet",
}

CHUK_TERM_CONSTS = {
    "تشوك_تيرم_TYPE_تشيكينج": "chuk_term.TYPE_CHECKING",
    "تشوك_تيرم_وي_برومبتس_HAS_تيرميوس": "chuk_term.ui.prompts.HAS_TERMIOS",
    "تشوك_تيرم_وي_برومبتس_برومبت_ستيل_ERROR": "chuk_term.ui.prompts.PromptStyle.ERROR",
    "تشوك_تيرم_وي_برومبتس_برومبت_ستيل_INFO": "chuk_term.ui.prompts.PromptStyle.INFO",
    "تشوك_تيرم_وي_برومبتس_برومبت_ستيل_افتراضي": "chuk_term.ui.prompts.PromptStyle.DEFAULT",
    "تشوك_تيرم_وي_برومبتس_برومبت_ستيل_سوكسيس": "chuk_term.ui.prompts.PromptStyle.SUCCESS",
    "تشوك_تيرم_وي_برومبتس_برومبت_ستيل_وارنينج": "chuk_term.ui.prompts.PromptStyle.WARNING",
}

IMPORT_MODULES = ['chuk_term', 'chuk_term.cli', 'chuk_term.ui.banners', 'chuk_term.ui.code', 'chuk_term.ui.formatters', 'chuk_term.ui.output', 'chuk_term.ui.prompts', 'chuk_term.ui.streaming', 'chuk_term.ui.terminal', 'chuk_term.ui.theme']
IMPORT_CHECK = r"(?<![\w.])(?:chuk_term)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHUK_TERM_HELP = [
    "# chuk_term - مكتبة chuk_term للغة APL",
]

_CHUK_TERM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chuk_term_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHUK_TERM_CONSTS:
        return CHUK_TERM_CONSTS[word]
    if word in CHUK_TERM_FUNCS:
        return CHUK_TERM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHUK_TERM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHUK_TERM_TOKEN.sub(_chuk_term_replace, text)
