import Vue from 'vue';

// Scroll Reveal Directive
const scrollReveal = {
  inserted(el, binding) {
    const options = {
      threshold: 0.1,
      ...binding.value
    };

    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          el.classList.add('reveal-active');
          if (binding.modifiers.once !== false) {
            observer.unobserve(el);
          }
        } else if (!binding.modifiers.once) {
          el.classList.remove('reveal-active');
        }
      });
    }, options);

    el.classList.add('reveal-item');
    // Apply specific animation type based on modifiers
    if (binding.modifiers.slide) el.classList.add('reveal-slide');
    if (binding.modifiers.blur) el.classList.add('reveal-blur');
    if (binding.modifiers.fade) el.classList.add('reveal-fade');
    
    // Support element-by-element delay
    if (binding.value && binding.value.delay) {
      el.style.transitionDelay = `${binding.value.delay}ms`;
    }

    observer.observe(el);
  }
};

// Flashlight Effect Directive
const flashlight = {
  bind(el) {
    el.classList.add('flashlight-card');
    el._flashlightHandler = (e) => {
      const rect = el.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      el.style.setProperty('--x', `${x}px`);
      el.style.setProperty('--y', `${y}px`);
    };
    el.addEventListener('mousemove', el._flashlightHandler);
  },
  unbind(el) {
    el.removeEventListener('mousemove', el._flashlightHandler);
  }
};

Vue.directive('scroll-reveal', scrollReveal);
Vue.directive('flashlight', flashlight);

