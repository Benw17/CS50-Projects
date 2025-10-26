function showSuccess() {
    document.getElementById('success-alert').style.opacity = "1";
    setTimeout(showDanger, 2000)

}

function showDanger() {
    document.getElementById('danger-alert').style.opacity = "1";
    setTimeout(showDangerSecond, 2000)
}


function showDangerSecond() {
    document.getElementById('danger-alert-two').style.opacity ="1";
    document.getElementById('index-footer').style.color = 'lime';
    setTimeout(pageMalfunction, 3000)
}

function pageMalfunction() {
    const titleWelcome = document.getElementById('welcome');
    titleWelcome.innerText = "coWelem ot my sitebew";
    titleWelcome.style.color = 'orange';

    const buttons = document.querySelectorAll('.header-button');
    const colors = ['red', 'pink', 'green', 'yellow'];
    const text = ['RE', 'FRESH', 'QUI', 'CKLY'];

    for (let i = 0; i < colors.length; i++)
    {
        buttons[i].style.color = colors[i];
        buttons[i].innerText = text[i];
    }
    document.getElementById('index-footer').innerText = 'Desigged nd Codded B Bejamin Witeh';
}
