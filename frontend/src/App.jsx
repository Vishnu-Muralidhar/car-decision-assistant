import React, { Suspense, lazy } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Header from './components/layout/Header'
import Footer from './components/layout/Footer'
import Spinner from './components/common/Spinner'

// Lazy load pages for lightweight memory footprint
const Home = lazy(() => import('./pages/Home'))
const DecisionWizard = lazy(() => import('./pages/DecisionWizard'))
const Recommendations = lazy(() => import('./pages/Recommendations'))
const CarDetails = lazy(() => import('./pages/CarDetails'))
const NotFound = lazy(() => import('./pages/NotFound'))

function App() {
  return (
    <Router>
      <div className="flex flex-col min-h-screen bg-slate-950 text-slate-100">
        {/* Navigation bar */}
        <Header />

        {/* Suspense wrapper with lazy-loading loader */}
        <main className="flex-grow flex flex-col justify-center items-center">
          <Suspense fallback={
            <div className="min-h-[calc(100vh-8rem)] flex items-center justify-center">
              <Spinner size="lg" label="Loading view resource bundle..." />
            </div>
          }>
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/decision" element={<DecisionWizard />} />
              <Route path="/results" element={<Recommendations />} />
              <Route path="/cars/:id" element={<CarDetails />} />
              <Route path="*" element={<NotFound />} />
            </Routes>
          </Suspense>
        </main>

        {/* Footer */}
        <Footer />
      </div>
    </Router>
  )
}

export default App
