from . import branding


def app_branding(request):
    return {
        'app_name': branding.APP_NAME,
        'app_description': branding.APP_DESCRIPTION,
        'copyright_notice': branding.COPYRIGHT_NOTICE,
        'app_logo': branding.APP_LOGO,
        'app_logo_dark': branding.APP_LOGO_DARK,
        'app_wordmark': branding.APP_WORDMARK,
        'app_wordmark_dark': branding.APP_WORDMARK_DARK,
        'app_favicon': branding.APP_FAVICON or branding.APP_LOGO,
    }
