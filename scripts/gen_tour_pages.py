import os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEAD_CSS = r"""
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    :root {
      --navy:   #1A3A6B; --blue: #2563EB; --green: #16A34A; --dark: #0F172A;
      --surface:#F8FAFC; --white: #FFFFFF; --muted: #64748B; --border: #E2E8F0;
      --font-display: 'Bebas Neue', sans-serif; --font-heading: 'Barlow', sans-serif; --font-body: 'DM Sans', sans-serif;
      --radius: 4px; --transition: 250ms ease; --max-w: 1200px;
    }
    html { scroll-behavior: smooth; }
    body { font-family: var(--font-body); color: var(--dark); background: var(--white); overflow-x: hidden; line-height: 1.6; }
    img { display: block; max-width: 100%; }
    a { text-decoration: none; color: inherit; }
    button { cursor: pointer; border: none; background: none; font-family: var(--font-body); }

    #loader { position: fixed; inset: 0; background: var(--navy); display: flex; flex-direction: column; align-items: center; justify-content: center; z-index: 9999; transition: opacity 0.5s ease, visibility 0.5s ease; }
    #loader.hidden { opacity: 0; visibility: hidden; }
    .loader-logo { width: 80px; margin-bottom: 48px; opacity: 0; animation: fadeIn 0.6s ease 0.2s forwards; }
    .loader-track { width: 280px; height: 60px; position: relative; margin-bottom: 24px; }
    .loader-road { position: absolute; bottom: 8px; left: 0; right: 0; height: 2px; background: rgba(255,255,255,0.2); border-radius: 1px; }
    .loader-bike { position: absolute; bottom: 10px; left: -60px; animation: rideAcross 1.8s cubic-bezier(0.4,0,0.6,1) infinite; }
    @media (prefers-reduced-motion: reduce) { .loader-bike { animation: none; left: 110px; } .loader-logo { animation: none; opacity: 1; } }
    @keyframes rideAcross { 0% { left: -60px; } 100% { left: 310px; } }
    @keyframes fadeIn { to { opacity: 1; } }
    .loader-text { font-family: var(--font-display); font-size: 22px; letter-spacing: 4px; color: rgba(255,255,255,0.7); opacity: 0; animation: fadeIn 0.6s ease 0.5s forwards; }

    #navbar { position: fixed; top: 0; left: 0; right: 0; z-index: 50; padding: 16px; transition: background var(--transition), backdrop-filter var(--transition), box-shadow var(--transition); }
    #navbar.scrolled { background: rgba(15,23,42,0.92); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); box-shadow: 0 1px 0 rgba(255,255,255,0.06); }
    .nav-inner { max-width: var(--max-w); margin: 0 auto; display: flex; align-items: center; justify-content: space-between; gap: 16px; }
    .nav-logo { display: flex; align-items: center; gap: 10px; }
    .nav-logo img { height: 44px; width: auto; }
    .nav-logo-name { font-family: var(--font-display); font-size: 22px; color: var(--white); letter-spacing: 1px; line-height: 1; display: flex; align-items: flex-end; gap: 5px; }
    .nav-logo-bike-stack { display: flex; flex-direction: column; align-items: center; gap: 2px; }
    .nav-logo-bike-stack svg { width: 18px; height: 18px; opacity: 0.9; }
    .nav-links { display: none; list-style: none; gap: 32px; }
    .nav-links a { font-family: var(--font-heading); font-weight: 600; font-size: 14px; letter-spacing: 0.5px; color: var(--white); opacity: 0.85; transition: opacity var(--transition); }
    .nav-links a:hover { opacity: 1; }
    .nav-links a.active { opacity: 1; color: var(--green); }
    .nav-right { display: flex; align-items: center; gap: 12px; }
    .nav-social { display: none; align-items: center; gap: 8px; }
    .nav-social a { display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; border-radius: 50%; color: var(--white); opacity: 0.75; transition: opacity var(--transition), background var(--transition); }
    .nav-social a:hover { opacity: 1; background: rgba(255,255,255,0.1); }
    .btn-book { display: flex; align-items: center; justify-content: center; gap: 8px; background: var(--green); color: var(--white); font-family: var(--font-heading); font-weight: 700; font-size: 13px; letter-spacing: 0.5px; padding: 0 20px; height: 40px; border-radius: var(--radius); transition: background var(--transition); white-space: nowrap; cursor: pointer; }
    .btn-book:hover { background: #15803D; }
    .lang-dropdown { position: relative; display: none; }
    .mobile-lang-toggle { display: flex; align-items: center; justify-content: center; gap: 6px; background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12); border-radius: var(--radius); color: var(--white); font-family: var(--font-heading); font-size: 14px; font-weight: 600; letter-spacing: 0.5px; padding: 12px 32px; cursor: pointer; transition: background var(--transition); }
    .mobile-lang-toggle:hover { background: rgba(255,255,255,0.1); }
    .lang-current { display: flex; align-items: center; gap: 5px; background: none; border: 1px solid rgba(255,255,255,0.25); border-radius: var(--radius); padding: 5px 10px; cursor: pointer; font-family: var(--font-heading); font-size: 12px; font-weight: 700; color: var(--white); letter-spacing: 0.5px; transition: border-color var(--transition); }
    .lang-current:hover { border-color: rgba(255,255,255,0.6); }
    .lang-chevron { transition: transform var(--transition); flex-shrink: 0; }
    .lang-dropdown.open .lang-chevron { transform: rotate(180deg); }
    .lang-menu { display: none; position: absolute; top: calc(100% + 6px); right: 0; background: #1a1a1a; border: 1px solid rgba(255,255,255,0.15); border-radius: var(--radius); overflow: hidden; min-width: 100%; }
    .lang-dropdown.open .lang-menu { display: block; }
    .lang-menu-item { display: block; width: 100%; padding: 7px 14px; background: none; border: none; font-family: var(--font-heading); font-size: 12px; font-weight: 700; color: rgba(255,255,255,0.6); letter-spacing: 0.5px; cursor: pointer; text-align: center; transition: color var(--transition), background var(--transition); }
    .lang-menu-item:hover { color: var(--white); background: rgba(255,255,255,0.05); }
    .hamburger { display: flex; flex-direction: column; gap: 5px; padding: 8px; cursor: pointer; min-width: 44px; min-height: 44px; align-items: center; justify-content: center; }
    .hamburger span { display: block; width: 22px; height: 2px; background: var(--white); border-radius: 1px; transition: transform var(--transition), opacity var(--transition); }
    .hamburger.open span:nth-child(1) { transform: translateY(7px) rotate(45deg); }
    .hamburger.open span:nth-child(2) { opacity: 0; }
    .hamburger.open span:nth-child(3) { transform: translateY(-7px) rotate(-45deg); }
    #mobile-menu { display: none; position: fixed; inset: 0; background: var(--dark); z-index: 49; flex-direction: column; align-items: center; justify-content: center; gap: 8px; }
    #mobile-menu.open { display: flex; }
    .mobile-links { list-style: none; display: flex; flex-direction: column; align-items: center; gap: 8px; margin-bottom: 40px; }
    .mobile-links a { font-family: var(--font-display); font-size: 40px; letter-spacing: 2px; color: var(--white); opacity: 0.85; transition: opacity var(--transition), color var(--transition); }
    .mobile-links a:hover, .mobile-links a.active { opacity: 1; color: var(--green); }
    .mobile-socials { display: flex; gap: 16px; margin-top: 16px; }
    .mobile-socials a { display: flex; align-items: center; justify-content: center; width: 48px; height: 48px; border: 1px solid rgba(255,255,255,0.2); border-radius: 50%; color: var(--white); opacity: 0.75; transition: opacity var(--transition), border-color var(--transition); }
    .mobile-socials a:hover { opacity: 1; border-color: var(--green); }
    #mobile-menu { padding: 88px 16px 32px; overflow-y: auto; justify-content: safe center; }
    .mobile-links a { display: block; text-align: center; font-size: clamp(28px, 9vw, 40px); line-height: 1.2; }
    @media (min-width: 1024px) { .nav-links { display: flex; gap: 20px; } .nav-links a { white-space: nowrap; } .hamburger { display: none; } .lang-dropdown { display: block; } .mobile-lang-toggle { display: none; } }
    @media (min-width: 1280px) { .nav-social { display: flex; } .nav-links { gap: 32px; } }
    /* Small phones: keep logo, Book Now and menu button on one line */
    .footer-socials { flex-wrap: wrap; }
    @media (max-width: 400px) {
      #navbar { padding-left: 12px; padding-right: 12px; }
      #navbar .nav-inner { gap: 8px; }
      #navbar .nav-logo { gap: 6px; flex-shrink: 0; }
      #navbar .nav-logo img { height: 36px; }
      #navbar .nav-logo-name { font-size: 18px; }
      #navbar .nav-logo-bike-stack img { width: 16px; }
      #navbar .nav-right { gap: 6px; }
      #navbar .btn-book { height: 36px; padding: 0 12px; gap: 6px; font-size: 12px; }
      #navbar .hamburger { min-width: 40px; padding: 6px; }
    }
    @media (max-width: 359px) { #navbar .btn-book svg { display: none; } }
    @media (max-width: 400px) { html[lang="ru"] #navbar .btn-book { padding: 0 10px; font-size: 11px; } }

    section { padding: 80px 16px; }
    .container { max-width: var(--max-w); margin: 0 auto; }
    .section-label { font-family: var(--font-heading); font-size: 12px; font-weight: 600; letter-spacing: 3px; text-transform: uppercase; color: var(--green); margin-bottom: 12px; display: flex; align-items: center; gap: 8px; }
    .section-label::before { content: ''; display: block; width: 20px; height: 2px; background: var(--green); }
    .section-title { font-family: var(--font-display); font-size: clamp(32px, 5vw, 48px); line-height: 1; color: var(--dark); margin-bottom: 16px; }
    .btn-primary { display: inline-flex; align-items: center; gap: 8px; background: var(--green); color: var(--white); font-family: var(--font-heading); font-weight: 700; font-size: 15px; padding: 14px 28px; border-radius: var(--radius); min-height: 52px; cursor: pointer; transition: background var(--transition), transform var(--transition); }
    .btn-primary:hover { background: #15803D; transform: translateY(-1px); }

    #page-header { padding: 0; min-height: 70vh; display: flex; align-items: flex-end; position: relative; overflow: hidden; background: linear-gradient(160deg, #07111f 0%, #0F172A 45%, #091a0d 100%); }
    .page-header-bg { position: absolute; inset: 0; background-size: cover; background-position: center 45%; z-index: 0; }
    .page-header-overlay { position: absolute; inset: 0; background: linear-gradient(to top, rgba(7,17,31,0.96) 0%, rgba(7,17,31,0.72) 42%, rgba(9,26,13,0.3) 100%); z-index: 1; }
    .page-header-inner { max-width: var(--max-w); margin: 0 auto; position: relative; z-index: 2; padding: 150px 16px 56px; }
    .page-header-breadcrumb { font-family: var(--font-heading); font-size: 12px; font-weight: 600; letter-spacing: 1px; color: rgba(255,255,255,0.5); margin-bottom: 18px; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
    .page-header-breadcrumb a { color: rgba(255,255,255,0.75); transition: color var(--transition); }
    .page-header-breadcrumb a:hover { color: var(--green); }
    .page-header-meta { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }
    .tour-badge { display: inline-flex; align-items: center; font-family: var(--font-heading); font-size: 11px; font-weight: 700; letter-spacing: 0.4px; padding: 5px 11px; border-radius: 3px; white-space: nowrap; }
    .badge-duration { background: rgba(255,255,255,0.1); color: rgba(255,255,255,0.75); }
    .badge-easy { background: rgba(22,163,74,0.22); color: #4ade80; }
    .badge-moderate { background: rgba(234,179,8,0.2); color: #fbbf24; }
    .badge-hard { background: rgba(239,68,68,0.18); color: #f87171; }
    .page-header-title { font-family: var(--font-display); font-size: clamp(42px, 8vw, 80px); line-height: 0.98; color: var(--white); letter-spacing: 0.5px; max-width: 760px; }
    .page-header-title span { color: var(--green); }
    .page-header-sub { font-size: 16px; color: rgba(255,255,255,0.68); max-width: 560px; line-height: 1.7; margin-top: 18px; }
    .page-header-ctas { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 28px; }
    .btn-whatsapp { display: inline-flex; align-items: center; gap: 10px; background: var(--green); color: var(--white); font-family: var(--font-heading); font-weight: 700; font-size: 15px; padding: 15px 28px; border-radius: var(--radius); min-height: 52px; transition: background var(--transition), transform var(--transition); white-space: nowrap; }
    .btn-whatsapp:hover { background: #15803D; transform: translateY(-1px); }

    .tour-detail-section { padding: 56px 16px 16px; }
    .tour-panel-inner { display: grid; grid-template-columns: 1fr; gap: 28px; }
    @media (min-width: 640px) { .tour-panel-inner { grid-template-columns: 1fr 1fr; align-items: stretch; } }
    .tour-details { display: flex; flex-direction: column; gap: 16px; }
    .tour-details .btn-primary { margin-top: 8px; align-self: flex-start; }
    .tour-highlights-title { font-family: var(--font-heading); font-size: 13px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; color: var(--green); margin-bottom: -8px; }
    .tour-description { font-family: var(--font-heading); font-size: 16px; font-weight: 400; color: #1e293b; line-height: 1.75; }
    .tour-photo-wrap { position: relative; border-radius: 8px; overflow: hidden; min-height: 260px; }
    .tour-photo { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
    .tour-photo-double { display: flex; flex-direction: row; gap: 8px; }
    .tour-photo-item { flex: 1; width: 50%; min-height: 260px; object-fit: cover; border-radius: 8px; display: block; }
    .tour-highlights { margin: 14px 0 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px; font-family: var(--font-heading); font-size: 15px; color: rgba(15,23,42,0.8); }
    .tour-highlights li { display: flex; align-items: flex-start; gap: 10px; line-height: 1.5; }
    .tour-highlights li::before { content: ''; display: block; flex-shrink: 0; width: 18px; height: 18px; margin-top: 1px; background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2322c55e' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolyline points='20 6 9 17 4 12'/%3E%3C/svg%3E"); background-size: contain; background-repeat: no-repeat; }
    .tour-best-for { margin-top: 14px; font-family: var(--font-heading); font-size: 15px; color: var(--green); font-weight: 600; }

    .related-section { background: var(--surface); }
    .related-grid { display: grid; grid-template-columns: 1fr; gap: 16px; margin-top: 24px; }
    @media (min-width: 640px) { .related-grid { grid-template-columns: repeat(3, 1fr); } }
    .related-card { display: block; border-radius: 8px; overflow: hidden; border: 1px solid var(--border); background: var(--white); text-decoration: none; color: inherit; transition: box-shadow var(--transition), transform var(--transition); }
    .related-card:hover { box-shadow: 0 16px 48px rgba(15,23,42,0.1); transform: translateY(-4px); }
    .related-card img { width: 100%; aspect-ratio: 16/10; object-fit: cover; display: block; }
    .related-card-body { padding: 14px 16px; }
    .related-card-name { font-family: var(--font-heading); font-weight: 700; font-size: 14px; color: var(--dark); }
    .related-card-meta { font-family: var(--font-heading); font-size: 12px; color: var(--muted); margin-top: 4px; }

    footer { background: #060E1A; padding: 56px 16px 0; }
    .footer-inner { max-width: var(--max-w); margin: 0 auto; display: grid; grid-template-columns: 1fr; gap: 40px; }
    @media (min-width: 768px) { .footer-inner { grid-template-columns: 2fr 1fr 1fr; gap: 64px; } }
    .footer-brand img { height: 52px; margin-bottom: 16px; }
    .footer-tagline { font-size: 14px; color: rgba(255,255,255,0.45); line-height: 1.7; max-width: 280px; }
    .footer-socials { display: flex; gap: 10px; margin-top: 24px; flex-wrap: wrap; }
    .footer-socials a { display: flex; flex-direction: column; align-items: center; gap: 6px; color: rgba(255,255,255,0.55); transition: color var(--transition); cursor: pointer; }
    .footer-social-icon { display: flex; align-items: center; justify-content: center; width: 48px; height: 48px; border: 1px solid rgba(255,255,255,0.12); border-radius: 50%; transition: border-color var(--transition); flex-shrink: 0; }
    .footer-social-icon svg { width: 22px; height: 22px; }
    .footer-social-label { font-family: var(--font-heading); font-size: 10px; font-weight: 600; letter-spacing: 0.4px; color: rgba(255,255,255,0.35); transition: color var(--transition); white-space: nowrap; }
    .footer-socials a:hover { color: var(--green); }
    .footer-socials a:hover .footer-social-icon { border-color: var(--green); }
    .footer-socials a:hover .footer-social-label { color: var(--green); }
    .footer-partner-divider { width: 1px; height: 40px; background: rgba(255,255,255,0.15); margin: 0 4px; align-self: flex-start; flex-shrink: 0; }
    .footer-partner-link:hover { color: #FF8000 !important; }
    .footer-partner-link:hover .footer-social-icon { border-color: #FF8000 !important; }
    .footer-partner-link:hover .footer-social-label { color: #FF8000 !important; }
    .footer-col-title { font-family: var(--font-heading); font-size: 13px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; color: rgba(255,255,255,0.35); margin-bottom: 20px; }
    .footer-links { list-style: none; display: flex; flex-direction: column; gap: 12px; }
    .footer-links a { font-size: 15px; color: rgba(255,255,255,0.6); transition: color var(--transition); }
    .footer-links a:hover { color: var(--white); }
    .footer-contact-list { list-style: none; display: flex; flex-direction: column; gap: 12px; }
    .footer-contact-list li { display: flex; align-items: flex-start; gap: 10px; font-size: 15px; color: rgba(255,255,255,0.6); }
    .footer-contact-list li svg { flex-shrink: 0; margin-top: 2px; color: var(--green); }
    .footer-contact-list a { color: rgba(255,255,255,0.6); transition: color var(--transition); }
    .footer-contact-list a:hover { color: var(--white); }
    .footer-map-link { color: var(--green) !important; text-decoration: underline; text-underline-offset: 3px; }
    .footer-map-link:hover { color: #fff !important; }
    .footer-bottom { margin-top: 56px; border-top: 1px solid rgba(255,255,255,0.07); padding: 20px 0; display: flex; flex-wrap: wrap; gap: 8px; align-items: center; justify-content: space-between; }
    .footer-copy { font-size: 13px; color: rgba(255,255,255,0.3); }
"""

