import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

import PageContainer from '../components/layout/PageContainer';
import FormSteps from '../components/wizard/FormSteps';
import UsageCard from '../components/wizard/UsageCard';
import PrioritySlider from '../components/wizard/PrioritySlider';
import Input from '../components/common/Input';
import Button from '../components/common/Button';

// 1. Zod Form Validation Schemas
const wizardSchema = z.object({
  budget: z.preprocess(
    (val) => (val === "" ? undefined : Number(val)),
    z.number({ required_error: "Budget is required" })
      .gt(0, "Budget must be greater than 0")
  ),
  fuel_type: z.string({ required_error: "Fuel type is required" }).min(1, "Please select a fuel type"),
  body_type: z.string().optional(),
  transmission: z.string().optional(),
  primary_usage: z.string().min(1, "Please select a primary usage scenario"),
  priorities: z.object({
    safety: z.number().min(1).max(5),
    mileage: z.number().min(1).max(5),
    maintenance: z.number().min(1).max(5),
    performance: z.number().min(1).max(5),
    features: z.number().min(1).max(5),
  })
});

const defaultValues = {
  budget: "",
  fuel_type: "",
  body_type: "",
  transmission: "",
  primary_usage: "",
  priorities: {
    safety: 3,
    mileage: 3,
    maintenance: 3,
    performance: 3,
    features: 3,
  }
};

