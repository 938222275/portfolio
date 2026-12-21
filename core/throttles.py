from rest_framework.throttling import AnonRateThrottle


class ContactRateThrottle(AnonRateThrottle):
    scope = 'contact'

    def get_ident(self, request):
        # PythonAnywhere mijozning haqiqiy IP manzilini X-Real-IP da uzatadi.
        return request.META.get('HTTP_X_REAL_IP') or super().get_ident(request)