NAV_HTML = r"""
  <!-- LOADER -->
  <div id="loader" role="status" aria-label="Loading Tandro Bike Tours">
    <img src="Images/Tandro Logo Without BG.png" alt="Tandro Bike Tours" class="loader-logo" />
    <div class="loader-track">
      <div class="loader-road"></div>
      <svg class="loader-bike" width="52" height="36" viewBox="0 0 52 36" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <circle cx="11" cy="26" r="9" stroke="white" stroke-width="2" fill="none"/>
        <circle cx="41" cy="26" r="9" stroke="white" stroke-width="2" fill="none"/>
        <line x1="11" y1="26" x2="26" y2="10" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="26" y1="10" x2="41" y2="26" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="11" y1="26" x2="30" y2="26" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="30" y1="26" x2="41" y2="26" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="26" y1="10" x2="30" y2="26" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="38" y1="10" x2="44" y2="10" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="41" y1="10" x2="41" y2="17" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="22" y1="8" x2="29" y2="8" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <line x1="26" y1="8" x2="26" y2="10" stroke="white" stroke-width="2" stroke-linecap="round"/>
        <circle cx="30" cy="26" r="2.5" stroke="white" stroke-width="1.5" fill="none"/>
        <line x1="27" y1="28" x2="33" y2="24" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
      </svg>
    </div>
    <p class="loader-text">Loading</p>
  </div>

  <!-- NAVBAR -->
  <nav id="navbar" role="navigation" aria-label="Main navigation">
    <div class="nav-inner">
      <a href="/" class="nav-logo" aria-label="Tandro home">
        <img src="Images/Tandro Logo Without BG.png" alt="Tandro Bike Tours logo" />
        <span class="nav-logo-name">
          Tandro
          <span class="nav-logo-bike-stack">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="5.5" cy="17" r="3.5"/><circle cx="18.5" cy="17" r="3.5"/><path d="M9 10.5l3 6.5H5.5"/><path d="M9 10.5l7-1"/><path d="M16 9.5l-4 7.5"/><path d="M16 9.5l2.5 7.5"/><path d="M7.5 9.5h3.5"/><path d="M9 9.5v1"/><path d="M15 7.5h3"/><path d="M16.5 7.5l-.5 2"/></svg>
            Bikes
          </span>
        </span>
      </a>
      <ul class="nav-links" role="list">
        <li><a href="/">Home</a></li>
        <li><a href="/tours" class="active">Tours</a></li>
        <li><a href="/rental">Bike Rental</a></li>
        <li><a href="/assistance">Assistance Packs</a></li>
        <li><a href="/#why">About</a></li>
        <li><a href="/#cta">Contact</a></li>
      </ul>
      <div class="nav-right">
        <div class="nav-social" aria-label="Social media links">
          <a href="https://www.instagram.com/tandrobikes/" target="_blank" rel="noopener" aria-label="Instagram">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.5" fill="currentColor" stroke="none"/></svg>
          </a>
          <a href="https://www.facebook.com/profile.php?id=100087942223965" target="_blank" rel="noopener" aria-label="Facebook">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>
          </a>
          <a href="https://api.whatsapp.com/send/?phone=995599373788&text&type=phone_number&app_absent=0" target="_blank" rel="noopener" aria-label="WhatsApp">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>
          </a>
        </div>
        <a href="https://api.whatsapp.com/send/?phone=995599373788&text&type=phone_number&app_absent=0" target="_blank" rel="noopener" class="btn-book" aria-label="Book a tour on WhatsApp">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>
          Book Now
        </a>
        <button class="hamburger" id="hamburger" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </nav>

  <!-- MOBILE MENU -->
  <div id="mobile-menu" role="dialog" aria-modal="true" aria-label="Navigation menu">
    <ul class="mobile-links" role="list">
      <li><a href="/" onclick="closeMenu()">Home</a></li>
      <li><a href="/tours" onclick="closeMenu()" class="active">Tours</a></li>
      <li><a href="/rental" onclick="closeMenu()">Bike Rental</a></li>
      <li><a href="/assistance" onclick="closeMenu()">Assistance Packs</a></li>
      <li><a href="/#why" onclick="closeMenu()">About</a></li>
      <li><a href="/#cta" onclick="closeMenu()">Contact</a></li>
    </ul>
    <a href="https://api.whatsapp.com/send/?phone=995599373788&text&type=phone_number&app_absent=0" target="_blank" rel="noopener" class="btn-book" style="font-size:16px; padding: 14px 32px;">Book Now</a>
    <div class="mobile-socials" aria-label="Social media">
      <a href="https://www.instagram.com/tandrobikes/" target="_blank" rel="noopener" aria-label="Instagram">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.5" fill="currentColor" stroke="none"/></svg>
      </a>
      <a href="https://www.facebook.com/profile.php?id=100087942223965" target="_blank" rel="noopener" aria-label="Facebook">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>
      </a>
      <a href="https://api.whatsapp.com/send/?phone=995599373788" target="_blank" rel="noopener" aria-label="WhatsApp">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>
      </a>
    </div>
  </div>
"""

