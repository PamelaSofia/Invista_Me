from django.shortcuts import render
from django.shortcuts import HttpResponse
from .models import Investimento
from .forms import InvestimentoForm

def contato(request):
    return HttpResponse('Dados para contato:'
                        'Telefone: (19) 91234-5678'
                        'E-mail: pamelasofia@email.com')

def investimentos(request):
    dados = {
        'dados': Investimento.objects.all()   #vai até o banco de dados da tabela 'investimento', encontre todos os "objetos"(os registros) e depois retorne todos os registros encontrados
    }
    return render(request, 'investimentos/investimentos.html', context = dados)

#Essa função pega um ID de um investimento, busca o investimento correspondente no banco de dados, e então renderiza um template (detalhe.html) passando esse investimento como contexto
def detalhe(request, id_investimento):
    dados = {
        'dados': Investimento.objects.get(pk=id_investimento)
    }
    return render(request, 'investimentos/detalhe.html', dados)

def criar(request):
    investimento_form = InvestimentoForm()
    formulario = {
        'formulario': investimento_form
    }
    return render(request, 'investimentos/novo_investimento.html', context=formulario)
