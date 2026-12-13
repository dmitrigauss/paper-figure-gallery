(function () {
  'use strict';

  const figures = Array.isArray(window.FIGURES) ? window.FIGURES : [];
  const state = { query: '', topic: '全部' };

  function $(id) {
    return document.getElementById(id);
  }

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function doiUrl(doi) {
    return `https://doi.org/${encodeURIComponent(doi)}`;
  }

  function topics() {
    return ['全部', ...new Set(figures.map(figure => figure.topic))];
  }

  function matches(figure) {
    const query = state.query.trim().toLowerCase();
    const topicMatch = state.topic === '全部' || figure.topic === state.topic;
    if (!topicMatch) return false;
    if (!query) return true;
    const haystack = [
      figure.title,
      figure.topic,
      figure.doi,
      figure.figure_label,
      String(figure.order)
    ].join(' ').toLowerCase();
    return haystack.includes(query);
  }

  function renderStats() {
    $('stat-count').textContent = String(figures.length);
    $('stat-topics').textContent = String(new Set(figures.map(figure => figure.topic)).size);
  }

  function renderFilters() {
    $('topic-filters').innerHTML = topics()
      .map(topic => `
        <button
          class="filter-button ${topic === state.topic ? 'active' : ''}"
          type="button"
          data-topic="${escapeHtml(topic)}">
          ${escapeHtml(topic)}
        </button>`)
      .join('');
  }

  function renderGrid() {
    const visible = figures.filter(matches);
    $('empty-state').hidden = visible.length > 0;
    $('figure-grid').innerHTML = visible
      .map(figure => `
        <article class="figure-card">
          <div class="figure-image-wrap">
            <img src="images/${escapeHtml(figure.local_file)}" alt="${escapeHtml(figure.title)}" loading="lazy">
          </div>
          <div class="figure-body">
            <div class="figure-meta">
              <span class="badge">第 ${figure.order} 张</span>
              <span class="badge">${escapeHtml(figure.figure_label)}</span>
              <span class="badge topic">${escapeHtml(figure.topic)}</span>
            </div>
            <h2 class="figure-title">${escapeHtml(figure.title)}</h2>
            <a class="figure-doi" href="${doiUrl(figure.doi)}" target="_blank" rel="noopener noreferrer">
              DOI: ${escapeHtml(figure.doi)}
            </a>
          </div>
        </article>`)
      .join('');
  }

  function render() {
    renderStats();
    renderFilters();
    renderGrid();
  }

  $('search-input').addEventListener('input', event => {
    state.query = event.target.value;
    renderGrid();
  });

  $('topic-filters').addEventListener('click', event => {
    const button = event.target.closest('[data-topic]');
    if (!button) return;
    state.topic = button.dataset.topic;
    render();
  });

  render();
})();
