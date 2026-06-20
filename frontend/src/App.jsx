import { Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Home from './pages/Home'
import Analyze from './pages/Analyze'
import Result from './pages/Result'
import Dashboard from './pages/Dashboard'
import History from './pages/History'

export default function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <main className="container mx-auto px-4 py-6 max-w-5xl">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/analyze" element={<Analyze />} />
          <Route path="/result/:id" element={<Result />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/history/:phone" element={<History />} />
        </Routes>
      </main>
    </div>
  )
}
