import React from 'react';
import Button from './Button';

const ErrorCard = ({ 
  title = "Request Failed", 
  message = "We encountered an issue communicating with the service.", 
  onRetry, 
  onBack, 
  className = "" 
}) => {
  return (
    <div className={`glassmorphism p-8 rounded-2xl max-w-md w-full text-center space-y-5 shadow-2xl ${className}`}>
      <div className="text-4xl">⚠️</div>
      <div className="space-y-2">
        <h4 className="text-lg font-bold text-slate-200">{title}</h4>
        <p className="text-xs text-slate-400 leading-relaxed">{message}</p>
      </div>
      <div className="flex justify-center gap-3 pt-2">
        {onBack && (
          <Button variant="secondary" onClick={onBack} className="text-xs">
            Go Back
          </Button>
        )}
        {onRetry && (
          <Button variant="primary" onClick={onRetry} className="text-xs">
            Try Again
          </Button>
        )}
      </div>
    </div>
  );
};

export default ErrorCard;