FOOTER_HTML = r"""
  <!-- FOOTER -->
  <footer>
    <div class="footer-inner">
      <div class="footer-brand">
        <img src="Images/Tandro Logo Without BG.png" alt="Tandro Bike Tours logo" />
        <p class="footer-tagline">Guided bike tours and bike rentals across Georgia — from ancient Tbilisi to Kutaisi, Mestia, Borjomi and more.</p>
        <div class="footer-socials" aria-label="Social media links">
          <a href="https://www.instagram.com/tandrobikes/" target="_blank" rel="noopener" aria-label="Instagram">
            <span class="footer-social-icon" style="background:linear-gradient(45deg,#f09433,#e6683c,#dc2743,#cc2366,#bc1888);border-color:transparent;"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.5" fill="white" stroke="none"/></svg></span>
            <span class="footer-social-label">Instagram</span>
          </a>
          <a href="https://www.facebook.com/profile.php?id=100087942223965" target="_blank" rel="noopener" aria-label="Facebook">
            <span class="footer-social-icon" style="background:#1877F2;border-color:#1877F2;"><svg width="18" height="18" viewBox="0 0 24 24" fill="white" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg></span>
            <span class="footer-social-label">Facebook</span>
          </a>
          <a href="https://api.whatsapp.com/send/?phone=995599373788" target="_blank" rel="noopener" aria-label="WhatsApp">
            <span class="footer-social-icon" style="background:#25D366;border-color:#25D366;"><svg width="18" height="18" viewBox="0 0 24 24" fill="white" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg></span>
            <span class="footer-social-label">WhatsApp</span>
          </a>
        </div>
      </div>
      <div>
        <p class="footer-col-title">Navigate</p>
        <ul class="footer-links" role="list">
          <li><a href="/">Home</a></li>
          <li><a href="/tours">Tours</a></li>
          <li><a href="/rental">Bike Rental</a></li>
          <li><a href="/assistance">Assistance Packs</a></li>
          <li><a href="/#why">About</a></li>
          <li><a href="/#cta">Contact</a></li>
        </ul>
      </div>
      <div>
        <p class="footer-col-title">Contact</p>
        <ul class="footer-contact-list" role="list">
          <li>
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.69 12 19.79 19.79 0 0 1 1.61 3.38 2 2 0 0 1 3.6 1.21h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L7.91 8.82a16 16 0 0 0 6.29 6.29l.98-.98a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
            <a href="tel:+995599373788">+995 599 373 788</a>
          </li>
          <li>
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
            <a href="mailto:kvkcycling@gmail.com">kvkcycling@gmail.com</a>
          </li>
          <li>
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
            <a href="https://maps.app.goo.gl/dW8tMeMxYSkNPnKz7" target="_blank" rel="noopener" class="footer-map-link">Tbilisi</a> &amp; <a href="https://maps.app.goo.gl/DyHZWoafGciduHgX7" target="_blank" rel="noopener" class="footer-map-link">Kutaisi</a>
          </li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p class="footer-copy">© 2026 Tandro Bike Tours &amp; Bike Rent Georgia. All rights reserved.</p>
    </div>
  </footer>
"""

