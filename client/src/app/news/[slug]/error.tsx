"use client";

import Link from "next/link";

import { NEWS_LIST_HREF } from "@/lib/news";

/** Shown when the news API fails (not for a missing article: that is not-found.tsx). */
export default function NewsArticleError({
  retry,
}: {
  error: Error & { digest?: string };
  retry: () => void;
}) {
  return (
    <div
      role="alert"
      className="mx-auto w-full max-w-3xl space-y-4 px-4 py-16 text-center"
    >
      <h1 className="text-2xl font-semibold text-black">
        We couldn&apos;t load this article
      </h1>
      <p className="text-brand-muted">
        Something went wrong on our side. Please try again in a moment.
      </p>
      <div className="flex justify-center gap-4">
        <button
          type="button"
          onClick={retry}
          className="border-forest text-forest h-12 cursor-pointer border-2 px-6 font-semibold"
        >
          Try again
        </button>
        <Link
          href={NEWS_LIST_HREF}
          className="text-forest inline-flex h-12 items-center px-6 font-semibold hover:underline"
        >
          Back to news
        </Link>
      </div>
    </div>
  );
}
