document.addEventListener('DOMContentLoaded', function () {
    const button = document.getElementById('change-bg-btn');
    const colors = ['#f4f4f4', '#cfe8ff', '#d4edda', '#ffe8cc', '#f3d9ff'];
    let index = 0;

    button.addEventListener('click', function () {
        index = (index + 1) % colors.length;
        document.body.style.backgroundColor = colors[index];
    });
});