SCRIPTS_HTML = r"""
  <script>
    const loader = document.getElementById('loader');
    window.addEventListener('load', () => { setTimeout(() => { loader.classList.add('hidden'); setTimeout(() => loader.remove(), 500); }, 800); });
    setTimeout(() => { if (loader && !loader.classList.contains('hidden')) { loader.classList.add('hidden'); setTimeout(() => loader.remove(), 500); } }, 4000);

    const navbar = document.getElementById('navbar');
    window.addEventListener('scroll', () => { navbar.classList.toggle('scrolled', window.scrollY > 40); }, { passive: true });

    const hamburger = document.getElementById('hamburger');
    const mobileMenu = document.getElementById('mobile-menu');
    hamburger.addEventListener('click', () => {
      const isOpen = mobileMenu.classList.contains('open');
      mobileMenu.classList.toggle('open');
      hamburger.classList.toggle('open');
      hamburger.setAttribute('aria-expanded', String(!isOpen));
      document.body.style.overflow = isOpen ? '' : 'hidden';
    });
    function closeMenu() {
      mobileMenu.classList.remove('open');
      hamburger.classList.remove('open');
      hamburger.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeMenu(); });
  </script>

  <!-- WhatsApp click tracking (GA4) -->
  <script>
    document.addEventListener('click', function (e) {
      const link = e.target.closest('a[href*="wa.me"], a[href*="api.whatsapp.com"]');
      if (!link) return;
      gtag('event', 'whatsapp_click', { 'page': location.pathname, 'product': document.title });
    });
  </script>
"""

