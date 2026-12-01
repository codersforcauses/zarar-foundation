import GenericCard from "./GenericCard";

interface ProjectCardProps {
  img_url: string;
  original_img_width: number;
  original_img_height: number;
  last_update: string;
  title: string;
  location: string;
  description: string;
  is_large: boolean;
}

export default function ProjectCard({
  img_url,
  original_img_width,
  original_img_height,
  last_update,
  title,
  location,
  description,
  is_large,
}: ProjectCardProps) {
  return (
    <GenericCard
      img_url={img_url}
      original_img_width={original_img_width}
      original_img_height={original_img_height}
      top_subtitle_pretext="Updated - "
      top_subtitle={last_update}
      title={title}
      mid_subtitle={location}
      body={description} // TODO: disable truncate for description.
      btn_text="More Info"
      is_large={is_large}
    />
  );
}
