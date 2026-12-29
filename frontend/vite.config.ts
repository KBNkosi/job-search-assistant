import { readFileSync } from "node:fs";
import react from "@vitejs/plugin-react";
import { defineConfig, loadEnv } from "vite";
import { localEnv } from "./local-env.ts";

export default defineConfig(({ mode }) => {
  const ref = readFileSync(new URL("../supabase/.dev-project-ref", import.meta.url), "utf8");
  const settings = localEnv(loadEnv(mode, process.cwd(), "VITE_"), ref);
  return {
    plugins: [react()],
    server: { host: "127.0.0.1", port: 5173, strictPort: true },
    envPrefix: [],
    define: Object.fromEntries(
      Object.entries(settings).map(([name, value]) => [
        `import.meta.env.${name}`,
        JSON.stringify(value),
      ]),
    ),
  };
});
