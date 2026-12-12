export interface imageDataProps {
  id: number;
  file_path: string;
  original_filename: string;
  content_type: string;
  file_size: number;
  alt_text: string;
  width: number;
  height: number;
  uploaded_at: string;
}
export const imagePlaceholder: { [index: number]: imageDataProps } = {
  0: {
    id: 0,
    file_path: "/card-image-placeholder-cat.jpg",
    original_filename: "card-image-placeholder-cat.jpg",
    content_type: "image",
    file_size: 321815,
    alt_text: "A placeholder image featuring two brown and grey kittens.",
    width: 1920,
    height: 1285,
    uploaded_at: new Date("2026-12-12T09:10:05+08:00")
      .toDateString()
      .substring(3),
  },
};
