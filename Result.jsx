export default function Result({ result }) {
  if (!result) {
    return (
      <div className="text-white/70">
        Upload an image to see the detected constellation here.
      </div>
    )
  }

  if (result.error) {
    return (
      <div className="rounded-2xl border border-red-400/20 bg-red-500/10 p-4">
        <div className="text-lg font-semibold text-red-100">No match</div>
        <div className="mt-1 text-red-100/80">{result.error}</div>

        {result.debug && (
          <pre className="mt-3 text-xs text-red-100/70 whitespace-pre-wrap">
            {JSON.stringify(result.debug, null, 2)}
          </pre>
        )}
      </div>
    )
  }

  return (
    <div className="space-y-4">
      <div>
        <div className="text-3xl font-bold">{result.constellation}</div>
        <div className="mt-2 text-white/80 leading-relaxed">{result.description}</div>
        <div className="mt-3 text-sm text-white/70">
          Confidence: <span className="text-cyan-200 font-semibold">{Number(result.confidence).toFixed(1)}%</span>
        </div>
      </div>

     <div className="rounded-2xl border border-white/15 bg-black/40 p-4">
  <div className="text-sm text-white/70 mb-3">Diagram</div>

  <div
    className="diagram flex items-center justify-center min-h-[260px]"
    dangerouslySetInnerHTML={{ __html: result.diagram }}
  />
</div>


      {result.debug && (
        <details className="rounded-2xl border border-white/10 bg-white/5 p-4">
          <summary className="cursor-pointer text-sm text-white/70">Debug</summary>
          <pre className="mt-3 text-xs text-white/70 whitespace-pre-wrap">
            {JSON.stringify(result.debug, null, 2)}
          </pre>
        </details>
      )}
    </div>
  )
}
