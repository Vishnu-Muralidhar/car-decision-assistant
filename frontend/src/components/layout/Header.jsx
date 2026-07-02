import React from 'react';
import { Link } from 'react-router-dom';

const Header = () => {
  return (
    <header className="border-b border-slate-900 bg-slate-900/50 backdrop-blur-md sticky top-0 z-50 w-full">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        <Link 
          id="nav-brand-logo" 
          to="/" 
          className="text-xl font-bold tracking-tight text-blue-500 hover:text-blue-400 transition-colors flex items-center gap-2"
        >
          <span>🚗</span>
          <span>Car Decision Assistant</span>
        </Link>
        <nav className="flex space-x-6 text-sm font-medium">
          <Link id="nav-link-home" to="/" className="text-slate-300 hover:text-blue-400 transition-colors">Home</Link>
          <Link id="nav-link-wizard" to="/decision" className="text-slate-300 hover:text-blue-400 transition-colors">Wizard</Link>
        </nav>
      </div>
    </header>
  );
};

export default Header;
