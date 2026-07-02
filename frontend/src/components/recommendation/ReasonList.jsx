import React from 'react';

const ReasonList = ({ strongMatches = [], tradeoffs = [] }) => {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2 border-t border-slate-900">
      {/* Strong Matches List */}
      <div className="space-y-2">
        <h6 className="text-[10px] font-extrabold text-emerald-400 uppercase tracking-wider">Key Strengths</h6>
        <ul className="space-y-1">
          {strongMatches.map((reason, index) => (
            <li key={index} className="flex items-start text-xs text-slate-300">
              <span className="text-emerald-500 mr-1.5 select-none font-bold">✓</span>
              <span>{reason}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Trade-offs List */}
      <div className="space-y-2">
        <h6 className="text-[10px] font-extrabold text-amber-400 uppercase tracking-wider">Important Trade-offs</h6>
        <ul className="space-y-1">
          {tradeoffs.map((reason, index) => (
            <li key={index} className="flex items-start text-xs text-slate-300">
              <span className="text-amber-500 mr-1.5 select-none font-bold">⚠</span>
              <span>{reason}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default ReasonList;
