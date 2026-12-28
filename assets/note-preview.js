const preview = document.createElement("div");
preview.id = "note-preview";
preview.setAttribute("role", "tooltip");
preview.hidden = true;
document.body.append(preview);

let activeLink;
function hidePreview() {
  activeLink?.removeAttribute("aria-describedby");
  activeLink = null;
  preview.hidden = true;
}

function showPreview(event) {
  hidePreview();
  activeLink = event.currentTarget;
  activeLink.setAttribute("aria-describedby", preview.id);
  preview.textContent = activeLink.dataset.preview;
  preview.hidden = false;
  const anchor = activeLink.getBoundingClientRect();
  const above = anchor.top - preview.offsetHeight - 8;
  const below = anchor.bottom + 8;
  const top = below + preview.offsetHeight <= innerHeight ? below : above;
  preview.style.top = Math.max(8, top) + "px";
  preview.style.left = Math.max(8, Math.min(anchor.left, innerWidth - preview.offsetWidth - 8)) + "px";
}

for (const link of document.querySelectorAll(".article-content a[data-preview]")) {
  if (!link.dataset.preview) continue;
  link.addEventListener("pointerenter", showPreview);
  link.addEventListener("pointerleave", hidePreview);
  link.addEventListener("focus", showPreview);
  link.addEventListener("blur", hidePreview);
}
window.addEventListener("scroll", hidePreview, true);
window.addEventListener("resize", hidePreview);
document.addEventListener("keydown", event => {
  if (event.key === "Escape") hidePreview();
});
