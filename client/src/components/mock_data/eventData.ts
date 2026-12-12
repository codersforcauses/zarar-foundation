interface eventDataProps {
  id: number;
  category_id: number;
  cover_image_id: number;
  title: string;
  slug: string;
  summary: string;
  description: string;
  location: string;
  start_at: string;
  end_at: string;
  registration_mode: string;
  external_registration_url: string;
  status: string;
  published_at: string;
  created_at: string;
  updated_at: string;
}

export const eventPlaceholder: { [index: number]: eventDataProps } = {
  0: {
    id: 0,
    category_id: 0,
    cover_image_id: 0,
    title: "Event Title",
    slug: "slug",
    summary:
      "Event description goes here, should take up no more than three lines before truncating.",
    description:
      "Event description goes here, should take up no more than three lines before truncating. Event description goes here, should take up no more than three lines before truncating. Event description goes here, should take up no more than three lines before truncating. Event description goes here, should take up no more than three lines before truncating. Event description goes here, should take up no more than three lines before truncating.",
    location: "EZONE Central Giumelli Learning Studios 3 & 4, UWA",
    start_at: "date",
    end_at: "date",
    registration_mode: "registration mode",
    external_registration_url: "humanitix.com",
    status: "exists",
    published_at: new Date("2026-12-12T09:10:05+08:00")
      .toDateString()
      .substring(3),
    created_at: new Date("2026-12-12T09:10:05+08:00")
      .toDateString()
      .substring(3),
    updated_at: new Date("2026-12-12T09:10:05+08:00")
      .toDateString()
      .substring(3),
  },
};
