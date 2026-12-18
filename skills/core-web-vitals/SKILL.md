---
name: core-web-vitals
description: Measure and improve Core Web Vitals (LCP, INP and CLS) using field data first and lab tools to debug, then fix the cause in code. Use for page speed work, PageSpeed Insights or Lighthouse results, slow pages and layout shift problems.
---

# Core Web Vitals

| Metric | Measures | Good | Poor |
| --- | --- | --- | --- |
| LCP, Largest Contentful Paint | Loading of the main content | 2.5 s or less | over 4 s |
| INP, Interaction to Next Paint | Responsiveness to input | 200 ms or less | over 500 ms |
| CLS, Cumulative Layout Shift | Visual stability | 0.1 or less | over 0.25 |

A page passes when the 75th percentile of real page loads is good, measured separately for mobile and desktop. INP replaced First Input Delay in 2024.

## Workflow

1. **Get field data first.** Use the Search Console Core Web Vitals report, PageSpeed Insights (which shows Chrome UX Report data when there is enough traffic) or the site's own real-user monitoring. If no field data exists, say so and use lab data as a labelled proxy.
2. **Find the failing metric and template.** Group URLs by page template; fixes usually belong to a template, not one URL.
3. **Diagnose with lab tools.** Lighthouse, Chrome DevTools Performance panel, or WebPageTest. Note the device and network settings so before and after runs are comparable.
4. **Fix the cause.**
   - **LCP:** find the LCP element. Never lazy-load it. Add `fetchpriority="high"` to the likely LCP image (one or two images at most). Make it discoverable in the initial HTML, preload late-discovered fonts or images, serve compressed responsive images in AVIF or WebP, reduce render-blocking CSS and JavaScript, and improve server response time with caching or a CDN.
   - **INP:** find slow interactions and long main-thread tasks. Break long tasks up and yield to the main thread, ship less JavaScript, defer third-party scripts, avoid forced layouts in event handlers, and keep the DOM small.
   - **CLS:** give images, video, iframes and ad slots `width` and `height` or `aspect-ratio`. Reserve space for banners and embeds. Do not insert content above content the user is reading. Load fonts with `font-display` and a size-matched fallback. Animate `transform` and `opacity`, not layout properties.
5. **Verify.** Re-run the same lab test, then watch field data. Field reports lag behind deployments, so check again after several weeks.

## Output

- Field and lab results with source, date, device and URL or template
- Root cause per failing metric, with the evidence that points to it
- Fixes ordered by expected impact and effort, with the files to change
- How to verify each fix

Good Core Web Vitals help user experience; do not promise ranking gains from them.

## References

- [Web Vitals](https://web.dev/articles/vitals)
- [Core Web Vitals in Google Search](https://developers.google.com/search/docs/appearance/core-web-vitals)
- [Optimize LCP](https://web.dev/articles/optimize-lcp)
- [Interaction to Next Paint](https://web.dev/articles/inp)
- [Cumulative Layout Shift](https://web.dev/articles/cls)
- [Fetch Priority](https://web.dev/articles/fetch-priority)
