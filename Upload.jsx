import { useRef, useState } from 'react'

const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000'

export default function Upload({ setResult, setLoading }) {
  const inputRef = useRef(null)
  const [file, setFile] = useState(null)
  const [error, setError] = useState('')

  const pickFile = () => inputRef.current?.click()

  const onFileChange = (e) => {
    const f = e.target.files?.[0]
    setFile(f || null)
    setError('')
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!file) return
    setLoading(true)
    setError('')

    const formData = new FormData()
    formData.append('image', file)

    try {
      const res = await fetch(`${API_URL}/detect`, { method: 'POST', body: formData })
      const data = await res.json()
      setResult(data)
    } catch {
      setError('Backend not reachable. Is Flask running on port 5000?')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-xl mx-auto">
      <div className="rounded-2xl border border-white/15 bg-white/10 backdrop-blur-xl shadow-2xl p-8">
        <h2 className="text-2xl font-semibold mb-2">Upload a night sky photo</h2>
        <p className="text-white/70 mb-6">
          Tip: use a high-contrast image where stars are bright and the sky is dark.
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <input
            ref={inputRef}
            type="file"
            accept="image/*"
            onChange={onFileChange}
            className="hidden"
          />

          <div className="flex flex-col sm:flex-row gap-3 items-stretch">
            <button
              type="button"
              onClick={pickFile}
              className="px-5 py-3 rounded-xl bg-white/10 hover:bg-white/15 border border-white/15 transition"
            >
              Choose image
            </button>

            <div className="flex-1 px-4 py-3 rounded-xl bg-black/20 border border-white/10 text-white/80 overflow-hidden text-ellipsis whitespace-nowrap">
              {file ? file.name : 'No file selected'}
            </div>

            <button
              type="submit"
              disabled={!file}
              className="px-5 py-3 rounded-xl font-semibold bg-gradient-to-r from-cyan-400 to-blue-500 text-black disabled:opacity-40 disabled:cursor-not-allowed transition"
            >
              Detect
            </button>
          </div>

          {error && (
            <div className="rounded-xl border border-red-500/30 bg-red-500/15 p-3 text-red-100">
              {error}
            </div>
          )}
        </form>
      </div>
    </div>
  )
}
