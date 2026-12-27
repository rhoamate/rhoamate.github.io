const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

const tabs = document.querySelector(".tabs");
const activeTab = tabs.querySelector("[aria-current]");
tabs.scrollLeft = activeTab.offsetLeft - tabs.offsetLeft - (tabs.clientWidth - activeTab.clientWidth) / 2;

const stage = document.querySelector(".stage");
const slides = [...stage.children];
const thumbs = [...document.querySelectorAll(".thumbs a")];
let current = 0;

function go(index) {
  const target = (index + slides.length) % slides.length;
  stage.scrollTo({ left: target * stage.clientWidth, behavior: calm ? "auto" : "smooth" });
}

function show(index) {
  current = index;
  thumbs.forEach((thumb, i) => i === index ? thumb.setAttribute("aria-current", "true") : thumb.removeAttribute("aria-current"));
  const strip = thumbs[index].parentElement;
  strip.scrollLeft = thumbs[index].offsetLeft - strip.offsetLeft - (strip.clientWidth - thumbs[index].clientWidth) / 2;
  slides.forEach((slide, i) => {
    const video = slide.querySelector("video");
    if (!video) return;
    if (i === index && !calm) video.play().catch(() => {});
    else video.pause();
  });
}

stage.addEventListener("scroll", () => {
  const index = Math.round(stage.scrollLeft / stage.clientWidth);
  if (index !== current) show(index);
});
stage.addEventListener("keydown", (event) => {
  if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
  event.preventDefault();
  go(current + (event.key === "ArrowLeft" ? -1 : 1));
});
thumbs.forEach((thumb, i) => thumb.addEventListener("click", (event) => {
  event.preventDefault();
  go(i);
}));
document.querySelectorAll("[data-step]").forEach((button) =>
  button.addEventListener("click", () => go(current + Number(button.dataset.step))));
show(0);

const viewer = document.querySelector(".viewer");
document.querySelectorAll(".zoom").forEach((button) => button.addEventListener("click", () => {
  const source = button.querySelector("img");
  const target = viewer.querySelector("img");
  target.src = source.src;
  target.alt = source.alt;
  viewer.showModal();
}));
viewer.addEventListener("click", () => viewer.close());

document.querySelector("[data-download]")?.addEventListener("click", () => {
  document.querySelector(".started").hidden = false;
});
