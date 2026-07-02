import React, { useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';

import PageContainer from '../components/layout/PageContainer';
import Spinner from '../components/common/Spinner';
import ErrorCard from '../components/common/ErrorCard';
import Button from '../components/common/Button';
import { useApi } from '../hooks/useApi';
import { getCarDetails } from '../services/api';
import { formatPrice } from '../utils/formatters';

function CarDetails() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { data: car, loading, error, execute } = useApi(getCarDetails);

  useEffect(() => {
    if (id) {
      execute(id);
    }
  }, [id, execute]);

  if (loading) {
    return (
      <PageContainer>
        <Spinner size="lg" label="Retrieving vehicle technical specifications..." />
      </PageContainer>
    );
  }

  if (error) {
    return (
      <PageContainer>
        <ErrorCard
          title="Failed to Load Details"
          message={error}
          onRetry={() => execute(id)}
          onBack={() => navigate(-1)}
        />
      </PageContainer>
    );
  }

  if (!car) return null;

  // Split semicolon lists from seeder fields
  const prosList = car.pros ? car.pros.split(';') : [];
  const consList = car.cons ? car.cons.split(';') : [];

  return (
    <PageContainer>
      <div className="max-w-4xl w-full space-y-6 my-auto">
        {/* Header navigation bar */}
        <div className="flex items-center gap-4">
          <Button variant="secondary" onClick={() => navigate(-1)} className="px-4 py-2 text-xs">
            &larr; Back
          </Button>
          <div>
            <h2 className="text-2xl sm:text-3xl font-bold text-slate-100">{car.make} {car.model}</h2>
            <p className="text-xs text-slate-400 mt-0.5">{car.variant} &bull; {car.body_type}</p>
          </div>
        </div>

        <div className="border-t border-slate-900"></div>

        {/* Specs Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {/* Card 1: Core details */}
          <div className="glassmorphism p-6 rounded-2xl space-y-4">
            <h5 className="text-xs font-bold text-slate-200 uppercase tracking-wider border-b border-slate-900 pb-2">Core Metrics</h5>
            <div className="space-y-3 text-xs">
              <div className="flex justify-between"><span className="text-slate-400">Price</span><span className="font-bold text-slate-100">{formatPrice(car.price)}</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Fuel Type</span><span className="font-bold text-slate-100">{car.fuel_type}</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Transmission</span><span className="font-bold text-slate-100">{car.transmission}</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Mileage</span><span className="font-bold text-slate-100">{car.mileage_kmpl} kmpl</span></div>
              <div className="flex justify-between">
                <span className="text-slate-400">Safety Rating</span>
                <span className="font-bold text-blue-400">
                  {"★".repeat(car.safety_rating)}{"☆".repeat(5 - car.safety_rating)}
                </span>
              </div>
            </div>
          </div>

          {/* Card 2: Engine Performance */}
          <div className="glassmorphism p-6 rounded-2xl space-y-4">
            <h5 className="text-xs font-bold text-slate-200 uppercase tracking-wider border-b border-slate-900 pb-2">Performance</h5>
            <div className="space-y-3 text-xs">
              <div className="flex justify-between"><span className="text-slate-400">Engine Size</span><span className="font-bold text-slate-100">{car.engine_cc} cc</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Max Power</span><span className="font-bold text-slate-100">{car.power_bhp} BHP</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Max Torque</span><span className="font-bold text-slate-100">{car.torque_nm} Nm</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Ground Clearance</span><span className="font-bold text-slate-100">{car.ground_clearance} mm</span></div>
            </div>
          </div>

          {/* Card 3: Comfort & Usability */}
          <div className="glassmorphism p-6 rounded-2xl space-y-4">
            <h5 className="text-xs font-bold text-slate-200 uppercase tracking-wider border-b border-slate-900 pb-2">Utility & Cost</h5>
            <div className="space-y-3 text-xs">
              <div className="flex justify-between"><span className="text-slate-400">Seating Capacity</span><span className="font-bold text-slate-100">{car.seating_capacity} Seats</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Boot Space</span><span className="font-bold text-slate-100">{car.boot_space} L</span></div>
              <div className="flex justify-between"><span className="text-slate-400">Maintenance Rating</span><span className="font-bold text-slate-100">{car.maintenance_score} / 10</span></div>
            </div>
          </div>
        </div>

        {/* Review Summary */}
        <div className="glassmorphism p-6 rounded-2xl space-y-2">
          <h5 className="text-xs font-bold text-slate-200 uppercase tracking-wider border-b border-slate-900 pb-1.5">Review Summary</h5>
          <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">{car.review_summary}</p>
        </div>

        {/* Pros & Cons List */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
          <div className="glassmorphism p-6 rounded-2xl space-y-3">
            <h5 className="text-xs font-bold text-emerald-450 uppercase tracking-wider border-b border-slate-900 pb-1.5">Pros</h5>
            <ul className="space-y-1.5 text-xs text-slate-300">
              {prosList.map((item, idx) => (
                <li key={idx} className="flex items-start">
                  <span className="text-emerald-500 mr-2 font-bold select-none">&bull;</span>
                  <span>{item}</span>
                </li>
              ))}
            </ul>
          </div>
          <div className="glassmorphism p-6 rounded-2xl space-y-3">
            <h5 className="text-xs font-bold text-amber-500 uppercase tracking-wider border-b border-slate-900 pb-1.5">Cons</h5>
            <ul className="space-y-1.5 text-xs text-slate-300">
              {consList.map((item, idx) => (
                <li key={idx} className="flex items-start">
                  <span className="text-amber-500 mr-2 font-bold select-none">&bull;</span>
                  <span>{item}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Ownership Notes */}
        <div className="glassmorphism p-6 rounded-2xl space-y-2">
          <h5 className="text-xs font-bold text-slate-200 uppercase tracking-wider border-b border-slate-900 pb-1.5">Ownership Verdict</h5>
          <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">{car.ownership_notes}</p>
        </div>
      </div>
    </PageContainer>
  );
}

export default CarDetails;
