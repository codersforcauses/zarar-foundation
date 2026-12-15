import { CarouselProps } from "../Carousel/Carousel";
import CardBackground from "./Generic Card/CardBackground";
import CardButton from "./Generic Card/CardButton";
import CardContent from "./Generic Card/CardContent";
import CardHeader from "./Generic Card/CardHeader";
import CardImage from "./Generic Card/CardImage";
import CardSubtitle from "./Generic Card/CardSubtitle";
import CardTitle from "./Generic Card/CardTitle";

interface ProjectCardProps {
  carousel_img: CarouselProps["images"];
  last_update: string;
  title: string;
  location: string;
  description: string;
  is_large: boolean;
}

export default function ProjectCard({
  carousel_img,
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
            carousel_img={carousel_img}
            className={`${is_large && "md:hidden"}`}
          />
          <CardHeader pretext="Updated - ">{last_update}</CardHeader>
          <CardTitle> {title} </CardTitle>
          <CardSubtitle> {location} </CardSubtitle>
          <CardContent body_truncated={false}> {description} </CardContent>
        </div>
        <CardButton> More Info </CardButton>
      </div>
      {is_large && (
        <CardImage
          is_large={true}
          carousel_img={carousel_img}
          className="self-center"
        />
      )}
    </CardBackground>
  );
}
