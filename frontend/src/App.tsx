import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import AssistantForm from './components/AssistantForm'
import ChatWindow from './components/ChatWindow'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Routes>
          <Route path="/" element={<AssistantForm />} />
          <Route path="/chat/:assistantId" element={<ChatWindow />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </div>
    </Router>
  )
}

export default App

