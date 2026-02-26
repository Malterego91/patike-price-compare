export default async function handler(req, res){
  const q = req.query.q || ''
  const r = await fetch(`http://localhost:8000/api/search?q=${encodeURIComponent(q)}`)
  const data = await r.json()
  res.status(200).json(data)
}
