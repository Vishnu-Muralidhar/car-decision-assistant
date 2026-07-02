import React from 'react';

const PrioritySlider = ({ 
  value, 
  onChange, 
  label, 
  description 
}) => {
  return (
    <div className="space-y-2 py-2">
      <div className="flex justify-between items-center">
        <div>
          <h5 className="text-sm font-bold text-slate-200">{label}</h5>
          <p className="text-[11px] text-slate-450">{description}</p>
        </div>
        <span className="text-xs font-black text-blue-400 bg-blue-950/40 border border-blue-900 px-3 py-1 rounded-md">
          {value}
        </span>
      </div>
      <input
        type="range"
        min="1"
        max="5"
        value={value}
        onChange={(e) => onChange(parseInt(e.target.value))}
        className="w-full h-1 bg-slate-900 border border-slate-850 rounded-lg appearance-none cursor-pointer accent-blue-500"
      />
      <div className="flex justify-between text-[9px] text-slate-500 font-bold uppercase tracking-wider">
        <span>Low</span>
        <span>High</span>
      </div>
    </div>
  );
};

export default PrioritySlider;
