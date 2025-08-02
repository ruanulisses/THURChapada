let currentSlide = 0;



function showSlide(index) {
    const slides = document.querySelectorAll('.slide');
    const totalSlides = slides.length;

    if (index >= totalSlides) {
        currentSlide = 0;
    } else if (index < 0) {
        currentSlide = totalSlides - 1;
    } else {
        currentSlide = index;
    }

    slides.forEach((slide, i) => {
        slide.classList.toggle('active', i === currentSlide);
    });
}

function changeSlide(direction) {
    showSlide(currentSlide + direction);
}

setInterval(() => {
    changeSlide(1);
}, 5000);

showSlide(currentSlide);

let currentSlide2 = 0;



function showSlide2(index) {
    const slides = document.querySelectorAll('.slide2');
    const totalSlides = slides.length;

    // Certifique-se de que o índice esteja dentro do intervalo
    if (index >= totalSlides) {
        currentSlide2 = 0;
    } else if (index < 0) {
        currentSlide2 = totalSlides - 1;
    } else {
        currentSlide2 = index;
    }

    // Calcula o deslocamento
    const offset = -currentSlide2 * 100;
    document.querySelector('.slides2').style.transform = `translateX(${offset}%)`;
}

// Mudar a imagem ao clicar nos botões
function changeSlide2(direction) {
    showSlide2(currentSlide2 + direction);
}

// Mudar automaticamente as imagens a cada 5 segundos
setInterval(() => {
    changeSlide2(1);
}, 5000);

// Mostrar a primeira imagem ao carregar
showSlide2(currentSlide2);
