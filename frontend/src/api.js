// small api helpers
export async function uploadResume(file) {
  const fd = new FormData();
  fd.append("file", file);
  const res = await fetch("/api/upload", { method: "POST", body: fd });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export async function listResumes() {
  const res = await fetch("/api/resumes");
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export async function getResume(id) {
  const res = await fetch(`/api/resumes/${id}`);
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}
