import React from 'react'
import { useNavigate } from 'react-router-dom'
import Button from '../components/common/Button'
import PageContainer from '../components/layout/PageContainer'

function NotFound() {
  const navigate = useNavigate()

  return (
    <PageContainer>
      <div className="max-w-md text-center space-y-5 my-auto">
        <h3 className="text-7xl font-extrabold text-slate-850 select-none">404</h3>
        <h4 className="text-xl font-bold text-slate-200">Page Not Found</h4>
        <p className="text-xs text-slate-400">
          The route you requested could not be resolved. Let's get you back on track.
        </p>
        <div>
          <Button onClick={() => navigate('/')} variant="primary">
            Return to Landing
          </Button>
        </div>
      </div>
    </PageContainer>
  )
}

export default NotFound
