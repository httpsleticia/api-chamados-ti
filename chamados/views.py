import json
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Chamado


def chamado_para_dict(chamado):
    return {
        "id": chamado.id,
        "titulo": chamado.titulo,
        "solicitante": chamado.solicitante,
        "prioridade": chamado.prioridade,
        "resolvido": chamado.resolvido,
    }


@csrf_exempt
def chamados(request):
    if request.method == "GET":
        lista = [
            chamado_para_dict(c)
            for c in Chamado.objects.all().order_by("resolvido", "-prioridade", "id")
        ]
        return JsonResponse({"chamados": lista})

    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        for campo in ["titulo", "solicitante", "prioridade"]:
            valor = dados.get(campo)
            if valor is None or (isinstance(valor, str) and not valor.strip()):
                return JsonResponse(
                    {"erro": f"O campo {campo} é obrigatório."}, status=400
                )

        try:
            prioridade = int(dados["prioridade"])
            if prioridade not in (1, 2, 3):
                raise ValueError
        except (ValueError, TypeError):
            return JsonResponse(
                {"erro": "A prioridade deve ser 1 (Baixa), 2 (Média) ou 3 (Alta)."},
                status=400,
            )

        chamado = Chamado.objects.create(
            titulo=dados["titulo"].strip(),
            solicitante=dados["solicitante"].strip(),
            prioridade=prioridade,
            resolvido=bool(dados.get("resolvido", False)),
        )
        return JsonResponse(chamado_para_dict(chamado), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def chamado_detalhe(request, id):
    try:
        chamado = Chamado.objects.get(id=id)
    except Chamado.DoesNotExist:
        return JsonResponse({"erro": "Chamado não encontrado."}, status=404)

    if request.method == "GET":
        return JsonResponse(chamado_para_dict(chamado))

    if request.method == "PUT":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        if "prioridade" in dados:
            try:
                prioridade = int(dados["prioridade"])
                if prioridade not in (1, 2, 3):
                    raise ValueError
                chamado.prioridade = prioridade
            except (ValueError, TypeError):
                return JsonResponse(
                    {"erro": "A prioridade deve ser 1 (Baixa), 2 (Média) ou 3 (Alta)."},
                    status=400,
                )

        if "titulo" in dados:
            chamado.titulo = str(dados["titulo"]).strip()
        if "solicitante" in dados:
            chamado.solicitante = str(dados["solicitante"]).strip()
        if "resolvido" in dados:
            chamado.resolvido = bool(dados["resolvido"])

        chamado.save()
        return JsonResponse(chamado_para_dict(chamado))

    if request.method == "DELETE":
        chamado.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


def pagina(request):
    return render(request, "chamados/index.html")