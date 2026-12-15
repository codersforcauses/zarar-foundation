interface projectDataProps {
  id: number;
  cover_image_id: number;
  type: string;
  title: string;
  slug: string;
  summary: string;
  description: string;
  location: string;
  start_date: string;
  end_date: string;
  beneficiaries: string;
  progress_percentage: number;
  progress_description: string;
  status: string;
  display_order: number;
  published_at: string;
  created_at: string;
  updated_at: string;
}

export const projectPlaceholder: { [index: number]: projectDataProps } = {
  0: {
    id: 0,
    cover_image_id: 0,
    type: "type",
    title: "Project Title",
    slug: "slug",
    summary:
      "This description includes the summary of the project and should be displayed in full. ",
    description:
      "This description includes the summary of the project and should be displayed in full. This description includes the summary of the project and should be displayed in full. Variation in line. This description includes the summary of the project and should be displayed in full. A larger variation in line. This description includes the summary of the project and should be displayed in full. An even larger variation in line. This description includes the summary of the project and should be displayed in full. An even even larger variation in line. This description includes the summary of the project and should be displayed in full.",
    location: "University of Western Australia, WA",
    start_date: "2026-12-25T09:10:05+08:00",
    end_date: "2026-12-25T09:10:05+08:00",
    beneficiaries: "beneficiaries",
    progress_percentage: 0.5,
    progress_description: "progress description",
    status: "exists",
    display_order: 0,
    published_at: "2026-12-12T09:10:05+08:00",
    created_at: new Date("2026-12-12T09:10:05+08:00")
      .toDateString()
      .substring(3),
    updated_at: new Date("2026-12-12T09:10:05+08:00")
      .toDateString()
      .substring(3),
  },
};
