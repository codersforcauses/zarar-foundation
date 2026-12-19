import { cache } from "react";

/**
 * Everything the frontend needs to talk to the news API.
 *
 * The types mirror the JSON from the Django serializers in
 * server/zarar_foundation/serializers.py. If you add a field there, add it
 * here too.
 */

export type NewsCategory = { id: number; name: string; slug: string };
export type NewsTag = { id: number; name: string; slug: string };
export type NewsCoverImage = { url: string | null; alt_text: string };

/** One item from GET /api/news/ (what a news card needs). */
export type NewsSummary = {
  id: number;
  title: string;
  slug: string;
  summary: string;
  published_at: string; // ISO date, e.g. "2026-11-25T09:00:00+08:00"
  category: NewsCategory | null;
  cover_image: NewsCoverImage | null;
  tags: NewsTag[];
};

/** GET /api/news/<slug>/ (what the article page needs). */
export type NewsArticle = NewsSummary & {
  content: string;
  updated_at: string;
};

/** Where the "Back to news" link and "View More" go. Change it in one place. */
export const NEWS_LIST_HREF = "/news";

/** The address of one article page. Cards and the sitemap should use this. */
export const newsArticleHref = (slug: string) =>
  `${NEWS_LIST_HREF}/${encodeURIComponent(slug)}`;

const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_URL;

async function getJson<T>(path: string): Promise<T | null> {
  if (!BACKEND_URL) {
    throw new Error("NEXT_PUBLIC_BACKEND_URL is not set (see client/.env)");
  }

  // cache: "no-store" asks Django every time, so when staff unpublish an
  // article in Django Admin it disappears from the site straight away.
  const response = await fetch(`${BACKEND_URL}${path}`, { cache: "no-store" });

  // 404 is an expected answer (missing, draft or scheduled article), not an
  // error. Return null and let the page show "not found".
  if (response.status === 404) return null;

  // Anything else that is not OK (500, 502, ...) is a real error. Throwing
  // here makes Next.js show the nearest error.tsx.
  if (!response.ok) {
    throw new Error(`News API returned ${response.status} for ${path}`);
  }

  return (await response.json()) as T;
}

/**
 * One published article, or null if there is no published article with that slug.
 *
 * Wrapped in React's cache() because the page and generateMetadata both ask
 * for the same article during one request: cache() makes that one API call.
 */
export const getNewsArticle = cache((slug: string) =>
  getJson<NewsArticle>(`/news/${encodeURIComponent(slug)}/`),
);

/** The newest published articles, optionally leaving one out. */
export async function getLatestNews({
  exclude,
  limit,
}: { exclude?: string; limit?: number } = {}) {
  const params = new URLSearchParams();
  if (exclude) params.set("exclude", exclude);
  if (limit) params.set("limit", String(limit));
  const query = params.size ? `?${params}` : "";
  return (await getJson<NewsSummary[]>(`/news/${query}`)) ?? [];
}

/**
 * "25 November 2026". Uses a fixed time zone so the server and the browser
 * always print the same day (an article published at 7am in Perth is still
 * the previous day in UTC).
 */
export function formatNewsDate(isoDate: string) {
  return new Intl.DateTimeFormat("en-AU", {
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: "Australia/Perth",
  }).format(new Date(isoDate));
}
