import React from 'react';

const UsageCard = ({ 
  value, 
  label, 
  description, 
  icon, 
  active, 
  onClick 
}) => {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`p-5 rounded-2xl text-left border transition-all duration-200 flex flex-col space-y-2 cursor-pointer w-full focus:outline-none focus:ring-2 focus:ring-blue-500/50 ${
        active
          ? "border-blue-500 bg-blue-950/20 shadow-lg shadow-blue-500/5"
          : "border-slate-900 bg-slate-900/30 hover:border-slate-800"
      }`}
    >
      <div className="text-2xl">{icon}</div>
      <div className="space-y-1">
        <h5 className={`font-bold text-sm ${active ? "text-blue-400" : "text-slate-200"}`}>{label}</h5>
        <p className="text-[11px] text-slate-400 leading-normal">{description}</p>
      </div>
    </button>
  );
};

export default UsageCard;
