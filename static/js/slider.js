document.addEventListener('DOMContentLoaded', function () {
    const swipers = document.querySelectorAll('.mySwiper');
    swipers.forEach(function (swiperElement) {
        new Swiper(swiperElement, {
            slidesPerView: 1.2,
            spaceBetween: 16,
            loop: true,
            speed: 600,
            autoplay: {
                delay: 3000,
                disableOnInteraction: false
            },
            pagination: {
                el: swiperElement.querySelector('.swiper-pagination'),
                clickable: true
            },
            navigation: {
                nextEl: swiperElement.querySelector('.swiper-button-next'),
                prevEl: swiperElement.querySelector('.swiper-button-prev')
            },
            breakpoints: {
                600: { slidesPerView: 2.2 },
                960: { slidesPerView: 3.2 }
            }
        });
    });
});
