import React from 'react';

const Spinner = ({ size = "md", className = "", label }) => {
  const sizes = {
    sm: "h-5 w-5 border-2",
    md: "h-8 w-8 border-2",
    lg: "h-12 w-12 border-3",
  };

  return (
    <div className={`flex flex-col justify-center items-center space-y-3 ${className}`}>
      <div
        className={`animate-spin rounded-full border-slate-800 border-t-blue-500 ${sizes[size]}`}
      />
      {label && <p className="text-xs font-semibold text-slate-500 tracking-wide">{label}</p>}
    </div>
  );
};

export default Spinner;
