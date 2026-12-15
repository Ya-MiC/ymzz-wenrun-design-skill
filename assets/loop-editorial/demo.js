// demo wiring only
const L = window.wenrunLoop; L.navCapsule(); L.sectionSpy(); L.foldables(); L.dial12(undefined, document.querySelector('.le-clock-text')); L.reveal();
// language switch on the demo only swaps <html lang>; a real site loads its own strings
L.controls({ onLang: (lang) => { document.documentElement.lang = lang; } });
L.pomodoro();
// footer swatches: colours are set through CSS custom properties (no inline style attributes)
document.querySelectorAll(".le-swatches [data-c]").forEach((el) => el.style.setProperty("--c", "#" + el.dataset.c));
