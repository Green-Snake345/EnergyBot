const themeToggle = document.getElementById('theme-toggle');

if (themeToggle && localStorage.getItem('theme') === 'light') {
  themeToggle.checked = true;
}

if (themeToggle) {
  themeToggle.addEventListener('change', () => {
    localStorage.setItem('theme', themeToggle.checked ? 'light' : 'dark');
  });
}

const searchInput = document.getElementById('command-search');
const cards = document.querySelectorAll('.command-card');
const emptyMessage = document.getElementById('search-empty');

if (searchInput) {
  searchInput.addEventListener('input', () => {
    const query = searchInput.value.trim().toLowerCase();
    let visibleTotal = 0;

    cards.forEach(card => {
      const rows = card.querySelectorAll('.cmd-row');
      let visibleInCard = 0;

      rows.forEach(row => {
        const text = row.textContent.toLowerCase();
        const match = text.includes(query);
        row.style.display = match ? '' : 'none';
        if (match) visibleInCard++;
      });

      card.style.display = visibleInCard > 0 ? '' : 'none';
      visibleTotal += visibleInCard;
    });

    emptyMessage.hidden = visibleTotal > 0;
  });
}

const commandNames = document.querySelectorAll('.cmd-name');
let toast = null;

function showToast() {
  if (!toast) {
    toast = document.createElement('div');
    toast.className = 'copy-toast';
    document.body.appendChild(toast);
  }

  toast.textContent = 'Команда скопирована!';
  toast.classList.add('visible');

  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => toast.classList.remove('visible'), 1500);
}

commandNames.forEach(name => {
  name.addEventListener('click', () => {
    const command = name.textContent;

    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(command).then(showToast);
    } else {
      const temp = document.createElement('textarea');
      temp.value = command;
      document.body.appendChild(temp);
      temp.select();
      document.execCommand('copy');
      document.body.removeChild(temp);
      showToast();
    }
  });
});

const navLinks = document.querySelectorAll('nav a');
const sections = document.querySelectorAll('section[id]');
let activeLink = null;

const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const id = entry.target.id;

      navLinks.forEach(link => {
        const isActive = link.getAttribute('href') === '#' + id;
        link.classList.toggle('active', isActive);
        if (isActive) activeLink = link;
      });
    }
  });
}, {
  rootMargin: '-40% 0px -55% 0px'
});

sections.forEach(section => observer.observe(section));

window.addEventListener('scroll', () => {
  if (window.scrollY < 100 && activeLink) {
    activeLink.classList.remove('active');
    activeLink = null;
  }
}, { passive: true });

const faqItems = document.querySelectorAll('.faq-item');

faqItems.forEach(item => {
  item.querySelector('.faq-question').addEventListener('click', () => {
    const isOpen = item.classList.contains('open');

    faqItems.forEach(other => other.classList.remove('open'));

    if (!isOpen) {
      item.classList.add('open');
    }
  });
});

const burger = document.getElementById('burger');
const nav = document.querySelector('header nav');

if (burger && nav) {
  burger.addEventListener('click', () => {
    const isOpen = nav.classList.toggle('open');
    burger.classList.toggle('open', isOpen);
    burger.setAttribute('aria-expanded', isOpen);
  });
}

navLinks.forEach(link => {
  link.addEventListener('click', () => {
    if (nav) {
      nav.classList.remove('open');
      burger.classList.remove('open');
      burger.setAttribute('aria-expanded', 'false');
    }
  });
});

const toTop = document.getElementById('to-top');

if (toTop) {
  toTop.addEventListener('click', (e) => {
    e.preventDefault();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}