WA_PHONE = "995599373788"

def wa_link(text):
    return f"https://api.whatsapp.com/send/?phone={WA_PHONE}&text={text}&type=phone_number&app_absent=0"

GTAG = r"""  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-G51R4FERYB"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-G51R4FERYB');
  </script>
"""

LOCALBUSINESS_LD = r"""  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "BikeStore",
    "name": "Tandro Bikes",
    "image": "https://www.tandrobikes.com/Images/Tandro%20Logo%20Without%20BG.png",
    "url": "https://www.tandrobikes.com/",
    "telephone": "+995599373788",
    "priceRange": "50-250 GEL",
    "address": { "@type": "PostalAddress", "streetAddress": "8 Peristsvaleba Street", "addressLocality": "Tbilisi", "postalCode": "0179", "addressCountry": "GE" },
    "sameAs": ["https://www.instagram.com/tandrobikes/", "https://www.facebook.com/profile.php?id=100087942223965", "https://maps.app.goo.gl/dW8tMeMxYSkNPnKz7"]
  }
  </script>
"""

def breadcrumb_ld(name, slug):
    return f"""  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.tandrobikes.com/" }},
      {{ "@type": "ListItem", "position": 2, "name": "Tours", "item": "https://www.tandrobikes.com/tours" }},
      {{ "@type": "ListItem", "position": 3, "name": "{name}", "item": "https://www.tandrobikes.com/{slug}" }}
    ]
  }}
  </script>
"""

def lean_page(t):
    """t: dict with keys slug, name, meta_desc, duration, difficulty, badge_class,
    hero_img, photos (list of 1 or 2), description, highlights_title, highlights (list),
    best_for, wa_text, related (list of dicts: name, href, img, meta)"""
    photos_html = ""
    if len(t["photos"]) == 2:
        photos_html = f"""              <div class="tour-photo-double">
                <img src="{t['photos'][0]['src']}" alt="{t['photos'][0]['alt']}" class="tour-photo-item" loading="eager" />
                <img src="{t['photos'][1]['src']}" alt="{t['photos'][1]['alt']}" class="tour-photo-item" loading="lazy" />
              </div>"""
    else:
        photos_html = f"""              <div class="tour-photo-wrap">
                <img src="{t['photos'][0]['src']}" alt="{t['photos'][0]['alt']}" class="tour-photo" loading="eager" />
              </div>"""

    highlights_html = "\n".join(f"                  <li>{h}</li>" for h in t["highlights"])

    related_html = "\n".join(f"""        <a href="/{r['href']}" class="related-card">
          <img src="{r['img']}" alt="{r['name']}" loading="lazy" />
          <div class="related-card-body">
            <p class="related-card-name">{r['name']}</p>
            <p class="related-card-meta">{r['meta']}</p>
          </div>
        </a>""" for r in t["related"])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
{GTAG}
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="icon" type="image/x-icon" href="Favicons/favicon.ico" />
  <link rel="icon" type="image/png" sizes="32x32" href="Favicons/favicon-32x32.png" />
  <link rel="icon" type="image/png" sizes="16x16" href="Favicons/favicon-16x16.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="Favicons/apple-touch-icon.png" />
  <meta name="description" content="{t['meta_desc']}" />
  <title>{t['name']} | Tandro Bikes Georgia</title>

{LOCALBUSINESS_LD}
{breadcrumb_ld(t['name'], t['slug'])}
  <link rel="canonical" href="https://www.tandrobikes.com/{t['slug']}" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow:wght@400;600;700&family=DM+Sans:wght@400;500&display=swap" rel="stylesheet" />

  <style>{HEAD_CSS}
    .page-header-bg {{ background-image: url('{t['hero_img']}'); }}
  </style>
