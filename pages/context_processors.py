from django.conf import settings


def site(request):
    return {'company_name': settings.COMPANY_NAME}
