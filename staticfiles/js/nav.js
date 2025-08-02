document.querySelector('.scroll-to-sobre').addEventListener('click', function(event) {
    event.preventDefault(); // Impede o comportamento padrão do link
    console.log('Link clicado!'); // Adicione esta linha para verificar se o clique é registrado

    const target = document.querySelector('.titulo-container2');
    if (target) {
        target.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
});