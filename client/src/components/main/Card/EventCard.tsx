import CardBackground from "./Generic Card/CardBackground";
import CardButton from "./Generic Card/CardButton";
import CardContent from "./Generic Card/CardContent";
import CardHeader from "./Generic Card/CardHeader";
import CardImage from "./Generic Card/CardImage";
import CardSubtitle from "./Generic Card/CardSubtitle";
import CardTitle from "./Generic Card/CardTitle";
import { imageDataProps } from "./mock_data/imageData";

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
  const d: Date = new Date(date);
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
            {`${d.toDateString().substring(0, 3)}, ${d.toDateString().substring(3)}`}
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
