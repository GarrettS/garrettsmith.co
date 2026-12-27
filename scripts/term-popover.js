const TERM_SELECTOR = ':is(abbr, dfn)[data-title]';

let termPopover;
let activeTerm = null;
let anchorCount = 0;

function initTermPopover() {
  if (typeof document.body.showPopover !== 'function') return;

  const main = document.querySelector('main');
  termPopover = document.getElementById('term-popover');
  if (!termPopover || !main) return;

  prepareTerms(main);

  main.addEventListener('focusin', termOpenHandler);
  main.addEventListener('focusout', termLeaveHandler);
  termPopover.addEventListener('toggle', termPopoverToggleHandler);

  if (matchMedia('(hover: hover)').matches) {
    main.addEventListener('mouseover', termOpenHandler);
    main.addEventListener('mouseout', termLeaveHandler);
    termPopover.addEventListener('mouseleave', termPopoverMouseleaveHandler);
  } else {
    // A tap does not focus a term on iOS, and pointer events are not subject
    // to the cursor-based clickable rule, so open on pointerup.
    main.addEventListener('pointerup', termOpenHandler);
  }
}

// Move each abbr title to data-title so the browser's own tooltip cannot race
// ours, then make every term focusable so keyboard and touch can open the
// popover. A dfn is authored with data-title because HTML reserves its title
// attribute for the term itself.
function prepareTerms(main) {
  for (const abbr of main.querySelectorAll('abbr[title]')) {
    abbr.dataset.title = abbr.title;
    abbr.removeAttribute('title');
  }
  for (const term of main.querySelectorAll(TERM_SELECTOR)) term.tabIndex = 0;
}

function termOpenHandler({target}) {
  if (!target.matches(TERM_SELECTOR)) return;

  if (target === activeTerm && termPopover.matches(':popover-open')) return;

  showTerm(target);
}

function showTerm(term) {
  // isOpen follows the Popover API state — false through the entire exit
  // fade. isReplacingMidFade catches a new term arriving in that
  // logically-closed, visually-still-fading window.
  const isOpen = termPopover.matches(':popover-open');
  const isReplacingMidFade = !isOpen && term !== activeTerm;

  if (isReplacingMidFade) termPopover.getAnimations().forEach(finishAnimation);
  if (!term.style.anchorName) {
    term.style.anchorName = `--term-anchor-${anchorCount++}`;
  }
  if (activeTerm !== term) undescribeActiveTerm();

  activeTerm = term;
  termPopover.style.positionAnchor = term.style.anchorName;
  termPopover.textContent = term.dataset.title;
  term.setAttribute('aria-describedby', termPopover.id);
  if (!isOpen) termPopover.showPopover();
}

function finishAnimation(animation) {
  animation.finish();
}

function undescribeActiveTerm() {
  activeTerm?.removeAttribute('aria-describedby');
}

function termLeaveHandler({target, relatedTarget}) {
  if (target !== activeTerm || relatedTarget === termPopover) return;

  closeTermPopover();
}

function closeTermPopover() {
  undescribeActiveTerm();
  termPopover.hidePopover();
}

// An outside tap or Escape closes the popover without firing termLeaveHandler,
// so clear the description on any close.
function termPopoverToggleHandler({newState}) {
  if (newState === 'closed') undescribeActiveTerm();
}

function termPopoverMouseleaveHandler({relatedTarget}) {
  if (relatedTarget === activeTerm) return;

  closeTermPopover();
}

initTermPopover();
