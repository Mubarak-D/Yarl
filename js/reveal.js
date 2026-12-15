// Runs in the head: pagereveal fires before deferred scripts load.
// The next page opens as a circle from wherever the link was tapped.
addEventListener("pagereveal", (e) => {
  let at = null;
  try {
    at = sessionStorage.getItem("yarl-tap");
    sessionStorage.removeItem("yarl-tap");
  } catch {
    // storage off: open from the centre instead
  }
  if (!e.viewTransition) return;
  // Chrome cancels the transition when back/forward restores a cached page; that rejection is expected
  e.viewTransition.ready.catch(() => {});
  e.viewTransition.finished.catch(() => {});
  e.viewTransition.updateCallbackDone.catch(() => {});
  if (!at) return;
  const [x, y] = at.split(",");
  document.documentElement.style.setProperty("--vx", x + "px");
  document.documentElement.style.setProperty("--vy", y + "px");
});
