import React from 'react';

const Progress = ({ 
  value, 
  max = 100, 
  label, 
  suffix = "", 
  className = "" 
}) => {
  const percentage = Math.min(100, Math.max(0, (Number(value) / Number(max)) * 100));

  return (
    <div className={`w-full space-y-1 ${className}`}>
      {(label || suffix) && (
        <div className="flex justify-between text-xs font-semibold text-slate-400">
          <span>{label}</span>
          <span>{value}{suffix}</span>
        </div>
      )}
      <div className="w-full bg-slate-900 rounded-full h-2 overflow-hidden border border-slate-850">
        <div
          className="bg-gradient-to-r from-blue-600 to-indigo-500 h-full rounded-full transition-all duration-500 ease-out"
          style={{ width: `${percentage}%` }}
        />
      </div>
    </div>
  );
};

export default Progress;
