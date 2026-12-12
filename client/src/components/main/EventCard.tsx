import { imageDataProps } from "../mock_data/imageData";
import CardBackground from "./Card/CardBackground";
import CardButton from "./Card/CardButton";
import CardContent from "./Card/CardContent";
import CardHeader from "./Card/CardHeader";
import CardImage from "./Card/CardImage";
import CardSubtitle from "./Card/CardSubtitle";
import CardTitle from "./Card/CardTitle";

interface EventCardProps {
  img_data: imageDataProps;
  date: string;
  is_upcoming: boolean;
  title: string;
  location: string;
  description: string;
  is_large: boolean;
}

export default function Card({
  img_data,
  date,
  is_upcoming,
  title,
  location,
  description,
  is_large,
}: EventCardProps) {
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
          <CardHeader pretext={is_upcoming ? "Upcoming - " : ""}>
            {date}
          </CardHeader>
          <CardTitle> {title} </CardTitle>
          <CardSubtitle> {location} </CardSubtitle>
          <CardContent body_truncated> {description} </CardContent>
        </div>
        <CardButton> More Info </CardButton>
      </div>
      {is_large && <CardImage is_large={true} img={img_data} />}
    </CardBackground>
  );
}
