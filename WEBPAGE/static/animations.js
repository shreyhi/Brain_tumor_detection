// animations.js
document.addEventListener('DOMContentLoaded', function() {
    window.addEventListener('scroll', function() {
        let scrollPosition = window.pageYOffset;
        let windowHeight = window.innerHeight;
        let elements = document.querySelectorAll('.container, .result-box');

        elements.forEach(function(element) {
            let elementPosition = element.offsetTop;
            let elementHeight = element.offsetHeight;

            if (scrollPosition > elementPosition - windowHeight + elementHeight / 2) {
                element.classList.add('visible');
            }
        });
    });
});