import React from 'react';

const Footer: React.FC = () => {
  return (
    <footer className="bg-slate-900/50 backdrop-blur-sm border-t border-slate-800 py-8 transition-colors duration-300 ease-in-out">
      <div className="max-w-6xl mx-auto px-4">
        <div className="flex flex-col md:flex-row justify-between items-center">
          <div className="mb-4 md:mb-0">
            <p className="text-sm text-slate-400 transition-colors duration-300 ease-in-out">
              © {new Date().getFullYear()} My-Todos. All rights reserved.
            </p>
          </div>
          <div className="flex space-x-6">
            <a href="#" className="text-slate-400 hover:text-slate-300 transition-colors duration-200 text-sm">
              Terms
            </a>
            <a href="#" className="text-slate-400 hover:text-slate-300 transition-colors duration-200 text-sm">
              Privacy
            </a>
            <a href="#" className="text-slate-400 hover:text-slate-300 transition-colors duration-200 text-sm">
              Contact
            </a>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;