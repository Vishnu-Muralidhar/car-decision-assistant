import React from 'react';

const Footer = () => {
  return (
    <footer className="border-t border-slate-900 bg-slate-950 py-6 text-center text-xs text-slate-500 w-full mt-auto">
      <p>© {new Date().getFullYear()} AI-Powered Car Decision Assistant. Built with React & Tailwind CSS.</p>
    </footer>
  );
};

export default Footer;
