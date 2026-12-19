import { ArrowLeft, Calendar } from "lucide-react";
import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import { notFound } from "next/navigation";

import MoreNewsLink from "@/components/main/news/MoreNewsLink";
import NewsSummaryCard from "@/components/main/news/NewsSummaryCard";
import {
  formatNewsDate,
  getLatestNews,
  getNewsArticle,
  NEWS_LIST_HREF,
  NewsSummary,
} from "@/lib/news";

type NewsArticlePageProps = { params: Promise<{ slug: string }> };

// The API sends no image size. The picture is cropped to its box anyway.
const COVER_WIDTH = 1440;
const COVER_HEIGHT = 460;

export async function generateMetadata({
  params,
}: NewsArticlePageProps): Promise<Metadata> {
  const { slug } = await params;
  const article = await getNewsArticle(slug);
  if (!article) return { title: "Article not found" };
  return {
    title: article.title,
    description: article.summary || undefined,
  };
}

/** "More News Stories" must never break the article, so a failure shows none. */
async function getMoreNews(slug: string): Promise<NewsSummary[]> {
  try {
    return await getLatestNews({ exclude: slug, limit: 3 });
  } catch {
    return [];
  }
}

export default async function NewsArticlePage({
  params,
}: NewsArticlePageProps) {
  const { slug } = await params;
  const article = await getNewsArticle(slug);

  // Missing, draft or unpublished: the API answers 404, so we do too.
  if (!article) notFound();

  const moreNews = await getMoreNews(slug);
  const paragraphs = article.content
    .split(/\n\s*\n/)
    .map((paragraph) => paragraph.trim())
    .filter(Boolean);
  const cover = article.cover_image;

  return (
    <div className="mx-auto w-full max-w-3xl px-4 py-8 md:py-12">
      <Link
        href={NEWS_LIST_HREF}
        className="text-forest mb-6 inline-flex items-center gap-1 text-sm font-semibold hover:underline"
      >
        <ArrowLeft aria-hidden className="size-4" />
        Back to news
      </Link>

      <article>
        <h1 className="text-2xl font-semibold text-black">{article.title}</h1>

        {cover?.url && (
          <Image
            src={cover.url}
            alt={cover.alt_text}
            width={COVER_WIDTH}
            height={COVER_HEIGHT}
            sizes="(min-width: 768px) 768px, 100vw"
            className="mt-4 aspect-square w-full object-cover md:aspect-720/230"
            preload
          />
        )}

        <div className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1 text-sm">
          {article.category && (
            <span className="text-forest font-semibold">
              {article.category.name}
            </span>
          )}
          <span className="text-brand-muted inline-flex items-center gap-1">
            <Calendar aria-hidden className="size-4" />
            <time dateTime={article.published_at}>
              {formatNewsDate(article.published_at)}
            </time>
          </span>
          {article.tags.length > 0 && (
            <ul
              aria-label="Tags"
              className="text-brand-muted flex basis-full flex-wrap gap-2 sm:ml-auto sm:basis-auto"
            >
              {article.tags.map((tag) => (
                <li key={tag.id}>{tag.name}</li>
              ))}
            </ul>
          )}
        </div>

        <div className="mt-6 space-y-4 text-sm leading-relaxed text-black">
          {paragraphs.map((paragraph, index) => (
            <p key={index} className="whitespace-pre-line">
              {paragraph}
            </p>
          ))}
        </div>
      </article>

      {moreNews.length > 0 && (
        <section aria-labelledby="more-news-heading" className="mt-12">
          <h2
            id="more-news-heading"
            className="mb-4 text-xl font-semibold text-black"
          >
            More News Stories
          </h2>
          <div className="grid justify-items-center gap-6 md:grid-cols-3">
            {moreNews.map((item) => (
              <NewsSummaryCard key={item.id} article={item} />
            ))}
          </div>
          <MoreNewsLink />
        </section>
      )}
    </div>
  );
}
