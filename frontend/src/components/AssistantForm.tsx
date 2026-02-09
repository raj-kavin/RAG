import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import axios from 'axios'

interface FormData {
  name: string
  description: string
  files: FileList | null
}

function AssistantForm() {
  const navigate = useNavigate()
  const [formData, setFormData] = useState<FormData>({
    name: '',
    description: '',
    files: null,
  })
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: value }))
  }

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData(prev => ({ ...prev, files: e.target.files }))
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setLoading(true)

    if (!formData.name || !formData.description) {
      setError('Please fill in all required fields')
      setLoading(false)
      return
    }

    if (!formData.files || formData.files.length === 0) {
      setError('Please upload at least one document')
      setLoading(false)
      return
    }

    try {
      const formDataToSend = new FormData()
      formDataToSend.append('name', formData.name)
      formDataToSend.append('description', formData.description)
      
      Array.from(formData.files).forEach((file) => {
        formDataToSend.append('files', file)
      })

      const response = await axios.post('/api/assistants', formDataToSend, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })

      // Navigate to chat window with assistant ID
      navigate(`/chat/${response.data.assistant_id}`)
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to create assistant. Please try again.')
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-2xl w-full space-y-8 bg-white p-8 rounded-xl shadow-lg">
        <div>
          <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
            Create Your AI Assistant
          </h2>
          <p className="mt-2 text-center text-sm text-gray-600">
            Upload documents and create a personalized assistant
          </p>
        </div>
        
        <form className="mt-8 space-y-6" onSubmit={handleSubmit}>
          {error && (
            <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded relative">
              {error}
            </div>
          )}

          <div className="space-y-4">
            <div>
              <label htmlFor="name" className="block text-sm font-medium text-gray-700">
                Assistant Name <span className="text-red-500">*</span>
              </label>
              <input
                id="name"
                name="name"
                type="text"
                required
                value={formData.name}
                onChange={handleInputChange}
                className="mt-1 appearance-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-md focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 focus:z-10 sm:text-sm"
                placeholder="e.g., My Document Assistant"
                autoComplete='off'
              />
            </div>

            <div>
              <label htmlFor="description" className="block text-sm font-medium text-gray-700">
                Description <span className="text-red-500">*</span>
              </label>
              <textarea
                id="description"
                name="description"
                required
                rows={4}
                value={formData.description}
                onChange={handleInputChange}
                className="mt-1 appearance-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-md focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 focus:z-10 sm:text-sm"
                placeholder="Describe what this assistant will help with..."
                autoComplete='off'
              />
            </div>

            <div>
              <label htmlFor="files" className="block text-sm font-medium text-gray-700">
                Documents <span className="text-red-500">*</span>
              </label>
              <input
                id="files"
                name="files"
                type="file"
                multiple
                required
                onChange={handleFileChange}
                accept=".pdf,.txt,.md,.doc,.docx"
                className="mt-1 block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-md file:border-0 file:text-sm file:font-semibold file:bg-indigo-50 file:text-indigo-700 hover:file:bg-indigo-100"
              />
              <p className="mt-1 text-xs text-gray-500">
                Supported formats: PDF, TXT, MD, DOC, DOCX
              </p>
            </div>
          </div>

          <div>
            <button
              type="submit"
              disabled={loading}
              className="group relative w-full flex justify-center py-2 px-4 border border-transparent text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Creating Assistant...' : 'Create Assistant'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default AssistantForm