</head>
<body>
{NAV_HTML}
  <!-- PAGE HEADER -->
  <section id="page-header">
    <div class="page-header-bg"></div>
    <div class="page-header-overlay"></div>
    <div class="page-header-inner">
      <p class="page-header-breadcrumb"><a href="/">Home</a> / <a href="/tours">Tours</a> / {t['name']}</p>
      <div class="page-header-meta">
        <span class="tour-badge badge-duration">{t['duration']}</span>
        <span class="tour-badge {t['badge_class']}">{t['difficulty']}</span>
      </div>
      <h1 class="page-header-title">{t['title_html']}</h1>
      <p class="page-header-sub">{t['sub']}</p>
      <div class="page-header-ctas">
        <a href="{wa_link(t['wa_text'])}" target="_blank" rel="noopener" class="btn-whatsapp">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>
          Book This Tour
        </a>
      </div>
    </div>
  </section>

  <!-- TOUR DETAIL -->
  <section class="tour-detail-section">
    <div class="container">
      <div class="tour-panel-inner">
{photos_html}
        <div class="tour-details">
          <p class="tour-description">{t['description']}</p>
          <p class="tour-highlights-title">{t['highlights_title']}</p>
          <ul class="tour-highlights">
{highlights_html}
          </ul>
          <p class="tour-best-for">{t['best_for']}</p>
          <a href="{wa_link(t['wa_text'])}" target="_blank" rel="noopener" class="btn-primary">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>
            Book This Tour
          </a>
        </div>
      </div>
    </div>
  </section>

  <!-- RELATED TOURS -->
  <section class="related-section">
    <div class="container">
      <p class="section-label">More Rides</p>
      <h2 class="section-title">You Might Also Like</h2>
      <div class="related-grid">
{related_html}
      </div>
    </div>
  </section>
{FOOTER_HTML}
{SCRIPTS_HTML}
</body>
</html>
"""
    return html


TOURS = [
    dict(
        slug="tbilisi-urban-discovery-tour",
        name="Tbilisi Urban Discovery",
        meta_desc="A 3-hour city &amp; e-bike tour of Tbilisi — Dry Bridge Market, the Bridge of Peace, Sameba Cathedral and Rustaveli Avenue. Book on WhatsApp.",
        duration="3h", difficulty="Easy", badge_class="badge-easy",
        hero_img="Images/Imige 1.jpeg",
        title_html="Tbilisi Urban<br><span>Discovery</span>",
        sub="The Ultimate City Bike &amp; E-Bike Tour of Tbilisi — hidden lanes, bike-friendly paths, and a local friend who knows where to stop.",
        photos=[dict(src="Images/Imige 1.jpeg", alt="Tbilisi city bike tour — Bridge of Peace and Old Town")],
        description="The Ultimate City Bike &amp; E-Bike Tour of Tbilisi. Most tourists see the Georgian capital from a bus — we see it from the saddle. A high-impact 3-hour loop that connects the ancient history and the modern vibe of Tbilisi through hidden lanes, bike-friendly paths, and the eyes of a local friend who knows where to stop.",
        highlights_title="Tour Highlights — 4 Parts",
        highlights=[
            "<strong>Part 1 — The Modern &amp; The Vintage</strong> — Dry Bridge Flea Market (Soviet antiques &amp; local art) and the beautiful Orbeliani Square",
            "<strong>Part 2 — Crossing the Mtkvari</strong> — The Bridge of Peace, Rike Park, and the cliffside Metekhi Church with views of Narikala Fortress",
            "<strong>Part 3 — The Holy Trinity (Sameba)</strong> — Avlabari's narrow alleys leading to the largest cathedral in the South Caucasus",
            "<strong>Part 4 — Rustaveli Avenue</strong> — Georgia's Champs-Élysées: Parliament Building, National Gallery, and the Opera &amp; Ballet Theater",
            "<strong>Fleet choice</strong> — City Hybrids or premium E-bikes with mid-drive motors for effortless climbing",
            "<strong>[Optional] Turtle Lake upgrade</strong> — Cable car ascent, lake loop on green bike paths, and a long adrenaline descent back into the city",
        ],
        best_for="Best for: all fitness levels — E-bikes make the hills feel flat, regular bikes make them rewarding.",
        wa_text="Hi%2C+I%27m+interested+in+the+Tbilisi+Urban+Discovery+tour!",
        related=[
            dict(name="Turtle Lake MTB", href="turtle-lake-tour", img="Images/Turtle Lake 1.jpeg", meta="3h · Moderate"),
            dict(name="Bevreti &amp; Lisi Lake", href="bevreti-lisi-lake-tour", img="Images/Bevreti 1.jpeg", meta="5–6h · Moderate"),
            dict(name="Kazbegi &amp; Gudauri — 7-Day Tour", href="kazbegi-bike-tour", img="Images/Kazbegi Tour 1.jpeg", meta="7 Days · Challenging"),
        ],
    ),
    dict(
        slug="turtle-lake-tour",
        name="Turtle Lake MTB",
        meta_desc="A 3-hour MTB ride from Tbilisi up to Turtle Lake through Vake Park — forest trails, a lakeside loop, and the Vake cable car. Book on WhatsApp.",
        duration="3h", difficulty="Moderate", badge_class="badge-moderate",
        hero_img="Images/Turtle Lake 1.jpeg",
        title_html="Turtle Lake<br><span>MTB</span>",
        sub="Kus Tba — hidden inside a forest just 6km from central Tbilisi, where locals actually spend their weekends.",
        photos=[
            dict(src="Images/Turtle Lake 1.jpeg", alt="Turtle Lake Tbilisi — forest climb through Vake Park"),
            dict(src="Images/Turtle Lake 2.jpeg", alt="Kus Tba lake shore above Tbilisi"),
        ],
        description="Kus Tba — Turtle Lake — sits at 687 metres above Tbilisi, hidden inside a dense forest just 6 km from the city centre. This is where locals actually go on weekends; tourists almost never find it. The ride climbs through the upscale Vake district and its enormous 200-hectare park, gaining 217 metres of elevation before breaking out of the tree line at the lake. At the top, a full loop around the shoreline awaits — accessible to all levels, from a relaxed lakeside cruise to a faster MTB-style lap through the forest trails. The descent is fast, long, and completely satisfying.",
        highlights_title="Tour Highlights",
        highlights=[
            "<strong>Vake Park climb</strong> — one of Tbilisi's great green lungs, past cascade fountains, a WWII memorial, and open-air cafes tucked under the trees",
            "<strong>Turtle Lake arrival</strong> — a pristine mountain lake fed by the Varaziskhevi river, circled by thick forest and almost completely quiet",
            "<strong>The lake loop</strong> — a 1 km shoreline ride with mountain views, ducks on the water, and lakeside bars if you want to stop",
            "<strong>Vake Cable Car</strong> — 1,140 metres of gondola over the forest canopy, 6 minutes from lake to city — an optional way down for those who want the views without the legs",
            "<strong>The descent</strong> — a rewarding, long roll back through the park and into the Vake neighbourhood, with Tbilisi spreading out below you",
            "<strong>Panoramic views</strong> — at the lake you're looking out over the Mtatsminda ridge and the Caucasus foothills — the city feels a world away",
        ],
        best_for="Best for: intermediate riders and anyone who wants to see where Tbilisi residents actually spend their Sundays.",
        wa_text="Hi%2C+I%27m+interested+in+the+Turtle+Lake+tour!",
        related=[
            dict(name="Tbilisi Urban Discovery", href="tbilisi-urban-discovery-tour", img="Images/Imige 1.jpeg", meta="3h · Easy"),
            dict(name="Bevreti &amp; Lisi Lake", href="bevreti-lisi-lake-tour", img="Images/Bevreti 1.jpeg", meta="5–6h · Moderate"),
            dict(name="Zekari Pass &amp; Borjomi", href="zekari-borjomi-tour", img="Images/Zekari&Borjomi 1.jpeg", meta="3 Days · Challenging"),
        ],
    ),
    dict(
        slug="bevreti-lisi-lake-tour",
        name="Bevreti &amp; Lisi Lake",
        meta_desc="A 50km Tbilisi bike loop through the Trialeti Ridge to Lisi Lake — 600m+ of climbing, gravel ridgelines and mountain views. Book on WhatsApp.",
        duration="5–6h", difficulty="Moderate", badge_class="badge-moderate",
        hero_img="Images/Bevreti 1.jpeg",
        title_html="Bevreti &amp;<br><span>Lisi Lake</span>",
        sub="50km of pure pedaling from Tandro's location, straight into the Trialeti Range and back via Lisi Lake.",
        photos=[
            dict(src="Images/Bevreti 1.jpeg", alt="Bevreti climb — Trialeti Ridge above Tbilisi"),
            dict(src="Images/Bevreti 2.jpeg", alt="Lisi Lake finish — 50km Bevreti loop from Tbilisi"),
        ],
        description="No shuttles. No shortcuts. This is 50km of pure pedaling from Tandro's location, straight into the Trialeti Range and back via Lisi Lake. You climb to the ridge, ride the spine of the hills with the Caucasus on one horizon and the entire Tbilisi valley on the other, cross the open plateau, and finish at the lake. One of the few operators in Georgia offering this full loop start-to-finish on a bike.",
        highlights_title="Route Breakdown",
        highlights=[
            "<strong>The City Exit &amp; The Climb</strong> — Tbilisi pavement ends fast. The air changes as you grind toward the village of Bevreti — a solid climb that trades city noise for mountain silence",
            "<strong>The Trialeti Ridge</strong> — The highlight of the day. Riding the spine between Mskhaldidi and Mukhattskaro with the Caucasus Mountains on your left and the full Tbilisi valley spread out on your right",
            "<strong>The High Plateau</strong> — Fast gravel and rugged shepherd paths across open plateau tracks, past the Bevreti Monastery area, before the long descent begins",
            "<strong>The Finish at Lisi</strong> — The 50km loop closes at Lisi Lake. Victory lap around the water, cold drink, then the roll back into Tbilisi",
            "<strong>MTB or E-bike</strong> — 600m+ of climbing on high-spec MTBs, or Bosch/Yamaha-powered E-bikes with full eco mode for those who want the challenge dialled back. Your call",
            "<strong>Local Intelligence</strong> — These trails are a maze of Soviet tracks and grazing paths. We know the exact lines. You follow the guide, not a confusing offline map",
        ],
        best_for="50km · 5–6 hours · 600m+ elevation · Mixed asphalt, gravel, dirt ridgelines. High fitness required — book an E-bike if you're not a regular climber.",
        wa_text="Hi%2C+I%27m+interested+in+the+Bevreti+%26+Lisi+Lake+tour!",
        related=[
            dict(name="Turtle Lake MTB", href="turtle-lake-tour", img="Images/Turtle Lake 1.jpeg", meta="3h · Moderate"),
            dict(name="Tbilisi Urban Discovery", href="tbilisi-urban-discovery-tour", img="Images/Imige 1.jpeg", meta="3h · Easy"),
            dict(name="Kazbegi &amp; Gudauri — 7-Day Tour", href="kazbegi-bike-tour", img="Images/Kazbegi Tour 1.jpeg", meta="7 Days · Challenging"),
        ],
    ),
    dict(
        slug="mestia-bike-tour",
        name="Mestia Bike Tour",
        meta_desc="A relaxed 3-hour E-bike tour through Mestia, Upper Svaneti — Svan towers, Queen Tamar Viewpoint and Caucasus panoramas. Book on WhatsApp.",
        duration="3h", difficulty="Easy", badge_class="badge-easy",
        hero_img="Images/mestia-bike-tour.jpeg",
        title_html="Mestia<br><span>Bike Tour</span>",
        sub="A relaxed 3-hour E-bike tour through the heart of Upper Svaneti — Svan towers, river roads and mountain viewpoints.",
        photos=[dict(src="Images/mestia-bike-tour.jpeg", alt="Mestia E-bike tour — Upper Svaneti mountains")],
        description="Mestia is one of the most unique mountain towns in Georgia. It's surrounded by huge Caucasus peaks, medieval Svan towers, rivers, and quiet village roads. This relaxed 3-hour E-bike tour takes you through the heart of Upper Svaneti with plenty of scenic stops, local stories, and mountain viewpoints along the way.",
        highlights_title="Tour Highlights",
        highlights=[
            "<strong>Part 1 — Old Mestia &amp; Svan Towers</strong> — A ride through the historic center and the famous defensive towers of Svaneti",
            "<strong>Part 2 — Riverside &amp; Forest Roads</strong> — Quiet scenic sections along rivers, bridges, and nature",
            "<strong>Part 3 — Queen Tamar Viewpoint</strong> — A steady climb to one of Mestia's best panoramic spots",
            "<strong>Part 4 — Local Villages &amp; Backroads</strong> — Experience everyday Svaneti away from the busy tourist areas",
            "<strong>Part 5 — Caucasus Panorama Everywhere</strong> — Wide open mountain views with amazing photo spots anywhere you look",
        ],
        best_for="Best for: couples, solo travelers, families &amp; thanks to the E-bikes, even beginners.",
        wa_text="Hi%2C+I%27m+interested+in+the+Mestia+Bike+Tour!",
        related=[
            dict(name="Gwaldi Pass E-Bike Adventure", href="gwaldi-pass-tour", img="Images/gwaldi-pass-ebike-adventure.jpeg", meta="3–4h · Challenging"),
            dict(name="Mestia &amp; Svaneti — 7-Day Expedition", href="mestia-svaneti-tour", img="Images/Mestia Tour 1.jpeg", meta="7 Days · Challenging"),
            dict(name="Svaneti-Racha — 8-Day Group Tour", href="svaneti-racha-tour", img="Images/8 day tour for september/day 1.jpg", meta="8 Days · Challenging"),
        ],
    ),
    dict(
        slug="gwaldi-pass-tour",
        name="Gwaldi Pass E-Bike Adventure",
        meta_desc="An intermediate-to-advanced E-bike climb from Mestia to the Gwaldi Pass (~2,025m) — 360° Caucasus panoramas. Book on WhatsApp.",
        duration="3–4h", difficulty="Challenging", badge_class="badge-hard",
        hero_img="Images/gwaldi-pass-ebike-adventure.jpeg",
        title_html="Gwaldi Pass<br><span>E-Bike Adventure</span>",
        sub="One of the most breathtaking alpine routes in Svaneti — from Mestia at 1,400m up to the Gwaldi Pass at ~2,025m.",
        photos=[dict(src="Images/gwaldi-pass-ebike-adventure.jpeg", alt="Gwaldi Pass E-bike adventure — Caucasus alpine trail in Svaneti")],
        description="Ride one of the most breathtaking alpine routes in Svaneti. Starting from Mestia at 1,400m, this E-bike adventure climbs to the Gwaldi Pass at around 2,000–2,025m through gravel mountain roads and alpine trails. Throughout the ride you're surrounded by incredible panoramic scenery and authentic mountain landscapes unique to Svaneti. Designed for intermediate to advanced riders — not recommended for beginners.",
        highlights_title="Route Highlights",
        highlights=[
            "<strong>360° Caucasus panorama</strong> — sweeping views of the Greater Caucasus range from the pass",
            "<strong>Iconic mountain peaks</strong> — views of Ushba, Laila, Tetnuldi and Banguriani along the way",
            "<strong>Remote alpine riding</strong> — gravel roads and mountain trails far from the tourist crowds",
            "<strong>Historic Svan villages &amp; medieval towers</strong> — the soul of Upper Svaneti on every corner",
            "<strong>Long scenic descent back to Mestia</strong> — the rewarding ride down after the climb",
            "<strong>Everything included</strong> — premium E-bike, helmet, local guide, photos &amp; videos, water refill stops",
        ],
        best_for="35 km · 3–4 hours · ~600m climb · Gravel &amp; alpine trails · Season: May 15 – November 15. Intermediate to advanced riders only.",
        wa_text="Hi%2C+I%27m+interested+in+the+Gwaldi+Pass+E-Bike+Adventure!",
        related=[
            dict(name="Mestia Bike Tour", href="mestia-bike-tour", img="Images/mestia-bike-tour.jpeg", meta="3h · Easy"),
            dict(name="Mestia &amp; Svaneti — 7-Day Expedition", href="mestia-svaneti-tour", img="Images/Mestia Tour 1.jpeg", meta="7 Days · Challenging"),
            dict(name="Svaneti-Racha — 8-Day Group Tour", href="svaneti-racha-tour", img="Images/8 day tour for september/day 1.jpg", meta="8 Days · Challenging"),
        ],
    ),
    dict(
        slug="kutaisi-city-ride-tour",
        name="Kutaisi City Ride",
        meta_desc="A relaxed ~2-hour flat-road city bike tour of Kutaisi — Colchis Fountain, the Rioni riverfront and Bagrati Cathedral. Book on WhatsApp.",
        duration="2–3h", difficulty="Easy", badge_class="badge-easy",
        hero_img="Images/Kutaisi City Ride Image.jpg",
        title_html="Kutaisi<br><span>City Ride</span>",
        sub="One of Georgia's oldest cities — history, nature, and laid-back charm, on flat roads with no fitness required.",
        photos=[dict(src="Images/Kutaisi City Ride Image.jpg", alt="Kutaisi city bike tour")],
        description="Kutaisi is one of Georgia's oldest cities — a perfect mix of history, nature, and laid-back charm. This relaxed ~2-hour city ride takes you through the heart of Kutaisi with plenty of stops and stories along the way. Scenic bike routes, majestic cathedrals, lively markets, and riverside riding. Our most popular tour for a reason — flat roads, no fitness required.",
        highlights_title="City Bike Tour Highlights",
        highlights=[
            "<strong>City Center &amp; Colchis Fountain</strong> — The pulse of Kutaisi",
            "<strong>Boulevard &amp; Rioni River</strong> — Ride along the river",
            "<strong>French Quarter &amp; Jewish District</strong> — Explore Kutaisi's multicultural roots",
            "<strong>1st &amp; 3rd Public Schools</strong> — Where Georgian education history began",
            "<strong>Rioni Water Dam</strong> — A quiet riverside spot with great picture spots",
            "<strong>Optional: Bagrati Cathedral</strong> — An 11th-century masterpiece with sweeping views",
        ],
        best_for="Best for: solo travelers, couples &amp; families — total beginners welcome.",
        wa_text="Hi%2C+I%27m+interested+in+the+Kutaisi+City+Ride+tour!",
        related=[
            dict(name="Winery Tour", href="winery-tour", img="Images/Winery Tour image.jpeg", meta="4–5h · Easy"),
            dict(name="Tskaltubo Tour", href="tskaltubo-tour", img="Images/Tskaltubo Tour.jpeg", meta="3h · Easy"),
            dict(name="Svaneti-Racha — 8-Day Group Tour", href="svaneti-racha-tour", img="Images/8 day tour for september/day 1.jpg", meta="8 Days · Challenging"),
        ],
    ),
    dict(
        slug="winery-tour",
        name="Winery Tour",
        meta_desc="Cycle 35km from Kutaisi to Baia's Winery in Obcha — vineyard walk, kvevri cellar tour and natural wine tasting. Book on WhatsApp.",
        duration="4–5h", difficulty="Easy", badge_class="badge-easy",
        hero_img="Images/Winery Tour image.jpeg",
        title_html="Winery<br><span>Tour</span>",
        sub="35km through quiet countryside roads to one of Georgia's most celebrated natural wine producers.",
        photos=[dict(src="Images/Winery Tour image.jpeg", alt="Baia's Winery bike tour")],
        description="Cycle 35 km from Kutaisi through quiet countryside roads to Baia's Winery in the village of Obcha — one of Georgia's most celebrated natural wine producers. A scenic, relaxed ride for casual cyclists. Once the tasting is done, a car picks you up for the ride back.",
        highlights_title="Winery Tour Highlights",
        highlights=[
            "<strong>Scenic 35 km countryside ride</strong> — quiet roads, Georgian landscape",
            "<strong>Vineyard walk</strong> — learn about grape varieties &amp; cultivation",
            "<strong>Cellar tour</strong> — traditional kvevri &amp; modern winemaking techniques",
            "<strong>Award-winning wine tasting</strong> — Georgia's most celebrated natural wines",
            "<strong>Fresh local food menu</strong> — prepared on-site, all locally sourced",
            "<strong>Car return to Kutaisi</strong> — no need to cycle back after the wine",
        ],
        best_for="Best for: wine lovers, casual cyclists &amp; culture seekers.",
        wa_text="Hi%2C+I%27m+interested+in+the+Winery+Tour!",
        related=[
            dict(name="Kutaisi City Ride", href="kutaisi-city-ride-tour", img="Images/Kutaisi City Ride Image.jpg", meta="2–3h · Easy"),
            dict(name="Tskaltubo Tour", href="tskaltubo-tour", img="Images/Tskaltubo Tour.jpeg", meta="3h · Easy"),
            dict(name="Kakheti 550km Loop", href="kakheti-tour", img="Images/Kakheti 1.jpeg", meta="7 Days · Pro Level"),
        ],
    ),
    dict(
        slug="tskaltubo-tour",
        name="Tskaltubo Tour",
        meta_desc="A relaxed 7km ride from Kutaisi to Tskaltubo — one of Europe's largest parks and haunting Soviet-era sanatoriums. Book on WhatsApp.",
        duration="3h", difficulty="Easy", badge_class="badge-easy",
        hero_img="Images/Tskaltubo Tour.jpeg",
        title_html="Tskaltubo<br><span>Tour</span>",
        sub="A town famous for its grand park and hauntingly beautiful Soviet-era sanatoriums — a side of Georgia most tourists never see.",
        photos=[dict(src="Images/Tskaltubo Tour.jpeg", alt="Tskaltubo Soviet sanatoriums bike tour")],
        description="A relaxed 7 km ride from Kutaisi to Tskaltubo — a town famous for its grand park and hauntingly beautiful Soviet-era sanatoriums. Loop through one of Europe's largest parks, discover buildings where Stalin himself once visited, and soak in a side of Georgia most tourists never see.",
        highlights_title="Tskaltubo Tour Highlights",
        highlights=[
            "<strong>Grand Park Loop</strong> — one of the largest parks in Europe, by bike",
            "<strong>Soviet Sanatoriums</strong> — grand historic buildings visited by Stalin himself",
            "<strong>Tskaltubo Town Bazaar</strong> — local market vibes and fresh produce",
            "<strong>Cold Lake</strong> — a scenic spot to relax and enjoy nature",
        ],
        best_for="Best for: history lovers, casual riders &amp; anyone curious about Soviet Georgia.",
        wa_text="Hi%2C+I%27m+interested+in+the+Tskaltubo+Tour!",
        related=[
            dict(name="Kutaisi City Ride", href="kutaisi-city-ride-tour", img="Images/Kutaisi City Ride Image.jpg", meta="2–3h · Easy"),
            dict(name="Winery Tour", href="winery-tour", img="Images/Winery Tour image.jpeg", meta="4–5h · Easy"),
            dict(name="Mestia Bike Tour", href="mestia-bike-tour", img="Images/mestia-bike-tour.jpeg", meta="3h · Easy"),
        ],
    ),
]

if __name__ == "__main__":
    for t in TOURS:
        out_path = os.path.join(BASE, f"{t['slug']}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(lean_page(t))
        print("wrote", out_path)
