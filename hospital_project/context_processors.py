from . import branding


def app_branding(request):
    return {
        'app_name': branding.APP_NAME,
        'app_description': branding.APP_DESCRIPTION,
        'copyright_notice': branding.COPYRIGHT_NOTICE,
        'app_logo': branding.APP_LOGO,
    }
