import React from "react";

export const BrandLogo = ({size = 32}) =>
  <svg viewBox="0 0 40 40" width={size} height={size} fill="none" aria-hidden="true" className="brand-logo">
    <rect width="40" height="40" rx="10" fill="#1D4ED8"/>
    <path d="M11.5 13.5L19 20L11.5 26.5" stroke="#FFFFFF" strokeWidth="3.2" strokeLinecap="round" strokeLinejoin="round"/>
    <path d="M21.5 26.5H29" stroke="#FBBF24" strokeWidth="3.2" strokeLinecap="round"/>
    <circle cx="26.5" cy="14.5" r="2.6" fill="#FBBF24"/>
  </svg>;

export const SiteFooter = () =>
  <footer className="course-footer">
    <span>© 2026 <a href="https://www.laererliv.no/" target="_blank" rel="noopener noreferrer">Lærerliv</a></span>
    <span className="course-footer-links">
      <a href="/om/">Om</a>
      <a href="/personvern/">Personvern</a>
    </span>
  </footer>;
