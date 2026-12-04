"""مولّد تلقائياً — مكتبة scrapy_playwright لـ APL.

مكتبة scrapy_playwright للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scrapy_playwright، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCRAPY_PLAYWRIGHT_FUNCS = {
    "سكرابي_بليوريغت_باج_باج_ميثود": "scrapy_playwright.page.PageMethod",
    "سكرابي_بليوريغت_بروفيدير_بروسير_بروفيدير": "scrapy_playwright.provider.BrowserProvider",
    "سكرابي_بليوريغت_بروفيدير_بروسير_بروفيدير_أغلق": "scrapy_playwright.provider.BrowserProvider.close",
    "سكرابي_بليوريغت_بروفيدير_بروسير_بروفيدير_بدء": "scrapy_playwright.provider.BrowserProvider.start",
    "سكرابي_بليوريغت_بروفيدير_بروسير_بروفيدير_لاونتش_بروسير": "scrapy_playwright.provider.BrowserProvider.launch_browser",
    "سكرابي_بليوريغت_بروفيدير_بروسير_بروفيدير_لاونتش_بيرسيستينت_كونتيكست": "scrapy_playwright.provider.BrowserProvider.launch_persistent_context",
    "سكرابي_بليوريغت_بروفيدير_بليوريغت_بروسير_بروفيدير": "scrapy_playwright.provider.PlaywrightBrowserProvider",
    "سكرابي_بليوريغت_بروفيدير_بليوريغت_بروسير_بروفيدير_أغلق": "scrapy_playwright.provider.PlaywrightBrowserProvider.close",
    "سكرابي_بليوريغت_بروفيدير_بليوريغت_بروسير_بروفيدير_بدء": "scrapy_playwright.provider.PlaywrightBrowserProvider.start",
    "سكرابي_بليوريغت_بروفيدير_بليوريغت_بروسير_بروفيدير_لاونتش_بروسير": "scrapy_playwright.provider.PlaywrightBrowserProvider.launch_browser",
    "سكرابي_بليوريغت_بروفيدير_بليوريغت_بروسير_بروفيدير_لاونتش_بيرسيستينت_كونتيكست": "scrapy_playwright.provider.PlaywrightBrowserProvider.launch_persistent_context",
    "سكرابي_بليوريغت_ميموساج_سكرابي_بليوريغت_ميموري_وساج_يكستينسيون": "scrapy_playwright.memusage.ScrapyPlaywrightMemoryUsageExtension",
    "سكرابي_بليوريغت_ميموساج_سكرابي_بليوريغت_ميموري_وساج_يكستينسيون_جلب_فيرتوال_حجم": "scrapy_playwright.memusage.ScrapyPlaywrightMemoryUsageExtension.get_virtual_size",
    "سكرابي_بليوريغت_هاندلير_إعداد": "scrapy_playwright.handler.Config",
    "سكرابي_بليوريغت_هاندلير_إعداد_فروم_سيتينجس": "scrapy_playwright.handler.Config.from_settings",
    "سكرابي_بليوريغت_هاندلير_بروسير_كونتيكست_غلاف": "scrapy_playwright.handler.BrowserContextWrapper",
    "سكرابي_بليوريغت_هاندلير_دونلود": "scrapy_playwright.handler.Download",
    "سكرابي_بليوريغت_هاندلير_سكرابي_بليوريغت_دونلود_هاندلير": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
    "سكرابي_بليوريغت_هاندلير_سكرابي_بليوريغت_دونلود_هاندلير_أغلق": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler.close",
    "سكرابي_بليوريغت_هاندلير_سكرابي_بليوريغت_دونلود_هاندلير_دونلود_ريكويست": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler.download_request",
    "سكرابي_بليوريغت_هاندلير_سكرابي_بليوريغت_دونلود_هاندلير_فروم_كراولير": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler.from_crawler",
    "سكرابي_بليوريغت_هيديرس_وس_سكرابي_هيديرس": "scrapy_playwright.headers.use_scrapy_headers",
}

SCRAPY_PLAYWRIGHT_CONSTS = {
    "سكرابي_بليوريغت_بروفيدير_TYPE_تشيكينج": "scrapy_playwright.provider.TYPE_CHECKING",
    "سكرابي_بليوريغت_هاندلير_TYPE_تشيكينج": "scrapy_playwright.handler.TYPE_CHECKING",
    "سكرابي_بليوريغت_هاندلير_افتراضي_بروسير_TYPE": "scrapy_playwright.handler.DEFAULT_BROWSER_TYPE",
    "سكرابي_بليوريغت_هاندلير_افتراضي_بروسير_بروفيدير": "scrapy_playwright.handler.DEFAULT_BROWSER_PROVIDER",
    "سكرابي_بليوريغت_هاندلير_افتراضي_كونتيكست_NAME": "scrapy_playwright.handler.DEFAULT_CONTEXT_NAME",
    "سكرابي_بليوريغت_هاندلير_بيرسيستينت_كونتيكست_PATH_KEY": "scrapy_playwright.handler.PERSISTENT_CONTEXT_PATH_KEY",
}

IMPORT_MODULES = ['scrapy_playwright', 'scrapy_playwright.handler', 'scrapy_playwright.headers', 'scrapy_playwright.memusage', 'scrapy_playwright.page', 'scrapy_playwright.provider']
IMPORT_CHECK = r"(?<![\w.])(?:scrapy_playwright)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCRAPY_PLAYWRIGHT_HELP = [
    "# scrapy_playwright - مكتبة scrapy_playwright للغة APL",
]

_SCRAPY_PLAYWRIGHT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scrapy_playwright_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCRAPY_PLAYWRIGHT_CONSTS:
        return SCRAPY_PLAYWRIGHT_CONSTS[word]
    if word in SCRAPY_PLAYWRIGHT_FUNCS:
        return SCRAPY_PLAYWRIGHT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCRAPY_PLAYWRIGHT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCRAPY_PLAYWRIGHT_TOKEN.sub(_scrapy_playwright_replace, text)
