from django.utils import translation


class ForceAdminPersianMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/admin/"):
            translation.activate("fa")
            request.language_CODE = "fa"
        return self.get_response(request)
