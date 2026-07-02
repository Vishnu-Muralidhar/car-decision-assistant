import React, { useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';

import PageContainer from '../components/layout/PageContainer';
import RecommendationCard from '../components/recommendation/RecommendationCard';
import Spinner from '../components/common/Spinner';
import ErrorCard from '../components/common/ErrorCard';
import Button from '../components/common/Button';
import { useApi } from '../hooks/useApi';
import { getRecommendations } from '../services/api';

function Recommendations() {
  const location = useLocation();
  const navigate = useNavigate();
  const preferences = location.state?.preferences;

  // Setup the API execution hook
  const { data, loading, error, execute } = useApi(getRecommendations);

  useEffect(() => {
    if (preferences) {
      execute(preferences);
    }
  }, [preferences, execute]);

  // Handle lack of wizard input routing state
  if (!preferences) {
    return (
      <PageContainer>
        <ErrorCard
          title="Missing Inputs"
          message="No configuration preferences were found. Please complete the Decision Wizard first."
          onBack={() => navigate('/decision')}
        />
      </PageContainer>
    );
  }

  if (loading) {
    return (
      <PageContainer>
        <Spinner size="lg" label="Analyzing your preferences & scoring candidates..." />
      </PageContainer>
    );
  }

  if (error) {
    return (
      <PageContainer>
        <ErrorCard
          title="Recommendation Failed"
          message={error}
          onRetry={() => execute(preferences)}
          onBack={() => navigate('/decision')}
        />
      </PageContainer>
    );
  }

  const shortlist = data?.recommendations || [];

  return (
    <PageContainer>
      <div className="max-w-4xl w-full space-y-6 my-auto">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div>
            <h2 className="text-3xl font-bold text-slate-100">Your Recommended Cars</h2>
            <p className="text-sm text-slate-400 mt-1">
              Deterministic results matches sorted by overall priorities match score.
            </p>
          </div>
          <Button
            variant="secondary"
            onClick={() => navigate('/decision')}
            className="self-start text-xs"
          >
            Adjust Preferences
          </Button>
        </div>

        <div className="border-t border-slate-900"></div>

        {shortlist.length > 0 ? (
          <div className="space-y-6">
            {shortlist.map((car, idx) => (
              <RecommendationCard
                key={car.id}
                car={car}
                rank={idx + 1}
              />
            ))}
          </div>
        ) : (
          <div className="glassmorphism p-10 rounded-2xl text-center space-y-4">
            <div className="text-3xl">🚗</div>
            <h4 className="text-lg font-bold text-slate-300">No Candidates Found</h4>
            <p className="text-xs text-slate-500 max-w-sm mx-auto">
              We couldn't find any vehicles matching your budget or specs (e.g. body/transmission). Try increasing your budget limit or broadening your parameters.
            </p>
            <Button variant="primary" onClick={() => navigate('/decision')} className="text-xs">
              Go Back to Wizard
            </Button>
          </div>
        )}
      </div>
    </PageContainer>
  );
}

export default Recommendations;
