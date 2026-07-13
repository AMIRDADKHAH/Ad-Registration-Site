from django.shortcuts import redirect



class CustomLoginRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("account_app:login")
        
        return super().dispatch(request, *args, **kwargs)



class OwnerRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()

        if obj.user != request.user:
            return redirect("home_app:home")

        return super().dispatch(request, *args, **kwargs)