import Link from "next/link";

import { NEWS_LIST_HREF } from "@/lib/news";

/**
 * Shown for a missing, draft or unpublished article (the API answers 404).
 * Because loading.tsx starts streaming first, the browser gets status 200
 * with a "noindex" tag rather than a 404 status.
 */
export default function NewsArticleNotFound() {
  return (
    <div className="mx-auto w-full max-w-3xl space-y-4 px-4 py-16 text-center">
      <h1 className="text-2xl font-semibold text-black">Article not found</h1>
      <p className="text-brand-muted">
        This article doesn&apos;t exist or is no longer published.
      </p>
      <Link
        href={NEWS_LIST_HREF}
        className="text-forest inline-block font-semibold hover:underline"
      >
        Back to news
      </Link>
    </div>
  );
}
