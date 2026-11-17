/* ============ DESTINATION DATA ============ */
const DESTINATIONS = [
    { name: "Lake Malawi (Cape Maclear)", features: [2, 5, 1, 2, 3], region: "Southern", desc: "Crystal-clear waters, snorkeling, and relaxed beach lodges." },
    { name: "Liwonde National Park", features: [5, 1, 1, 1, 4], region: "Southern", desc: "Elephants, hippos, and boat safaris on the Shire River." },
    { name: "Mount Mulanje", features: [1, 1, 5, 2, 5], region: "Southern", desc: "Malawi's highest peak, hiking trails, and tea plantations." },
    { name: "Zomba Plateau", features: [2, 2, 4, 3, 4], region: "Southern", desc: "Forest walks, waterfalls, and panoramic views." },
    { name: "Majete Wildlife Reserve", features: [5, 1, 2, 1, 4], region: "Southern", desc: "Big Five game viewing in a restored wilderness." },
    { name: "Nyika National Park", features: [4, 1, 5, 2, 5], region: "Northern", desc: "Rolling grasslands, orchids, and mountain biking." },
    { name: "Likoma Island", features: [1, 5, 1, 4, 2], region: "Northern", desc: "Secluded beaches and the historic St. Peter's Cathedral." },
    { name: "Nkhata Bay", features: [1, 5, 2, 3, 3], region: "Northern", desc: "Lakeside village with diving, kayaking, and local culture." },
    { name: "Vwaza Marsh Reserve", features: [4, 2, 1, 1, 3], region: "Northern", desc: "Remote marshland with large elephant herds." },
    { name: "Dedza Pottery & Chongoni", features: [1, 1, 3, 5, 2], region: "Central", desc: "UNESCO rock art, pottery workshops, and craft markets." },
    { name: "Kasungu National Park", features: [4, 1, 2, 1, 3], region: "Central", desc: "Miombo woodland, birding, and walking safaris." },
    { name: "Nkhotakota Wildlife Reserve", features: [4, 2, 3, 1, 4], region: "Central", desc: "Rugged terrain and the historic slave trade route." },
    { name: "Mumbo Island", features: [1, 5, 1, 2, 3], region: "Southern", desc: "Eco-friendly island camp perfect for kayaking and snorkeling." }
  ];
  
  const DIMENSIONS = ["Wildlife", "Lake & Beach", "Mountains", "Culture", "Adventure"];
  
  /* ============ COSINE SIMILARITY ============ */
  function cosineSimilarity(vecA, vecB) {
    let dotProduct = 0;
    let magA = 0;
    let magB = 0;
  
    for (let i = 0; i < vecA.length; i++) {
      dotProduct += vecA[i] * vecB[i];
      magA += vecA[i] * vecA[i];
      magB += vecB[i] * vecB[i];
    }
  
    magA = Math.sqrt(magA);
    magB = Math.sqrt(magB);
  
    if (magA === 0 || magB === 0) return 0;
    return dotProduct / (magA * magB);
  }
  
  /* ============ DOM ELEMENTS ============ */
  const sliders = document.querySelectorAll('input[type="range"]');
  const resultsContainer = document.getElementById('results');
  const surpriseBtn = document.getElementById('surpriseBtn');
  const resetBtn = document.getElementById('resetBtn');
  
  /* ============ UPDATE SLIDER OUTPUT ============ */
  sliders.forEach(slider => {
    const output = slider.parentElement.querySelector('output');
    slider.addEventListener('input', (e) => {
      output.textContent = e.target.value;
      getRecommendations();
    });
  });
  
  /* ============ GET RECOMMENDATIONS ============ */
  function getRecommendations() {
    // 1. Get user vector from sliders
    const userVector = Array.from(sliders).map(s => parseInt(s.value));
  
    // 2. Calculate similarity for each destination
    const scoredDestinations = DESTINATIONS.map(dest => {
      const score = cosineSimilarity(userVector, dest.features);
      return { ...dest, score: score };
    });
  
    // 3. Sort by highest score
    scoredDestinations.sort((a, b) => b.score - a.score);
  
    // 4. Render top 5 results
    renderResults(scoredDestinations.slice(0, 5));
  }
  
  /* ============ RENDER RESULTS ============ */
  function renderResults(destinations) {
    resultsContainer.innerHTML = '';
  
    destinations.forEach((dest, index) => {
      const percentage = Math.round(dest.score * 100);
      
      // Create tags for features with score > 2
      const tags = dest.features
        .map((val, i) => val >= 3 ? DIMENSIONS[i] : null)
        .filter(t => t !== null)
        .map(t => `<span class="result-item__tag">${t}</span>`)
        .join('');
  
      const item = document.createElement('div');
      item.className = 'result-item';
      item.innerHTML = `
        <div class="result-item__header">
          <span class="result-item__title">${index + 1}. ${dest.name}</span>
          <span class="result-item__score">${percentage}% match</span>
        </div>
        <div class="result-item__bar">
          <div class="result-item__bar-fill" style="width: ${percentage}%"></div>
        </div>
        <p style="font-size: 0.9rem; margin-bottom: 0.8rem; color: var(--text-muted);">
          ${dest.desc} <br><small>📍 ${dest.region} Malawi</small>
        </p>
        <div class="result-item__meta">${tags}</div>
      `;
      resultsContainer.appendChild(item);
    });
  }
  
  /* ============ BUTTON ACTIONS ============ */
  surpriseBtn.addEventListener('click', () => {
    sliders.forEach(slider => {
      const randomVal = Math.floor(Math.random() * 6);
      slider.value = randomVal;
      slider.parentElement.querySelector('output').textContent = randomVal;
    });
    getRecommendations();
  });
  
  resetBtn.addEventListener('click', () => {
    sliders.forEach(slider => {
      slider.value = 3;
      slider.parentElement.querySelector('output').textContent = 3;
    });
    getRecommendations();
  });
  
  /* ============ INITIAL LOAD ============ */
  getRecommendations();
  
  /* ============ NAVIGATION & UI ============ */
  document.getElementById('year').textContent = new Date().getFullYear();
  
  // Scroll reveal animation
  const revealElements = document.querySelectorAll('.reveal');
  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('active');
      }
    });
  }, { threshold: 0.1 });
  
  revealElements.forEach(el => revealObserver.observe(el));
  
  // Mobile menu toggle
  const navToggle = document.getElementById('navToggle');
  const navLinks = document.getElementById('navLinks');
  navToggle.addEventListener('click', () => {
    navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
    if (navLinks.style.display === 'flex') {
      navLinks.style.flexDirection = 'column';
      navLinks.style.position = 'absolute';
      navLinks.style.top = '70px';
      navLinks.style.left = '0';
      navLinks.style.width = '100%';
      navLinks.style.background = 'var(--bg-dark)';
      navLinks.style.padding = '1rem';
      navLinks.style.borderBottom = '1px solid var(--border)';
    }
  });