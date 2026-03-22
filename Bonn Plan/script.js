function switchTab(tab) {
  document.querySelectorAll('.content-section').forEach(s => s.classList.remove('active'));
  document.querySelectorAll('.hero-tab').forEach(t => t.classList.remove('active'));
  document.getElementById('tab-' + tab).classList.add('active');
  const tabs = document.querySelectorAll('.hero-tab');
  const idx = tab === 'institutes' ? 0 : 1;
  if (tabs[idx]) tabs[idx].classList.add('active');
  window.scrollTo({ top: 0, behavior: 'smooth' });
  setTimeout(updateScrollSpy, 400);
}

function scrollToAnchor(id) {
  // Make sure institutes tab is active
  if (!document.getElementById('tab-institutes').classList.contains('active')) {
    document.querySelectorAll('.content-section').forEach(s => s.classList.remove('active'));
    document.querySelectorAll('.hero-tab').forEach(t => t.classList.remove('active'));
    document.getElementById('tab-institutes').classList.add('active');
    document.querySelector('.hero-tab').classList.add('active');
  }
  setTimeout(() => {
    const el = document.getElementById(id);
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    setTimeout(updateScrollSpy, 350);
    setTimeout(updateScrollSpy, 800);
  }, 100);
  return false;
}

function switchAndScroll(id) {
  document.querySelectorAll('.content-section').forEach(s => s.classList.remove('active'));
  document.querySelectorAll('.hero-tab').forEach(t => t.classList.remove('active'));
  document.getElementById('tab-modules').classList.add('active');
  const tabs = document.querySelectorAll('.hero-tab');
  tabs[1].classList.add('active');
  setTimeout(() => {
    const el = document.getElementById(id);
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    setTimeout(updateScrollSpy, 350);
    setTimeout(updateScrollSpy, 800);
  }, 100);
  return false;
}

function getInstituteSectionIds() {
  return [...document.querySelectorAll('#tab-institutes .rg-card[id]')].map((el) => el.id);
}

function getModuleSectionIds() {
  const ids = [...document.querySelectorAll('#tab-modules .topic-card[id]')].map((el) => el.id);
  if (document.getElementById('cross') && !ids.includes('cross')) ids.push('cross');
  return ids;
}

function updateScrollSpy() {
  const institutesOn = document.getElementById('tab-institutes').classList.contains('active');
  const ids = institutesOn ? getInstituteSectionIds() : getModuleSectionIds();
  const markerY = 168;
  let currentId = null;
  for (let i = ids.length - 1; i >= 0; i--) {
    const el = document.getElementById(ids[i]);
    if (!el) continue;
    if (el.getBoundingClientRect().top <= markerY) {
      currentId = ids[i];
      break;
    }
  }
  document.querySelectorAll('.nav-item').forEach((a) => {
    a.classList.toggle('active', a.dataset.navTarget === currentId);
  });
}

let scrollSpyQueued = false;
function queueScrollSpy() {
  if (scrollSpyQueued) return;
  scrollSpyQueued = true;
  requestAnimationFrame(() => {
    scrollSpyQueued = false;
    updateScrollSpy();
  });
}

document.addEventListener('DOMContentLoaded', () => {
  updateScrollSpy();
  window.addEventListener('scroll', queueScrollSpy, { passive: true });
  window.addEventListener('resize', queueScrollSpy);
});
