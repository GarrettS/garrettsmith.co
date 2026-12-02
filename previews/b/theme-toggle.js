const STORAGE_KEY = "theme";
const themeToggle = document.getElementById("theme-toggle");

function resolvedTheme() {
  const chosenTheme = document.documentElement.dataset.theme;
  if (chosenTheme === "light" || chosenTheme === "dark") return chosenTheme;

  return matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function labelForTarget(currentTheme) {
  return currentTheme === "dark" ? "Switch to light mode" : "Switch to dark mode";
}

function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  themeToggle.ariaLabel = labelForTarget(theme);

  try {
    localStorage.setItem(STORAGE_KEY, theme);
  } catch (storageWriteError) {
    // Background enhancement: the theme still applies for this visit. Only the
    // saved choice is lost, so the next load falls back to prefers-color-scheme.
  }
}

function themeToggleClickHandler() {
  applyTheme(resolvedTheme() === "dark" ? "light" : "dark");
}

function initThemeToggle() {
  if (!themeToggle) return;

  themeToggle.ariaLabel = labelForTarget(resolvedTheme());
  themeToggle.addEventListener("click", themeToggleClickHandler);
}

initThemeToggle();
