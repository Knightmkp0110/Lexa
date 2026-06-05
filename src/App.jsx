import { Analytics } from '@vercel/analytics/react';
import './App.css'

function App() {
  return (
    <>
      <div className="min-h-screen bg-gray-100 flex items-center justify-center">
        <div className="bg-white p-8 rounded-lg shadow-md">
          <h1 className="text-3xl font-bold text-gray-800 mb-4">
            Welcome to Lexa
          </h1>
          <p className="text-gray-600">
            React + Vite with Vercel Analytics configured
          </p>
        </div>
      </div>
      <Analytics />
    </>
  )
}

export default App
