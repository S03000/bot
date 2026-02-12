window.appState = function () {
  return {
    theme: localStorage.getItem('theme') || 'light',
    init() {
      document.documentElement.setAttribute('data-theme', this.theme);
      this.initAnimations();
      this.initSwiper();
      this.initReadProgress();
      this.bindNewsletter();
      this.bindLikeButtons();
      if ('serviceWorker' in navigator) navigator.serviceWorker.register('/static/js/sw.js');
    },
    toggleTheme() {
      this.theme = this.theme === 'light' ? 'dark' : 'light';
      document.documentElement.setAttribute('data-theme', this.theme);
      localStorage.setItem('theme', this.theme);
    },
    initAnimations() {
      document.querySelectorAll('.reveal').forEach((el) => {
        gsap.to(el, { opacity: 1, y: 0, duration: 0.7, scrollTrigger: el });
      });
    },
    initSwiper() {
      if (document.querySelector('.hero-swiper')) {
        new Swiper('.hero-swiper', { loop: true, autoplay: { delay: 3500 } });
      }
    },
    initReadProgress() {
      const bar = document.getElementById('read-progress');
      if (!bar) return;
      window.addEventListener('scroll', () => {
        const winScroll = document.documentElement.scrollTop;
        const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        bar.style.width = `${(winScroll / height) * 100}%`;
      });
    },
    bindNewsletter() {
      const form = document.getElementById('newsletter-form');
      if (!form) return;
      form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const data = new FormData(form);
        await axios.post('/newsletter/subscribe/', data);
        form.reset();
      });
    },
    bindLikeButtons() {
      document.querySelectorAll('.like-btn').forEach((btn) => {
        btn.addEventListener('click', async () => {
          const slug = btn.dataset.slug;
          const response = await axios.post(`/api/articles/${slug}/like/`).catch(() => null);
          if (response?.data?.likes) btn.querySelector('span').textContent = response.data.likes;
        });
      });
    }
  }
}

document.addEventListener('alpine:init', () => {});
