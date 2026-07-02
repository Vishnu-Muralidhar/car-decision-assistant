import React from 'react';
import { useNavigate } from 'react-router-dom';
import { formatPrice } from '../../utils/formatters';
import ScoreVisualizer from './ScoreVisualizer';
import ReasonList from './ReasonList';
import Button from '../common/Button';

const RecommendationCard = ({ car, rank }) => {
  const navigate = useNavigate();

  // Deterministically derive confidence badge from the match score
  const getConfidenceBadge = (score) => {
    const val = Number(score);
    if (val >= 80) {
      return {
        label: "High Confidence Match",
        classes: "bg-emerald-950/80 text-emerald-400 border-emerald-900/60"
      };
    }
    if (val >= 60) {
      return {
        label: "Medium Confidence Match",
        classes: "bg-amber-950/80 text-amber-400 border-amber-900/60"
      };
    }
    return {
      label: "Low Confidence Match",
      classes: "bg-rose-950/80 text-rose-400 border-rose-900/60"
    };
  };

  const confidence = getConfidenceBadge(car.overall_score);

  return (
    <div className="glassmorphism p-6 rounded-2xl shadow-xl space-y-4 hover:border-slate-800 transition-all duration-300">
      {/* Top specifications header */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div className="space-y-1.5">
          <div className="flex flex-wrap items-center gap-2.5">
            <span className="text-xs font-black px-2.5 py-1 rounded-md bg-blue-950 text-blue-400 border border-blue-900 select-none">
              Rank #{rank}
            </span>
            <span className={`text-[10px] font-bold px-2 py-0.5 rounded border ${confidence.classes} select-none`}>
              {confidence.label}
            </span>
            <h4 className="text-lg font-bold text-slate-100 w-full sm:w-auto">{car.make} {car.model}</h4>
          </div>
          <p className="text-xs text-slate-400">
            {car.variant} &bull; {car.body_type} &bull; {car.fuel_type} &bull; {car.transmission}
          </p>
        </div>

        {/* Price and Score badges */}
        <div className="flex items-center gap-6">
          <div className="text-left sm:text-right">
            <div className="text-sm font-extrabold text-slate-200">{formatPrice(car.price)}</div>
            <div className="text-[10px] text-slate-500 font-bold uppercase tracking-wider">Estimated Price</div>
          </div>
          <div className="text-left sm:text-right">
            <div className="text-2xl font-black text-blue-400">{car.overall_score}</div>
            <div className="text-[10px] text-slate-500 font-bold uppercase tracking-wider">Match Score</div>
          </div>
        </div>
      </div>

      {/* Progress Bars */}
      <div className="pt-2 border-t border-slate-900">
        <ScoreVisualizer breakdown={car.score_breakdown} />
      </div>

      {/* Dynamic AI Explanation Area */}
      <div className="bg-slate-950/40 p-4 rounded-xl border border-slate-900/60 text-xs text-slate-350">
        <h5 className="font-extrabold text-[9px] text-blue-400 uppercase tracking-wider mb-1.5 select-none">AI Match Explanation</h5>
        {car.ai_explanation ? (
          <p className="leading-relaxed">{car.ai_explanation}</p>
        ) : (
          <div className="flex items-center gap-2 text-slate-500 animate-pulse italic py-0.5">
            <span className="inline-block animate-spin text-[10px]">⚙️</span>
            <span>Preparing personalized explanation...</span>
          </div>
        )}
      </div>

      {/* Reason Lists */}
      <ReasonList
        strongMatches={car.decision_reason.strong_matches}
        tradeoffs={car.decision_reason.tradeoffs}
      />

      {/* Actions */}
      <div className="flex justify-end pt-2">
        <Button
          variant="secondary"
          onClick={() => navigate(`/cars/${car.id}`)}
          className="text-xs px-4 py-2"
        >
          View Full Specifications
        </Button>
      </div>
    </div>
  );
};

export default RecommendationCard;
