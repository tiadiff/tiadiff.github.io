// Runs only in the frame of another page, at #embed: embed.css has already left just the tool.
(() => {
  'use strict';
  if (window.parent === window || location.hash !== '#embed') return;
  // The guides open in their own tab, not in the small space of the tool.
  for (const link of document.links) link.target = '_blank';
  // The page outside cannot measure this one. It gets the height and nothing else.
  new ResizeObserver(() => {
    window.parent.postMessage({ height: document.body.offsetHeight }, '*');
  }).observe(document.body);
})();
