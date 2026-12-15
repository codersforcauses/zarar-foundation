interface newsDataProps {
  id: number;
  category_id: number;
  cover_image_id: number;
  tag_id: number; // Not in database ERD
  title: string;
  slug: string;
  summary: string;
  content: string;
  published_at: string;
  created_at: string;
  updated_at: string;
}

export const newsPlaceholder: { [index: number]: newsDataProps } = {
  0: {
    id: 0,
    category_id: 0,
    cover_image_id: 0,
    tag_id: 0,
    title:
      "News Card Title. Only Show Two Lines Max. News Card Title. Only Show Two Lines Max.",
    slug: "slug",
    summary:
      "The beginning of the news article's content, this should continue on for a three lines before truncating.",
    content:
      "The beginning of the news article's content, this should continue on for a three lines before truncating. The beginning of the news article's content, this should continue on for a three lines before truncating. The beginning of the news article's content, this should continue on for a three lines before truncating. The beginning of the news article's content, this should continue on for a three lines before truncating. The beginning of the news article's content, this should continue on for a three lines before truncating.",
    published_at: "2026-12-12T09:10:05+08:00",
    created_at: "2026-12-12T09:10:05+08:00",
    updated_at: "2026-12-12T09:10:05+08:00",
  },
};
