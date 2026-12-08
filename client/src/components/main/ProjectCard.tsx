import CardBackground from "./Card/CardBackground";
import CardButton from "./Card/CardButton";
import CardContent from "./Card/CardContent";
import CardHeader from "./Card/CardHeader";
import CardImage from "./Card/CardImage";
import CardSubtitle from "./Card/CardSubtitle";
import CardTitle from "./Card/CardTitle";

interface ProjectCardProps {
  img_data: {
    width: number;
    height: number;
    url: string;
  };
  last_update: string;
  title: string;
  location: string;
  description: string;
  is_large: boolean;
}

export default function ProjectCard({
  img_data,
  last_update,
  title,
  location,
  description,
  is_large,
}: ProjectCardProps) {
  return (
    <CardBackground is_large={is_large}>
      <div
        className={`flex flex-col justify-between ${is_large && "md:w-1/2"}`}
      >
        <div className="space-y-2">
          <CardImage
            is_large={false}
            img={img_data}
            className={`${is_large && "md:hidden"}`}
          />
          <CardHeader pretext="Updated - ">{last_update}</CardHeader>
          <CardTitle> {title} </CardTitle>
          <CardSubtitle> {location} </CardSubtitle>
          <CardContent body_truncated={false}> {description} </CardContent>
        </div>
        <CardButton> More Info </CardButton>
      </div>
      {is_large && <CardImage is_large={true} img={img_data} />}
    </CardBackground>
  );
}