function DecisionWizard() {
  const navigate = useNavigate();
  const [step, setStep] = useState(1);

  const {
    register,
    handleSubmit,
    control,
    setValue,
    watch,
    trigger,
    formState: { errors }
  } = useForm({
    resolver: zodResolver(wizardSchema),
    defaultValues,
    mode: "onChange"
  });

  const selectedFuel = watch("fuel_type");
  const selectedUsage = watch("primary_usage");

  // Step validation helpers
  const handleNextStep = async () => {
    let isValid = false;
    if (step === 1) {
      isValid = await trigger(["budget", "fuel_type", "body_type", "transmission"]);
    } else if (step === 2) {
      isValid = await trigger(["primary_usage"]);
    }

    if (isValid) {
      setStep((prev) => prev + 1);
    }
  };

  const handlePrevStep = () => {
    setStep((prev) => prev - 1);
  };

  const onSubmit = (data) => {
    // Convert empty select strings to undefined for clean backend filters
    const payload = {
      ...data,
      body_type: data.body_type === "" ? undefined : data.body_type,
      transmission: data.transmission === "" ? undefined : data.transmission,
    };
    // Navigate and lift state via router location state
    navigate('/results', { state: { preferences: payload } });
  };

  const usageOptions = [
    { value: "Family", label: "Family Trips", icon: "👨‍👩‍👧‍👦", description: "Prioritizes high seating capacity, safety scores, and generous boot space." },
    { value: "Daily Commute", label: "Daily Commute", icon: "🏢", description: "Prioritizes high fuel mileage, compact parking sizes, and automatic gearboxes." },
    { value: "Highway", label: "Highway Touring", icon: "🛣️", description: "Prioritizes engine power (BHP), high-speed stability, and high ground clearance." },
    { value: "Weekend", label: "Weekend Outings", icon: "🏕️", description: "Prioritizes utility, rugged builds, high ground clearance, and features." }
  ];

  return (
    <PageContainer>
      <div className="max-w-2xl w-full glassmorphism p-6 sm:p-8 rounded-3xl shadow-2xl space-y-6">
        {/* Stepper Header */}
        <FormSteps currentStep={step} />

        <div className="border-t border-slate-900"></div>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
          {/* STEP 1: Core parameters */}
          {step === 1 && (
            <div className="space-y-5 animate-fadeIn">
              <Input
                id="input-budget"
                label="Target Budget (INR in absolute Rupees)"
                type="number"
                placeholder="e.g. 1500000 (for ₹15 Lakh)"
                error={errors.budget?.message}
                {...register("budget")}
              />

              <div className="space-y-2">
                <label className="text-sm font-semibold text-slate-300">Fuel Type Choice</label>
                <div className="grid grid-cols-2 gap-3">
                  {["Petrol", "Diesel", "EV", "CNG"].map((fuel) => (
                    <label
                      key={fuel}
                      className={`flex items-center justify-center p-3 rounded-xl border text-sm font-bold cursor-pointer transition-all ${
                        selectedFuel === fuel
                          ? "border-blue-500 bg-blue-950/20 text-blue-400"
                          : "border-slate-900 bg-slate-900/30 hover:border-slate-800 text-slate-300"
                      }`}
                    >
                      <input
                        type="radio"
                        value={fuel}
                        className="sr-only"
                        {...register("fuel_type")}
                      />
                      {fuel}
                    </label>
                  ))}
                </div>
                {errors.fuel_type && (
                  <span className="text-xs text-red-400 font-semibold">{errors.fuel_type.message}</span>
                )}
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div className="flex flex-col space-y-1.5">
                  <label className="text-sm font-semibold text-slate-300" htmlFor="select-body">
                    Body Style (Optional)
                  </label>
                  <select
                    id="select-body"
                    className="bg-slate-900 border border-slate-800 text-slate-100 px-4 py-3 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all text-sm cursor-pointer"
                    {...register("body_type")}
                  >
                    <option value="">Any Body Type</option>
                    <option value="SUV">SUV</option>
                    <option value="Sedan">Sedan</option>
                    <option value="Hatchback">Hatchback</option>
                  </select>
                </div>

                <div className="flex flex-col space-y-1.5">
                  <label className="text-sm font-semibold text-slate-300" htmlFor="select-transmission">
                    Gearbox (Optional)
                  </label>
                  <select
                    id="select-transmission"
                    className="bg-slate-900 border border-slate-800 text-slate-100 px-4 py-3 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all text-sm cursor-pointer"
                    {...register("transmission")}
                  >
                    <option value="">Any Transmission</option>
                    <option value="Manual">Manual</option>
                    <option value="Automatic">Automatic</option>
                  </select>
                </div>
              </div>
            </div>
          )}

          {/* STEP 2: Usage scenario */}
          {step === 2 && (
            <div className="space-y-4 animate-fadeIn">
              <label className="text-sm font-semibold text-slate-300">How do you plan to use this vehicle?</label>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {usageOptions.map((opt) => (
                  <UsageCard
                    key={opt.value}
                    value={opt.value}
                    label={opt.label}
                    icon={opt.icon}
                    description={opt.description}
                    active={selectedUsage === opt.value}
                    onClick={() => setValue("primary_usage", opt.value, { shouldValidate: true })}
                  />
                ))}
              </div>
              {errors.primary_usage && (
                <span className="text-xs text-red-400 font-semibold block">{errors.primary_usage.message}</span>
              )}
            </div>
          )}

          {/* STEP 3: Sliders */}
          {step === 3 && (
            <div className="space-y-4 animate-fadeIn">
              <label className="text-sm font-semibold text-slate-300">Specify priority ratings for scoring details</label>
              
              <div className="space-y-1">
                {["safety", "mileage", "maintenance", "performance", "features"].map((key) => (
                  <Controller
                    key={key}
                    name={`priorities.${key}`}
                    control={control}
                    render={({ field }) => (
                      <PrioritySlider
                        value={field.value}
                        onChange={field.onChange}
                        label={key.charAt(0).toUpperCase() + key.slice(1)}
                        description={`Rate the importance of ${key} matching in your scores.`}
                      />
                    )}
                  />
                ))}
              </div>
            </div>
          )}

          {/* Actions Footer */}
          <div className="flex justify-between items-center pt-4 border-t border-slate-900">
            {step > 1 ? (
              <Button variant="secondary" onClick={handlePrevStep}>
                Go Back
              </Button>
            ) : (
              <Button variant="secondary" onClick={() => navigate('/')}>
                Back to Home
              </Button>
            )}

            {step < 3 ? (
              <Button variant="primary" onClick={handleNextStep}>
                Next Step
              </Button>
            ) : (
              <Button id="btn-submit-wizard" type="submit" variant="primary">
                Get Shortlist Report
              </Button>
            )}
          </div>
        </form>
      </div>
    </PageContainer>
  );
}

export default DecisionWizard;
