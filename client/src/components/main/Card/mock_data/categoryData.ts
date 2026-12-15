interface categoryDataProps {
  id: number;
  name: string;
  slug: string;
  content_type: string;
}

export const categoryPlaceholder: { [index: number]: categoryDataProps } = {
  0: { id: 0, name: "Category", slug: "slug", content_type: "News" },
};
