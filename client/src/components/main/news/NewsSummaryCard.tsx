import NewsCard from "@/components/main/Card/NewsCard";
import { newsArticleHref, NewsSummary } from "@/lib/news";

// The API does not send image sizes. next/image needs some, and the card
// crops the picture to its own box (object-cover), so a 2:1 size is enough.
const CARD_IMAGE_WIDTH = 1200;
const CARD_IMAGE_HEIGHT = 600;

interface NewsSummaryCardProps {
  article: NewsSummary;
  is_large?: boolean;
}

/** A NewsCard filled from one article of GET /api/news/, linking to its page. */
export default function NewsSummaryCard({
  article,
  is_large = false,
}: NewsSummaryCardProps) {
  const cover = article.cover_image;

  return (
    <NewsCard
      img_data={
        cover?.url
          ? {
              file_path: cover.url,
              alt_text: cover.alt_text,
              width: CARD_IMAGE_WIDTH,
              height: CARD_IMAGE_HEIGHT,
            }
          : undefined
      }
      category={article.category?.name ?? ""}
      tag={article.tags.map((tag) => tag.name).join(", ")}
      date={article.published_at}
      title={article.title}
      content={article.summary}
      is_large={is_large}
      href={newsArticleHref(article.slug)}
    />
  );
}
