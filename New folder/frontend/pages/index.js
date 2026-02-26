import { useState } from 'react'
import useSWR from 'swr'

const fetcher = (url) => fetch(url).then(r => r.json())

export default function Home(){
  const [q, setQ] = useState('')
  const { data, mutate } = useSWR(q ? `/api/search?q=${encodeURIComponent(q)}` : null, fetcher)

  return (
    <div className="page">
      <main className="container">
        <h1 className="title">Test Patike Sajt</h1>
        <div className="searchRow">
          <input value={q} onChange={e=>setQ(e.target.value)} placeholder="Unesi model patika, npr. Nike Pegasus 40" />
          <button onClick={()=>mutate()}>Pretraži</button>
        </div>

        {data && (
          <div className="results">
            {data.results.map((r, i) => (
              <div key={i} className="card">
                <div className="cardLeft">
                  <div className="shop">{r.shop}</div>
                  <a href={r.url} target="_blank" rel="noreferrer">link</a>
                </div>
                <div className="price">{r.price} RSD</div>
              </div>
            ))}
          </div>
        )}
      </main>

      <style jsx>{`
        .page{min-height:100vh; background: #0b0f14; color:#e6eef8; display:flex; align-items:center; justify-content:center}
        .container{width:900px; padding:40px}
        .title{font-size:28px; margin-bottom:24px}
        .searchRow{display:flex; gap:12px}
        input{flex:1; padding:12px; background:#0f1720; border:1px solid #1f2a36; color:#e6eef8; border-radius:8px}
        button{padding:12px 16px; background:linear-gradient(90deg,#1f8fff,#6a2cf6); border:none; color:white; border-radius:8px}
        .results{margin-top:24px}
        .card{display:flex; justify-content:space-between; padding:12px; background:#071028; border-radius:10px; margin-bottom:10px; border:1px solid #122034}
        .shop{font-weight:600}
        .price{font-weight:700}
      `}</style>
    </div>
  )
}
