import GenericCard from "./GenericCard";

interface EventCardProps {
  img_url: string;
  original_img_width: number;
  original_img_height: number;
  date: string;
  is_upcoming: boolean;
  title: string;
  location: string;
  description: string;
  is_large: boolean;
}

export default function EventCard({
  img_url,
  original_img_width,
  original_img_height,
  date,
  is_upcoming,
  title,
  location,
  description,
  is_large,
}: EventCardProps) {
  return (
    <GenericCard
      img_url={img_url}
      original_img_width={original_img_width}
      original_img_height={original_img_height}
      top_subtitle_pretext={is_upcoming ? "Upcoming - " : ""}
      top_subtitle={date}
      title={title}
      mid_subtitle={location}
      body={description}
      body_truncated={true}
      btn_text="More Info"
      is_large={is_large}
    />
  );
}
