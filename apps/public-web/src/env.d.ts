/// <reference path="../.astro/types.d.ts" />
/// <reference types="astro/client" />

interface ImportMetaEnv {
  readonly PUBLIC_CMS_API_URL?: string;
  readonly PUBLIC_METRICS_API_URL?: string;
  readonly PUBLIC_DEFAULT_BLOG_ID?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
