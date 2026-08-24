// Dark mode toggle
const darkToggle = document.getElementById('darkToggle');
if (localStorage.theme === 'dark' || (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
    document.documentElement.classList.add('dark');
}
darkToggle?.addEventListener('click', () => {
    document.documentElement.classList.toggle('dark');
    localStorage.theme = document.documentElement.classList.contains('dark') ? 'dark' : 'light';
});

// Mobile menu
const menuToggle = document.getElementById('menuToggle');
const menuClose = document.getElementById('menuClose');
const mobileMenu = document.getElementById('mobileMenu');
const menuOverlay = document.getElementById('menuOverlay');

function openMenu() {
    mobileMenu?.classList.add('open');
    menuOverlay?.classList.remove('opacity-0', 'pointer-events-none');
}
function closeMenu() {
    mobileMenu?.classList.remove('open');
    menuOverlay?.classList.add('opacity-0', 'pointer-events-none');
}
menuToggle?.addEventListener('click', openMenu);
menuClose?.addEventListener('click', closeMenu);
menuOverlay?.addEventListener('click', closeMenu);
document.querySelectorAll('.mobile-nav-link').forEach(link => link.addEventListener('click', closeMenu));

// Scroll reveal
const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) entry.target.classList.add('active');
    });
}, { threshold: 0.1 });
document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));
// Render Lucide icons
lucide.createIcons();

// Publications tabs
document.querySelectorAll('.pub-tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.pub-tab-btn').forEach(b => {
            b.classList.remove('border-lab-500', 'text-lab-600', 'dark:text-lab-400');
            b.classList.add('border-transparent', 'text-slate-500', 'dark:text-slate-400');
        });
        btn.classList.add('border-lab-500', 'text-lab-600', 'dark:text-lab-400');
        btn.classList.remove('border-transparent', 'text-slate-500', 'dark:text-slate-400');

        const target = btn.dataset.pubTab;
        document.querySelectorAll('.pub-panel').forEach(panel => panel.classList.add('hidden'));
        document.getElementById(`pub-panel-${target}`).classList.remove('hidden');
    });
});