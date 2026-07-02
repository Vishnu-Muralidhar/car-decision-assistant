import React from 'react'
import { useNavigate } from 'react-router-dom'
import Button from '../components/common/Button'
import PageContainer from '../components/layout/PageContainer'

function Home() {
  const navigate = useNavigate()

  return (
    <PageContainer>
      <div className="max-w-3xl text-center space-y-8 my-auto">
        <h1 className="text-4xl sm:text-6xl font-extrabold tracking-tight bg-gradient-to-r from-blue-500 via-indigo-500 to-purple-500 bg-clip-text text-transparent pb-1">
          AI-Powered Car Decision Assistant
        </h1>
        <p className="text-base sm:text-lg text-slate-400 max-w-2xl mx-auto leading-relaxed">
          Find your perfect vehicle matching your exact preferences. Our engine combines deterministic scoring with AI narrative explanations to help you choose with confidence.
        </p>
        
        <div className="glassmorphism p-6 rounded-2xl shadow-xl text-left max-w-lg mx-auto">
          <h3 className="text-base font-bold text-slate-200 mb-3">Product Philosophy</h3>
          <ul className="text-xs sm:text-sm text-slate-300 space-y-3 list-disc list-inside">
            <li><strong>Deterministic Engine:</strong> Scoring is transparent, reproducible, and mathematically grounded.</li>
            <li><strong>Explainable AI:</strong> Large Language Models generate narratives explaining decisions but do not make them.</li>
            <li><strong>Privacy First:</strong> Fully client-safe parameters and lightweight, local-ready orchestration.</li>
          </ul>
        </div>

        <div className="pt-4">
          <Button
            id="btn-start-wizard"
            onClick={() => navigate('/decision')}
            className="px-8 py-4 rounded-xl text-base"
          >
            Start Decision Wizard
          </Button>
        </div>
      </div>
    </PageContainer>
  )
}

export default Home
