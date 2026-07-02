import React from 'react';
import Progress from '../common/Progress';

const ScoreVisualizer = ({ breakdown }) => {
  const categories = [
    { key: "budget_match", label: "Budget Match", max: 20, suffix: " / 20" },
    { key: "safety", label: "Safety rating", max: 25, suffix: " / 25" },
    { key: "mileage", label: "Mileage rating", max: 15, suffix: " / 15" },
    { key: "maintenance", label: "Maintenance rating", max: 15, suffix: " / 15" },
    { key: "performance", label: "Engine performance", max: 10, suffix: " / 10" },
    { key: "usage_match", label: "Usage fit", max: 15, suffix: " / 15" },
  ];

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 gap-x-6 gap-y-3">
      {categories.map((cat) => (
        <Progress
          key={cat.key}
          value={breakdown[cat.key]}
          max={cat.max}
          label={cat.label}
          suffix={cat.suffix}
        />
      ))}
    </div>
  );
};

export default ScoreVisualizer;
