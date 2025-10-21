document.addEventListener("DOMContentLoaded", () => {
  console.log("app.js loaded");

  const prefixEl  = document.getElementById("prefix");
  const resultsEl = document.getElementById("results");
  const learnBtn  = document.getElementById("learnBtn");

  async function fetchSuggestions(prefix, k = 5) {
    const url = /api/suggest?prefix=${encodeURIComponent(prefix)}&k=${k};
    const res = await fetch(url);
    return res.ok ? res.json() : [];
  }

  async function learnWord(word, weight = 5) {
    await fetch("/api/learn", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ word, weight })
    });
  }

  function render(list) {
    resultsEl.innerHTML = "";
    list.forEach(({word, freq}) => {
      const li = document.createElement("li");
      li.textContent = ${word} (freq=${freq});
      li.addEventListener("click", async () => {
        await learnWord(word);
        const data = await fetchSuggestions(prefixEl.value);
        render(data);
      });
      resultsEl.appendChild(li);
    });
  }

  prefixEl.addEventListener("input", async (e) => {
    const val = e.target.value.trim();
    if (!val) return resultsEl.innerHTML = "";
    const data = await fetchSuggestions(val);
    render(data);
  });

  learnBtn.addEventListener("click", async () => {
    const word = prefixEl.value.trim();
    if (!word) return;
    await learnWord(word);
    const data = await fetchSuggestions(prefixEl.value);
    render(data);
  });
});