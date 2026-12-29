import { expect, it } from "vitest";
import { localEnv } from "./local-env";

const ref = "a".repeat(20);
const url = `https://${ref}.supabase.co`;
const settings = {
  VITE_API_ORIGIN: "http://127.0.0.1:8000",
  VITE_SUPABASE_URL: url,
  VITE_SUPABASE_PUBLISHABLE_KEY: "sb_publishable_synthetic",
};

it("only exposes approved settings", () => {
  expect(localEnv({ ...settings, VITE_OTHER: "private" }, ref)).toEqual(settings);
});

it.each(["", "invalid", "a".repeat(19) + "."])("rejects an invalid reference", (bad) => {
  expect(() => localEnv(settings, bad)).toThrow("project-ref");
});

it.each([
  ["VITE_SUPABASE_URL", `https://${"b".repeat(20)}.supabase.co`],
  ["VITE_SUPABASE_URL", url.replace("https:", "http:")],
  ["VITE_SUPABASE_URL", "http://127.0.0.1:54321"],
  ["VITE_SUPABASE_URL", `${url}@example.com`],
  ["VITE_SUPABASE_URL", `${url}.example.com`],
  ["VITE_SUPABASE_URL", `${url}/rest/v1`],
  ["VITE_SUPABASE_URL", `${url}:443`],
  ["VITE_SUPABASE_URL", `${url}?x=1`],
  ["VITE_API_ORIGIN", "http://127.0.0.1:8000@example.com"],
  ["VITE_SUPABASE_PUBLISHABLE_KEY", "sb_secret_synthetic"],
  ["VITE_SUPABASE_PUBLISHABLE_KEY", ""],
])("rejects invalid %s without echoing the input", (name, value) => {
  const validate = () => localEnv({ ...settings, [name]: value }, ref);
  expect(validate).toThrow(name);
  if (value) expect(validate).not.toThrow(value);
});
