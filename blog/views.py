from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Cidade, ImagemCidade, ImagemHotel,  Hotel, PontoTuristico,ImagemPontoTuristico

# Create your views here.



def index(request):
    cidades = Cidade.objects.all()  # Recupera todas as cidades
    pesq = request.GET.get("pesq")
    if pesq:
        cidades = cidades.filter(nome__icontains=pesq)  # Corrigido para usar 'cidades'
    contexto = {
        'cidade': cidades
    }
    return render(request, 'blog/index.html', contexto)


def cidade(request, city_id):
    city = get_object_or_404(Cidade, id=city_id)  # Usando get_object_or_404
    hoteis = Hotel.objects.filter(cidade=city)
    ponto_turiticos = PontoTuristico.objects.filter(cidade=city)
    
    contexto = {
        'city': city,
        'hoteis': hoteis,  # Passando a lista de hotéis para o contexto
        'ponto_turiticos': ponto_turiticos
    }
    
    return render(request, 'blog/cidade.html', contexto)

def add_cidades(request):
    if request.method == "POST":
        nome = request.POST.get('nome').strip()
        estado = request.POST.get('estado').strip()
        pais = request.POST.get('pais').strip()
        populacao = request.POST.get('populacao').strip()
        area = request.POST.get('area').strip()
        descricao = request.POST.get('descricao', '').strip()
        imagens = request.FILES.getlist('imagens')  # Obtém a lista de imagens enviadas
      
        # Criação do objeto Cidade
        cidade = Cidade(
            nome=nome,
            estado=estado,
            pais=pais,
            populacao=int(populacao),
            area=area,
            descricao=descricao
        )
        cidade.save()  # Salva a cidade no banco de dados

        # Salvar as imagens associadas à cidade
        for imagem in imagens:
            ImagemCidade.objects.create(cidade=cidade, imagem=imagem)

        messages.success(request, "Cidade e imagens salvas com sucesso!")
        return redirect('blog')

    return render(request, 'blog/add_cidades.html')


def add_hotel(request, city_id):
    city = get_object_or_404(Cidade, id=city_id)
    
    
    if request.method == "POST":
        nome = request.POST.get('hotel_nome').strip()
        endereco = request.POST.get('hotel_endereco').strip()
        descricao = request.POST.get('hotel_descricao').strip()
        telefone = request.POST.get('hotel_telefone').strip()
        estrelas = request.POST.get('hotel_estrelas').strip()
        imagens = request.FILES.getlist('imagens')

        # Criação do objeto Hotel e associação à cidade
        hotel = Hotel(
            nome=nome,
            endereco=endereco,
            descricao=descricao,
            telefone=telefone,
            estrelas=estrelas,
            cidade=city  # Associe o hotel à cidade
        )
        hotel.save()

         # Salvar as imagens associadas ao hotel
        for imagem in imagens:
            ImagemHotel.objects.create(hotel=hotel, imagem=imagem)

        messages.success(request, "Hotel adicionado com sucesso!")
        return redirect('cidade', city_id=city.id)  # Redireciona para a página da cidade

    contexto = {
        'city': city
    }
    return render(request, 'blog/add_hotel.html', contexto)


def add_ponto_turistico(request, city_id):
    city = get_object_or_404(Cidade, id=city_id)
    
    if request.method == "POST":
        nome = request.POST.get('pont_turis_nome', '').strip()
        endereco = request.POST.get('pont_turis_endereco', '').strip()
        nivel = request.POST.get('nivel', '').strip()
        tipo = request.POST.get('tipo', '').strip()
        descricao = request.POST.get('pont_turis_descricao', '').strip()
        horario_funcionamento = request.POST.get('pont_turis_horario_funcionamento', '').strip()
        entrada_gratuita = request.POST.get('pont_turis_entrada_gratuita', '').strip()
        
        # Pega latitude e longitude do form e converte para float
        latitude = request.POST.get('latitude', '').strip()
        longitude = request.POST.get('longitude', '').strip()

        try:
            latitude = float(latitude)
            longitude = float(longitude)
        except ValueError:
            messages.error(request, "Latitude e Longitude inválidas. Por favor, selecione no mapa.")
            return render(request, 'blog/add_ponto_turistico.html', {'city': city})

        ponto = PontoTuristico(
            nome=nome,
            endereco=endereco,
            nivel=nivel,
            tipo=tipo,
            descricao=descricao,
            horario_funcionamento=horario_funcionamento,
            entrada_gratuita=entrada_gratuita,
            cidade=city,
            latitude=latitude,       # campo latitude no modelo
            longitude=longitude      # campo longitude no modelo
        )
        ponto.save()

        imagens = request.FILES.getlist('pont_turis_imagens')
        for imagem in imagens:
            ImagemPontoTuristico.objects.create(ponto_turistico=ponto, imagem=imagem)

        messages.success(request, "Ponto turístico adicionado com sucesso!")
        return redirect('cidade', city_id=city.id)

    return render(request, 'blog/add_ponto_turistico.html', {'city': city})


