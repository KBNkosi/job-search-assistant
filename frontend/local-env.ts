export function localEnv(env: Record<string, string>, projectRef: string) {
  const ref = projectRef.trim();
  if (!/^[a-z0-9]{20}$/.test(ref)) {
    throw new Error("Check supabase/.dev-project-ref.");
  }
  const url = `https://${ref}.supabase.co`;
  if (env.VITE_SUPABASE_URL !== url) {
    throw new Error("VITE_SUPABASE_URL must match the approved development project.");
  }
  const api = "http://127.0.0.1:8000";
  if (env.VITE_API_ORIGIN !== api) {
    throw new Error(`Expected VITE_API_ORIGIN to be ${api}`);
  }
  const key = env.VITE_SUPABASE_PUBLISHABLE_KEY;
  if (!key || !/^sb_publishable_[A-Za-z0-9_-]+$/.test(key)) {
    throw new Error("Set VITE_SUPABASE_PUBLISHABLE_KEY to the development publishable key.");
  }
  // Do not forward other VITE_ variables inherited from a shell or file.
  return { VITE_API_ORIGIN: api, VITE_SUPABASE_URL: url, VITE_SUPABASE_PUBLISHABLE_KEY: key };
}
