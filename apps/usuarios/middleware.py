from django.shortcuts import redirect
from .models import Usuario


class VerificarVinculoMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        usuario_id = request.session.get("usuario_id")

        caminhos_permitidos = [
            "/usuarios/callback/",
            "/usuarios/em-breve/",
            "/usuarios/logout/",
        ]

        if (
            usuario_id
            and request.path not in caminhos_permitidos
            and not request.path.startswith("/static/")
            and not request.path.startswith("/media/")
        ):

            usuario = Usuario.objects.filter(
                id=usuario_id
            ).first()

            if usuario and usuario.tipo_usuario != "Aluno":
                return redirect("usuarios:em_breve")

        return self.get_response(request)