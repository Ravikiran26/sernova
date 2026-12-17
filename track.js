// Click tracking for Call and WhatsApp buttons.
// Sends the same event to GA4 (gtag), GTM (dataLayer), Microsoft Clarity and the Meta Pixel (when present).
// Events: call_click, whatsapp_click. Added to every page by scripts/build.mjs.
// Also reports each click as a Google Ads conversion (account Srenova Nallagandla).
;(function () {
  var ADS_ID = 'AW-18419923544'
  var ADS_LABELS = {
    call_click: 'ry4ACMWa3s4dENj0ps9E', // "Website - Call click"
    whatsapp_click: 'l0_dCMKa3s4dENj0ps9E', // "Website - WhatsApp click"
  }

  // Load the Google Ads tag on every page (alongside GA4) so ad clicks are remembered until the visitor converts.
  try {
    if (typeof window.gtag === 'function') window.gtag('config', ADS_ID)
  } catch (err) {}

  function where(a) {
    if (a.matches('a.wa')) return 'floating_button'
    var box = a.closest('.topbar, header, nav, footer, .float, [class*="float"], [class*="sticky"], section')
    if (!box) return 'page'
    if (box.matches('.topbar')) return 'topbar'
    if (box.matches('header, nav')) return 'header'
    if (box.matches('footer')) return 'footer'
    if (box.matches('.float, [class*="float"], [class*="sticky"]')) return 'floating_button'
    return box.id || (box.className && String(box.className).split(' ').filter(Boolean).slice(0, 2).join('.')) || 'section'
  }

  document.addEventListener(
    'click',
    function (e) {
      var a = e.target.closest && e.target.closest('a[href]')
      if (!a) return
      var href = a.getAttribute('href') || ''
      var name = /^tel:/i.test(href)
        ? 'call_click'
        : /wa\.me\/|api\.whatsapp\.com|whatsapp:\/\//i.test(href)
          ? 'whatsapp_click'
          : null
      if (!name) return

      var params = {
        link_url: href.split('?')[0],
        link_text: (a.getAttribute('aria-label') || a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 80),
        button_location: where(a),
        page_path: location.pathname,
      }

      try {
        if (typeof window.gtag === 'function') {
          window.gtag('event', name, params)
          window.gtag('event', 'conversion', {send_to: ADS_ID + '/' + ADS_LABELS[name]})
        }
      } catch (err) {}
      try {
        window.dataLayer = window.dataLayer || []
        window.dataLayer.push(Object.assign({event: name}, params))
      } catch (err) {}
      try {
        if (typeof window.clarity === 'function') {
          window.clarity('event', name)
          window.clarity('set', 'contact_method', name === 'call_click' ? 'call' : 'whatsapp')
        }
      } catch (err) {}
      try {
        if (typeof window.fbq === 'function') window.fbq('track', 'Contact', {content_name: name, content_category: params.button_location})
      } catch (err) {}
    },
    true,
  )
})()
