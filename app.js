const toast = document.getElementById('toast');
const sidebar = document.getElementById('sidebar');
const apiBase = window.location.port === '8000' ? 'http://127.0.0.1:8001/api' : '/api';

function showToast(message) {
  toast.textContent = message;
  toast.classList.add('show');
  window.setTimeout(() => toast.classList.remove('show'), 2200);
}

document.getElementById('menuToggle').addEventListener('click', () => sidebar.classList.toggle('open'));

document.querySelectorAll('.nav-item').forEach((item) => {
  item.addEventListener('click', () => {
    document.querySelectorAll('.nav-item').forEach((nav) => nav.classList.remove('active'));
    item.classList.add('active');
    sidebar.classList.remove('open');
    showToast(`${item.textContent.trim()} selected`);
  });
});

document.querySelectorAll('[data-view-target]').forEach((button) => {
  button.addEventListener('click', () => showToast(`Opening ${button.dataset.viewTarget}...`));
});

document.querySelectorAll('.service-tile').forEach((tile) => {
  tile.addEventListener('click', () => showToast(`${tile.dataset.service} service selected`));
});

document.querySelectorAll('.suggestions button').forEach((button) => {
  button.addEventListener('click', () => {
    document.getElementById('assistantInput').value = button.textContent;
    document.getElementById('assistantInput').focus();
  });
});

document.getElementById('assistantSend').addEventListener('click', () => {
  const input = document.getElementById('assistantInput');
  const result = document.getElementById('assistantResult');
  const value = input.value.trim().toLowerCase();
  if (!value) { input.focus(); return; }
  const localRecommendation = value.includes('build') || value.includes('house') ? 'Building Permission' : value.includes('business') ? 'Business Registration' : 'Income Certificate';
  fetch(`${apiBase}/assistant/`, { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({message: input.value}) })
    .then((response) => response.ok ? response.json() : Promise.reject())
    .then((data) => { result.textContent = `Recommended: ${data.recommendation}. View eligibility, documents, official fees and expected processing time.`; result.style.display = 'block'; })
    .catch(() => { result.textContent = `Recommended: ${localRecommendation}. View eligibility, documents, official fees and expected processing time.`; result.style.display = 'block'; });
});

document.getElementById('notificationButton').addEventListener('click', () => showToast('You have 3 open notifications'));
