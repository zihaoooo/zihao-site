// Shared by every site page: mark the current page in the nav, play videos while they are on screen
document.addEventListener('DOMContentLoaded', () => {
  const path = location.pathname.replace(/index\.html$/, '');
  document.querySelectorAll('.site-nav-link, .site-nav-sublink').forEach(link => {
    const href = link.getAttribute('href');
    if (href === '/' ? path === '/' : path.startsWith(href)) link.classList.add('active');
    if (href === path) link.setAttribute('aria-current', 'page');
  });

  const videos = document.querySelectorAll('video[data-autoplay]');
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    videos.forEach(v => { v.controls = true; });
    return;
  }
  const onScreen = new IntersectionObserver(entries => entries.forEach(en => {
    if (en.isIntersecting) en.target.play().catch(() => {});   // the browser may refuse autoplay
    else en.target.pause();
  }), { rootMargin: '200px 0px' });
  videos.forEach(v => onScreen.observe(v));
});
