import React from 'react';

const Input = React.forwardRef(({ 
  label, 
  error, 
  className = "", 
  id, 
  type = "text", 
  ...props 
}, ref) => {
  return (
    <div className={`w-full flex flex-col space-y-1.5 ${className}`}>
      {label && (
        <label className="text-sm font-semibold text-slate-300" htmlFor={id}>
          {label}
        </label>
      )}
      <input
        ref={ref}
        id={id}
        type={type}
        className={`bg-slate-900/80 border ${error ? 'border-red-500/60 focus:ring-red-500' : 'border-slate-800 focus:ring-blue-500'} text-slate-100 placeholder-slate-650 px-4 py-3 rounded-xl focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-offset-slate-950 transition-all text-sm`}
        {...props}
      />
      {error && (
        <span className="text-xs text-red-400 font-semibold">{error}</span>
      )}
    </div>
  );
});

Input.displayName = "Input";

export default Input;
