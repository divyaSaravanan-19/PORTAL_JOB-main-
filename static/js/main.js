// JobConnect – main.js

document.addEventListener('DOMContentLoaded', function () {

  // ── Auto-dismiss alerts after 4 seconds ──
  document.querySelectorAll('.alert').forEach(function (alert) {
    setTimeout(function () {
      alert.style.transition = 'opacity .4s';
      alert.style.opacity = '0';
      setTimeout(function () { alert.remove(); }, 400);
    }, 4000);
  });

  // ── Active nav link highlight ──
  const currentPath = window.location.pathname;
  document.querySelectorAll('.navbar-nav a').forEach(function (link) {
    if (link.getAttribute('href') === currentPath) {
      link.classList.add('active');
    }
  });

  // ── Role selector on register page ──
  const roleOptions = document.querySelectorAll('.role-option');
  roleOptions.forEach(function (opt) {
    opt.addEventListener('click', function () {
      roleOptions.forEach(function (o) { o.classList.remove('selected'); });
      opt.classList.add('selected');
      opt.querySelector('input[type="radio"]').checked = true;
    });
  });

  // ── Skill tag preview on job post form ──
  const skillsInput = document.querySelector('input[name="skills"]');
  if (skillsInput) {
    let previewEl = document.createElement('div');
    previewEl.style.cssText = 'display:flex;flex-wrap:wrap;gap:4px;margin-top:6px;min-height:28px';
    skillsInput.parentNode.appendChild(previewEl);

    function renderSkills() {
      previewEl.innerHTML = '';
      skillsInput.value.split(',').forEach(function (s) {
        const t = s.trim();
        if (t) {
          const chip = document.createElement('span');
          chip.className = 'skill-chip';
          chip.textContent = t;
          previewEl.appendChild(chip);
        }
      });
    }

    skillsInput.addEventListener('input', renderSkills);
    renderSkills();
  }

  // ── File input label update ──
  document.querySelectorAll('input[type="file"]').forEach(function (input) {
    input.addEventListener('change', function () {
      const label = input.previousElementSibling;
      if (input.files.length && label && label.tagName === 'LABEL') {
        label.textContent = '📎 ' + input.files[0].name;
      }
    });
  });

  // ── Confirm on delete buttons ──
  document.querySelectorAll('[data-confirm]').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      if (!confirm(btn.getAttribute('data-confirm'))) {
        e.preventDefault();
      }
    });
  });

});