def edit_ponto_turistico(request, pont_id):
    ponto = get_object_or_404(PontoTuristico, id=pont_id)
    city = ponto.cidade
    
    if request.method == "POST":
        nome = request.POST.get('pont_turis_nome').strip()
        endereco = request.POST.get('pont_turis_endereco').strip()
        nivel = request.POST.get('nivel').strip()
        tipo = request.POST.get('tipo').strip()
        descricao = request.POST.get('pont_turis_descricao').strip()
        horario_funcionamento = request.POST.get('pont_turis_horario_funcionamento').strip()
        entrada_gratuita = request.POST.get('pont_turis_entrada_gratuita').strip()

        # Pega latitude e longitude do form e converte para float
        latitude = request.POST.get('latitude', '').strip()
        longitude = request.POST.get('longitude', '').strip()

        try:
            latitude = float(latitude)
            longitude = float(longitude)
        except ValueError:
            messages.error(request, "Latitude e Longitude inválidas. Por favor, selecione no mapa.")
            return render(request, 'blog/edit_ponto.html', {'ponto': ponto, 'city': city})

        # Atualiza os dados do ponto turístico
        ponto.nome = nome
        ponto.endereco = endereco
        ponto.nivel = nivel
        ponto.tipo = tipo
        ponto.descricao = descricao
        ponto.horario_funcionamento = horario_funcionamento
        ponto.entrada_gratuita = entrada_gratuita
        ponto.latitude = latitude    # Atualiza latitude
        ponto.longitude = longitude  # Atualiza longitude
        ponto.save()

        imagens = request.FILES.getlist('pont_turis_imagens')
        for imagem in imagens:
            ImagemPontoTuristico.objects.create(ponto_turistico=ponto, imagem=imagem)

        messages.success(request, "Ponto turístico atualizado com sucesso!")
        return redirect('cidade', city_id=city.id)

    contexto = {
        'ponto': ponto,
        'city': city
    }
    return render(request, 'blog/edit_ponto.html', contexto)




def add_imagem(request, city_id):
    city = get_object_or_404(Cidade, id=city_id)
    
    if request.method == "POST":
        if 'img' in request.FILES:
            img = request.FILES['img']
            imagem_cidade = ImagemCidade(cidade=city, imagem=img)
            imagem_cidade.save()
            messages.success(request, "Imagem adicionada com sucesso!")
            return redirect('cidade', city_id=city.id)
        else:
            messages.error(request, "Nenhuma imagem foi enviada.")
    
    contexto = {
        'city': city
    }
    return render(request, 'blog/add_imagem.html', contexto)


def add_imagem_slider(request):
    nome = request.POST.get('nome','').strip()

    if request.method == "POST":
        if 'img' in request.FILES:
            img = request.FILES['img']
            imagem_cidade = ImagemSlider(nome=nome, imagem=img)
            imagem_cidade.save()
            messages.success(request, "Imagem adicionada com sucesso!")
            return redirect('blog')  # ou outro nome de rota
        else:
            messages.error(request, "Nenhuma imagem foi enviada.")
    
    return render(request, 'blog/add_slider.html')




def edit_cidade (request, city_id):
    city = get_object_or_404(Cidade, id=city_id)
    if request.method == "POST":
        nome = request.POST.get('nome').strip()
        estado = request.POST.get('estado').strip()
        pais = request.POST.get('pais').strip()
        populacao = request.POST.get('populacao').strip()
        area = request.POST.get('area').strip()
        descricao = request.POST.get('descricao', '').strip()
        imagens = request.FILES.getlist('imagens')

        
     
        city.nome = nome
        city.estado = estado
        city.pais = pais
        city.populacao = populacao
        city.area = area
        city.descricao = descricao
        

        city.save()

         # Salvar as imagens associadas à cidade
        for imagem in imagens:
            ImagemCidade.objects.create(cidade=city, imagem=imagem)

        messages.success(request, "Postagem editada com sucesso!")
        return redirect('blog')
    
    contexto = {
        'city': city
    }
    return render(request, 'blog/edit_cidade.html', contexto)


def slides(request):
    imagens = ImagemSlider.objects.all()

    contexto = {
       'imagens' : imagens
    }

    return render(request, 'blog/slides.html', contexto)

def del_imagem(request, img_id):
    img = get_object_or_404(Cidade, id=img_id)
    if request.method == "POST":
        img.delete()
        messages.success(request, "Imagem deletada com sucesso!")
        return redirect("blog")
    contexto = {
        'img': img
    }
    return render(request, 'blog/add_slider.html', contexto)
    


# def comentarios(request, post_id):
#     postagem = Cidade.objects.get(id=post_id)
#     comentarios = postagem.comentario_set.order_by('-data')
#     contexto = {
#         'postagens' : postagem,
#         'comentarios' : comentarios
#     }
#     return render(request, 'blog/comentarios.html', contexto)