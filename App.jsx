import { useState } from 'react'
import Upload from './components/Upload'
import Result from './components/Result'

export default function App() {
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  return (
    <div className="min-h-screen relative">
      <div className="stars" />

      <div className="relative z-10">
        <header className="max-w-6xl mx-auto px-6 pt-10 pb-6">
          <h1 className="text-4xl sm:text-5xl font-extrabold tracking-tight">
            <span className="bg-gradient-to-r from-cyan-200 via-white to-blue-200 bg-clip-text text-transparent">
              StarGazer
            </span>
            <span className="text-white/90">: Constellation Detector</span>
          </h1>
          <p className="mt-3 text-white/70 max-w-2xl">
            Upload a night-sky image and we’ll detect the constellation + show a diagram.
          </p>
        </header>

        <main className="max-w-6xl mx-auto px-6 pb-14">
          <div className="grid lg:grid-cols-2 gap-6 items-start">
            <section className="rounded-2xl border border-white/10 bg-white/8 backdrop-blur-xl shadow-2xl p-6">
              <div className="flex items-center justify-between gap-4">
                <h2 className="text-xl font-semibold">Upload</h2>
                {loading && (
                  <div className="text-sm text-white/70">Detecting…</div>
                )}
              </div>
              <div className="mt-4">
                <Upload setResult={setResult} setLoading={setLoading} />
              </div>
            </section>

            <section className="rounded-2xl border border-white/10 bg-white/8 backdrop-blur-xl shadow-2xl p-6">
              <div className="flex items-center justify-between gap-4">
                <h2 className="text-xl font-semibold">Result</h2>
                <button
                  onClick={() => setResult(null)}
                  className="px-4 py-2 rounded-xl bg-white/10 hover:bg-white/15 border border-white/10 transition text-sm"
                >
                  Reset
                </button>
              </div>

              <div className="mt-4">
                <Result result={result} />
              </div>
            </section>
          </div>
        </main>
      </div>
    </div>
  )
}
