from django.shortcuts import render
from blog.models import Cidade, PontoTuristico, Hotel
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.core.files.storage import default_storage
from .models import Roteiro, RoteiroPonto  # Profile para armazenar a foto do usuário
from django.contrib.auth.decorators import login_required
# Create your views here.


def programar_roteiro(request):
    if request.method == "POST":
        partida = request.POST.get("partida")
        data_inicio = request.POST.get("data_inicio")
        dias = request.POST.get("dias")
        experiencia = request.POST.get("experiencia")
        pontos_ids = request.POST.getlist("pontos_selecionados")

        roteiro = Roteiro.objects.create(
            usuario=request.user,
            partida=partida,
            data_inicio=data_inicio,
            dias=dias,
            experiencia=experiencia
        )
        roteiro.pontos.set(pontos_ids)
        roteiro.save()

        return redirect("detalhar_roteiro", roteiro_id=roteiro.id)

    pontos = PontoTuristico.objects.all()
    return render(request, "home/programar_roteiro.html", {"pontos": pontos})



@login_required
def meus_roteiros(request):
    roteiros = Roteiro.objects.filter(usuario=request.user).order_by('-data_inicio')
    return render(request, 'home/meus_roteiros.html', {'roteiros': roteiros})


def detalhar_roteiro(request, roteiro_id):
    roteiro = get_object_or_404(Roteiro, id=roteiro_id, usuario=request.user)
    lista_atracoes = roteiro.atracoes.split(", ")

    return render(request, "home/detalhes_roteiro.html", {
        "roteiro": roteiro,
        "lista_atracoes": lista_atracoes
    })





# ================ PAGINA INICIAL LOGIN =====================================================
def index(request):
    cidades = Cidade.objects.all()  # Recupera todas as cidades


    pesq = request.GET.get("pesq")
    pontos = PontoTuristico.objects.all()
    cachoeira = PontoTuristico.objects.filter(tipo='cachoeira')
    trilha = PontoTuristico.objects.filter(tipo='trilha')
    cultura = PontoTuristico.objects.filter(tipo='cultura')
    historia = PontoTuristico.objects.filter(tipo='historia')
    gastronomia =  PontoTuristico.objects.filter(tipo='gastronomia')

    if pesq:
        cidades = cidades.filter(nome__icontains=pesq)  # Corrigido para usar 'cidades'
    contexto = {
        'my_posts': cidades,
        'ponto_turiticos': pontos,
        'cachoeira': cachoeira,
        'trilhas': trilha ,
        'cultura': cultura ,
        'historia' : historia ,
        'gastronomia': gastronomia,
    }
    return render(request, 'home\index.html', contexto)


def destinos_por_nivel(request, nivel):
    destinos = PontoTuristico.objects.filter(nivel=nivel).values('nome')
    return JsonResponse(list(destinos), safe=False)


def acessar_city(request, city_id):
    city = get_object_or_404(Cidade, id=city_id)  # Usando get_object_or_404
    hoteis = Hotel.objects.filter(cidade=city) 
    ponto_turiticos = PontoTuristico.objects.filter(cidade=city)

    cachoeira = PontoTuristico.objects.filter(tipo='cachoeira',cidade=city)
    trilha = PontoTuristico.objects.filter(tipo='trilha',cidade=city)
    cultura = PontoTuristico.objects.filter(tipo='cultura',cidade=city)
    historia = PontoTuristico.objects.filter(tipo='historia',cidade=city)
    gastronomia =  PontoTuristico.objects.filter(tipo='gastronomia',cidade=city)
    

    contexto = {
        'city': city,
        'hoteis': hoteis,
        'ponto_turisticos': ponto_turiticos,
        'cachoeira': cachoeira,
        'trilhas': trilha ,
        'cultura': cultura ,
        'historia' : historia ,
        'gastronomia': gastronomia,
    }
    return render(request, 'home/acessar_city.html', contexto)

from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import LoginForm, CadastroForm

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')

            user = authenticate(request, username=email, password=password)
            print(f'Tentando autenticar: {email} / {password}')
            print(f'Usuário retornado pelo authenticate: {user}')

            if user is not None:
                auth_login(request, user)
                messages.success(request, f'Bem-vindo(a) {user.username}!')
                return redirect('index')  # Ajuste para sua URL após login
            else:
                messages.error(request, 'Usuário ou senha inválidos')
    else:
        form = LoginForm()
    
    return render(request, 'home/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def cadastro_view(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # Autentica o usuário para setar o backend correto
            user = authenticate(request, username=user.email, password=form.cleaned_data['password1'])
            if user is not None:
                auth_login(request, user)  # Agora o usuário tem o backend correto
                messages.success(request, 'Cadastro realizado com sucesso!')
                return redirect('index')
            else:
                messages.error(request, 'Erro ao autenticar o usuário após cadastro.')
        else:
            messages.error(request, 'Erro no cadastro. Verifique os dados.')
    else:
        form = CadastroForm()
    return render(request, 'home/cadastro.html', {'form': form})

# ADMIN REDIRECIONA
def admin(request):
    return redirect('blog')
# ============================================================================================
