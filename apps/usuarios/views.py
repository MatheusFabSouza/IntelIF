from django.shortcuts import redirect, render
from django.contrib.auth import logout as django_logout
from .models import Usuario
from .suap import oauth
from .google import oauth as google_oauth

from apps.materias.suap import sincronizar_materias
from apps.materias.classroom import sincronizar_atividades_classroom
from .forms import FotoPerfilForm

def login(request):
    if request.session.get("usuario_id"):
        return redirect("home")

    return render(request, "usuarios/login.html")


def suap_login(request):
    redirect_uri = request.build_absolute_uri("/usuarios/callback/")
    return oauth.suap.authorize_redirect(request, redirect_uri)


def callback(request):
    token = oauth.suap.authorize_access_token(request)

    request.session["suap_token"] = token

    resposta = oauth.suap.get("rh/meus-dados",token=token)

    resposta.raise_for_status()

    dados = resposta.json()

    id_suap = dados["id"]
    nome = dados["nome_usual"]
    email = dados["email"]
    matricula = dados["matricula"]
    tipo_usuario = dados["tipo_vinculo"]

    vinculo = dados["vinculo"]
    
    campus = vinculo.get("campus", "")
    categoria = ""
    curso = ""

    if tipo_usuario == "Aluno":
        detalhamento = vinculo.get("detalhamento", {})
        curso = detalhamento.get("curso", "")

    elif tipo_usuario == "Servidor":
        detalhamento = vinculo.get("detalhamento", {})
        categoria = detalhamento.get("categoria", "")

    usuario, criado = Usuario.objects.update_or_create(
        id_suap=id_suap,
        defaults={
            "nome": nome,
            "email": email,
            "matricula": matricula,
            "tipo_usuario": tipo_usuario,
            "categoria": categoria,
            "campus": campus,
            "curso": curso,
            "foto": dados.get("url_foto_150x200", ""),
        }
    )

    sincronizar_materias(usuario, token)

    request.session["usuario_id"] = str(usuario.id)
    
    # Alunos continuam normalmente no IntelIF.
    if usuario.tipo_usuario == "Aluno":
        sincronizar_materias(usuario, token)
        return redirect("home")

    # Outros vínculos são direcionados para a página de aviso.
    return redirect("usuarios:em_breve")


def logout(request):
    request.session.pop("suap_token", None)
    django_logout(request)

    return redirect("/")

def google_login(request):
    redirect_uri = request.build_absolute_uri("/usuarios/google/callback/")
    return google_oauth.google.authorize_redirect(request, redirect_uri)


def google_callback(request):
    token = google_oauth.google.authorize_access_token(request)

    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return redirect("/usuarios/login/")

    request.session["google_token"] = token

    usuario = Usuario.objects.get(id=usuario_id)

    quantidade = sincronizar_atividades_classroom(usuario, token)

    print("ATIVIDADES SINCRONIZADAS NO LOGIN:", quantidade)
    
    return redirect("/")

def sincronizar_classroom(request):

    usuario_id = request.session.get("usuario_id")
    google_token = request.session.get("google_token")

    if not usuario_id:
        return redirect("/usuarios/login/")

    if not google_token:
        return redirect("/usuarios/google/login/")

    usuario = Usuario.objects.get(
        id=usuario_id
    )

    quantidade = sincronizar_atividades_classroom(
        usuario,
        google_token,
        completa=True
    )

    print("ATIVIDADES SINCRONIZADAS:", quantidade)

    return redirect("usuarios:perfil")

def perfil(request):

    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return redirect("/usuarios/login/")

    usuario = Usuario.objects.get(id=usuario_id)
    foto_form = FotoPerfilForm()

    if request.method == "POST":
        foto_form = FotoPerfilForm(request.POST, request.FILES)
        if foto_form.is_valid():
            nome_foto_anterior = usuario.foto_perfil.name if usuario.foto_perfil else ""
            usuario.foto_perfil = foto_form.cleaned_data["foto"]
            usuario.save(update_fields=["foto_perfil"])
            if nome_foto_anterior:
                Usuario._meta.get_field("foto_perfil").storage.delete(nome_foto_anterior)
            return redirect("usuarios:perfil")

    return render(request, "usuarios/perfil.html", {
        "usuario": usuario,
        "foto_form": foto_form,
        "classroom_conectado": bool(request.session.get("google_token")),
    })

def em_breve(request):
    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return redirect("usuarios:login")

    usuario = Usuario.objects.get(id=usuario_id)

    if usuario.tipo_usuario == "Aluno":
        return redirect("home")

    modulo = usuario.categoria or usuario.tipo_usuario

    return render(request, "usuarios/em_breve.html", {
        "usuario": usuario,
        "modulo": modulo,
    })