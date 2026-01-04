import React, { useMemo, useState } from 'react'
import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

function annotate(text, entities) {
  if (!entities?.length) return [text]
  const sorted = [...entities].sort((a,b)=>a.start-b.start)
  const out = []
  let idx = 0
  for (const e of sorted) {
    if (e.start < idx) continue
    out.push(text.slice(idx, e.start))
    out.push({ t: text.slice(e.start, e.end), neg: e.negated, label: e.label })
    idx = e.end
  }
  out.push(text.slice(idx))
  return out
}

export default function App() {
  const [text, setText] = useState(`Past Medical History:\n- Type II Diabetes Mellitus\n\nAssessment and Plan:\nThere is no evidence of pneumonia. Continue warfarin for Afib.\n`)
  const [loading, setLoading] = useState(false)
  const [entities, setEntities] = useState([])
  const [err, setErr] = useState('')

  const annotated = useMemo(()=>annotate(text, entities), [text, entities])

  async function analyze() {
    setErr('')
    setLoading(true)
    try {
      const r = await axios.post(`${API_BASE}/analyze`, { text })
      setEntities(r.data.entities || [])
    } catch (e) {
      setErr(e?.response?.data?.detail || e.message || 'Request failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <h1>MedSpaCy Clinical Insights</h1>
      <p className="muted">Paste clinical text. Backend extracts entities + assertion (negation/uncertainty) using MedSpaCy.</p>

      <div className="grid">
        <div className="card">
          <label>Clinical Note</label>
          <textarea rows="16" value={text} onChange={(e)=>setText(e.target.value)} />
          <div style={{display:'flex', gap:10, marginTop:12}}>
            <button onClick={analyze} disabled={loading || text.trim().length===0}>{loading ? 'Analyzing…' : 'Analyze'}</button>
            {err && <div className="muted">Error: {err}</div>}
          </div>

          <h3 style={{marginTop:18}}>Annotated Text</h3>
          <div className="card" style={{background:'#0b0f14'}}>
            {annotated.map((p,i)=>{
              if (typeof p === 'string') return <span key={i}>{p}</span>
              return <span key={i} className={'hl ' + (p.neg ? 'neg':'')} title={`${p.label}${p.neg?' (negated)':''}`}>{p.t}</span>
            })}
          </div>
        </div>

        <div className="card">
          <h3>Entities</h3>
          {!entities.length && <div className="muted">No entities yet.</div>}
          {entities.map((e, idx)=>(
            <div key={idx} className="entity">
              <div><b>{e.text}</b></div>
              <div className="muted">
                <span className="pill">{e.label}</span>
                {e.negated && <span className="pill">NEGATED</span>}
                {e.uncertain && <span className="pill">UNCERTAIN</span>}
                {e.historical && <span className="pill">HISTORICAL</span>}
                {e.section && <span className="pill">SECTION: {e.section}</span>}
              </div>
              <div className="muted">Offsets: {e.start}–{e.end}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
