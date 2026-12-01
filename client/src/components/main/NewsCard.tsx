import GenericCard from "./GenericCard";

interface NewsCardProps {
  img_url: string;
  original_img_width: number;
  original_img_height: number;
  category: string;
  date: string;
  title: string;
  content: string;
  is_large: boolean;
}

export default function NewsCard({
  img_url,
  original_img_width,
  original_img_height,
  category,
  date,
  title,
  content,
  is_large,
}: NewsCardProps) {
  return (
    <GenericCard
      img_url={img_url}
      original_img_width={original_img_width}
      original_img_height={original_img_height}
      top_subtitle_pretext=""
      top_subtitle={category}
      title={title}
      mid_subtitle={date}
      body={content}
      body_truncated={true}
      btn_text={"Read More"}
      is_large={is_large}
    />
  );
}
