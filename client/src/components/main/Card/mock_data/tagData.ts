interface tagDataProps {
  id: number;
  name: string;
  slug: string;
}

export const tagPlaceholder: { [index: number]: tagDataProps } = {
  0: { id: 0, name: "Tag", slug: "slug" },
};
