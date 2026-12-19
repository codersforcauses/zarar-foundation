import type { Metadata } from "next";

import NewsSummaryCard from "@/components/main/news/NewsSummaryCard";
import { Hero } from "@/components/ui/hero";
import { getLatestNews } from "@/lib/news";

export const metadata: Metadata = {
  title: "News",
  description: "Read about the latest news",
};

/** One featured story plus a 3 × 2 grid, as in the design. */
const NEWS_ON_PAGE = 7;

export default async function NewsPage() {
  const [featured, ...stories] = await getLatestNews({ limit: NEWS_ON_PAGE });

  return (
    <>
      {/* Placeholder photo until the real hero image is chosen. */}
      <Hero
        img_src="/demo-background.jpg"
        img_alt=""
        title="News"
        subtitle="Read about the latest news"
        donate={false}
      />

      <div className="mx-auto w-full max-w-5xl space-y-12 px-4 py-8 md:py-12">
        {!featured && (
          <p className="text-brand-muted text-center">
            There are no news stories yet. Please check back soon.
          </p>
        )}

        {featured && (
          <section aria-labelledby="featured-heading">
            <h2
              id="featured-heading"
              className="mb-4 text-xl font-semibold text-black"
            >
              Featured Story
            </h2>
            <NewsSummaryCard article={featured} is_large />
          </section>
        )}

        {stories.length > 0 && (
          <section aria-labelledby="stories-heading">
            <h2
              id="stories-heading"
              className="mb-4 text-xl font-semibold text-black"
            >
              News Stories
            </h2>
            <div className="grid justify-items-center gap-6 md:grid-cols-3">
              {stories.map((article) => (
                <NewsSummaryCard key={article.id} article={article} />
              ))}
            </div>
          </section>
        )}
      </div>
    </>
  );
}
