// demo wiring only
const L = window.wenrunLoop; L.navCapsule(); L.sectionSpy(); L.foldables(); L.dial12(); L.reveal();
document.getElementById("themeBtn").addEventListener("click", (e) => {
  const r = document.documentElement, dark = r.dataset.theme !== "dark"; r.dataset.theme = dark ? "dark" : "light"; e.currentTarget.textContent = dark ? "淺色" : "暗色";
});
