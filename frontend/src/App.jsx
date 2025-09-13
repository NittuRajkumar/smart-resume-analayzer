import React, { useState, useEffect } from "react";
import { uploadResume, listResumes, getResume } from "./api";

export default function App() {
  const [tab, setTab] = useState("upload");
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    fetchHistory();
  }, []);

  async function fetchHistory() {
    try {
      const data = await listResumes();
      setHistory(data);
    } catch (e) {
      console.error(e);
    }
  }

  async function handleUpload(e) {
    e.preventDefault();
    if (!file) return alert("Select a PDF");
    setLoading(true);
    try {
      const data = await uploadResume(file);
      setResult(data);
      fetchHistory();
    } catch (err) {
      console.error(err);
      alert("Upload failed: " + err.message);
    } finally {
      setLoading(false);
    }
  }

  function KV({ label, children }) {
    if (!children || (Array.isArray(children) && children.length === 0)) return null;
    return (
      <div className="mb-3">
        <div className="text-sm text-gray-600">{label}</div>
        <div className="mt-1">{children}</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen p-6">
      <div className="max-w-6xl mx-auto">
        <header className="mb-6">
          <h1 className="text-2xl font-semibold">Smart Resume Analyzer</h1>
          <p className="text-sm text-gray-500">Upload a PDF resume, get structured extraction, rating & upskill suggestions.</p>
        </header>

        <div className="bg-white p-4 rounded shadow">
          <nav className="flex gap-2 mb-4">
            <button className={`px-4 py-2 rounded ${tab === "upload" ? "bg-indigo-600 text-white" : "bg-gray-100"}`} onClick={() => setTab("upload")}>Upload / Analyze</button>
            <button className={`px-4 py-2 rounded ${tab === "history" ? "bg-indigo-600 text-white" : "bg-gray-100"}`} onClick={() => { setTab("history"); fetchHistory(); }}>History</button>
          </nav>

          {tab === "upload" && (
            <>
              <form onSubmit={handleUpload} className="grid md:grid-cols-3 gap-4">
                <div className="col-span-2">
                  <label className="block text-sm font-medium text-gray-700">Select resume (PDF)</label>
                  <input type="file" accept="application/pdf" onChange={(e) => setFile(e.target.files[0])} className="mt-1" />
                  <div className="mt-4 flex gap-2">
                    <button type="submit" disabled={loading} className="px-4 py-2 bg-indigo-600 text-white rounded">{loading ? "Analyzing..." : "Upload & Analyze"}</button>
                    <button type="button" className="px-4 py-2 border rounded" onClick={() => { setFile(null); setResult(null); }}>Reset</button>
                  </div>
                </div>
                <div className="col-span-1">
                  <div className="border rounded p-3 bg-gray-50">
                    <div className="text-xs text-gray-500">Preview</div>
                    <div className="mt-2 text-sm">{file ? <div>{file.name} • {Math.round(file.size/1024)} KB</div> : <div className="text-gray-400">No file chosen</div>}</div>
                  </div>
                </div>
              </form>

              {result && (
                <div className="mt-6">
                  <h2 className="text-lg font-semibold">Analysis Result</h2>
                  <div className="mt-3 grid md:grid-cols-3 gap-4">
                    <div className="col-span-2 bg-white p-4 rounded shadow-sm">
                      <div className="mb-4">
                        <div className="text-sm text-gray-600">Name</div>
                        <div className="font-medium text-lg">{result.name || "-"}</div>
                        <div className="text-sm text-gray-500">{result.title || ""}</div>
                      </div>

                      <KV label="Email">{result.email}</KV>
                      <KV label="Phone">{result.phone}</KV>
                      <KV label="Location">{result.location}</KV>
                      <KV label="Core Skills">{result.core_skills && result.core_skills.map((s) => <span key={s} className="inline-block px-2 py-1 mr-1 mb-1 border rounded text-sm">{s}</span>)}</KV>
                      <KV label="Soft Skills">{result.soft_skills && result.soft_skills.map((s) => <span key={s} className="inline-block px-2 py-1 mr-1 mb-1 border rounded text-sm">{s}</span>)}</KV>

                      <div className="mt-4">
                        <div className="text-sm text-gray-600">Resume Rating</div>
                        <div className="text-xl font-bold">{result.resume_rating} / 10</div>
                      </div>

                      <div className="mt-4">
                        <div className="text-sm text-gray-600">Improvement Areas</div>
                        <div className="mt-1 whitespace-pre-wrap">{result.improvement_areas}</div>
                      </div>

                      <div className="mt-4">
                        <div className="text-sm text-gray-600">Upskill Suggestions</div>
                        <div className="mt-1 whitespace-pre-wrap">{result.upskill_suggestions}</div>
                      </div>
                    </div>

                    <div className="col-span-1 bg-white p-4 rounded shadow-sm">
                      <div className="text-sm text-gray-600">Summary</div>
                      <div className="mt-2 text-sm whitespace-pre-wrap">{result.summary || "-"}</div>

                      <div className="mt-4">
                        <div className="text-sm text-gray-600">Education</div>
                        <div className="mt-2 text-sm">
                          {result.education && result.education.length ? result.education.map((e, i) => <div key={i} className="mb-2"><div className="font-medium">{e.degree || e.institution}</div><div className="text-xs text-gray-500">{e.period || ""}</div></div>) : <div className="text-gray-400">No education parsed</div>}
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </>
          )}

          {tab === "history" && (
            <>
              <h2 className="text-lg font-semibold mb-3">Uploaded Resumes</h2>
              <div className="overflow-x-auto">
                <table className="min-w-full text-sm">
                  <thead><tr className="text-left text-xs text-gray-500 border-b"><th className="py-2">File</th><th className="py-2">Name</th><th className="py-2">Email</th><th className="py-2">Phone</th><th className="py-2">Uploaded</th><th className="py-2">Actions</th></tr></thead>
                  <tbody>
                    {history.map((row) => (
                      <tr key={row.id} className="border-b">
                        <td className="py-2">{row.filename}</td>
                        <td className="py-2">{row.name}</td>
                        <td className="py-2">{row.email}</td>
                        <td className="py-2">{row.phone}</td>
                        <td className="py-2">{new Date(row.uploaded_at).toLocaleString()}</td>
                        <td className="py-2">
                          <button className="px-3 py-1 rounded bg-indigo-600 text-white text-xs" onClick={async () => { const d = await getResume(row.id); setResult(d); setTab("upload"); }}>Details</button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </>
          )}
        </div>

        <footer className="mt-6 text-xs text-gray-400">Built with ❤️ • Backend: FastAPI + LangChain + Gemini (configure API keys)</footer>
      </div>
    </div>
  );
}
