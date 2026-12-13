from django.shortcuts import render, redirect
from apps.usuarios.models import Usuario
from .forms import EventoForm
from .models import Evento
from django.db.models import Q
from apps.materias.models import AtividadeClassroom
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404

# CRUD EVENTOS

def criar_evento(request):
    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return JsonResponse({"ok": False}, status=401) if request.headers.get(
            "X-Requested-With"
        ) == "XMLHttpRequest" else redirect("usuarios:login")

    usuario = get_object_or_404(Usuario, id=usuario_id)

    if request.method == "POST":
        form = EventoForm(request.POST)

        if form.is_valid():
            evento = form.save(commit=False)
            evento.criador = usuario
            evento.visibilidade = "PESSOAL"
            evento.turma = None
            evento.save()

            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return JsonResponse({
                    "ok": True,
                    "evento": {
                        "id": str(evento.id),
                        "titulo": evento.titulo,
                        "descricao": evento.descricao,
                        "categoria": evento.get_categoria_display(),
                        "data": evento.data.isoformat(),
                        "horario": evento.horario.strftime("%H:%M"),
                        "criador_id": str(usuario.id),
                    }
                })

            return redirect("eventos:listar_eventos")

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({
                "ok": False,
                "errors": form.errors.get_json_data()
            }, status=400)

    else:
        form = EventoForm()

    return render(request, "eventos/criar_evento.html", {
        "form": form,
        "usuario": usuario
    })


def lista_eventos(request):
    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return redirect("usuarios:login")

    usuario = get_object_or_404(Usuario, id=usuario_id)

    eventos = Evento.objects.filter(
        criador=usuario
    ).order_by("data", "horario")

    return render(request, "eventos/listar_eventos.html", {
        "eventos": eventos,
        "usuario": usuario
    })


def editar_evento(request, id):
    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return JsonResponse({"ok": False}, status=401) if request.headers.get(
            "X-Requested-With"
        ) == "XMLHttpRequest" else redirect("usuarios:login")

    usuario = get_object_or_404(Usuario, id=usuario_id)

    evento = get_object_or_404(Evento, id=id, criador=usuario)

    if request.method == "POST":
        form = EventoForm(request.POST, instance=evento)

        if form.is_valid():
            evento = form.save()

            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return JsonResponse({
                    "ok": True,
                    "evento": {
                        "id": str(evento.id),
                        "titulo": evento.titulo,
                        "descricao": evento.descricao,
                        "categoria": evento.get_categoria_display(),
                        "data": evento.data.isoformat(),
                        "horario": evento.horario.strftime("%H:%M"),
                        "criador_id": str(usuario.id),
                    }
                })

            return redirect("eventos:listar_eventos")

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({
                "ok": False,
                "errors": form.errors.get_json_data()
            }, status=400)

    else:
        form = EventoForm(instance=evento)

    return render(request, "eventos/editar_evento.html", {
        "form": form,
        "evento": evento,
        "usuario": usuario
    })


def excluir_evento(request, id):
    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return JsonResponse({"ok": False}, status=401) if request.headers.get(
            "X-Requested-With"
        ) == "XMLHttpRequest" else redirect("usuarios:login")

    usuario = get_object_or_404(Usuario, id=usuario_id)

    evento = get_object_or_404(Evento, id=id, criador=usuario)

    if request.method == "POST":
        evento_id = str(evento.id)
        evento.delete()

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({
                "ok": True,
                "id": evento_id
            })

        return redirect("eventos:listar_eventos")

    return render(request, "eventos/excluir_evento.html", {
        "evento": evento,
        "usuario": usuario
    })


def calendario(request):
    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return redirect("usuarios:login")

    usuario = get_object_or_404(Usuario, id=usuario_id)

    eventos = Evento.objects.filter(
        criador=usuario
    ).order_by("data", "horario")

    atividades_classroom = AtividadeClassroom.objects.filter(
        usuario=usuario
    ).order_by("data_entrega")

    return render(request, "eventos/calendario.html", {
        "eventos": eventos,
        "usuario": usuario,
        "usuario_id": str(usuario.id),
        "atividades_classroom": atividades_classroom,
        "form": EventoForm()
    })