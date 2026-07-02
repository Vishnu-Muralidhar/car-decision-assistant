import React from 'react';

const FormSteps = ({ currentStep, totalSteps = 3 }) => {
  const steps = [
    { label: "Core Parameters" },
    { label: "Usage Model" },
    { label: "Priority Weights" },
  ];

  return (
    <div className="w-full space-y-3">
      <div className="flex justify-between items-center text-xs font-semibold text-slate-400">
        <span>Step {currentStep} of {totalSteps}</span>
        <span className="text-blue-400">{steps[currentStep - 1].label}</span>
      </div>
      <div className="flex gap-2 h-1 w-full">
        {Array.from({ length: totalSteps }).map((_, index) => (
          <div
            key={index}
            className={`h-full flex-grow rounded-full transition-all duration-350 ${
              index + 1 <= currentStep ? "bg-blue-500" : "bg-slate-900 border border-slate-850"
            }`}
          />
        ))}
      </div>
    </div>
  );
};

export default FormSteps;
