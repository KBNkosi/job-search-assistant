import { defineConfig } from "vitest/config";

// Configuration tests run without real credentials or a running Supabase stack.
export default defineConfig({ test: { environment: "node" } });
