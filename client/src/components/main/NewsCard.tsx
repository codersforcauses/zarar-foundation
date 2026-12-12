import { imageDataProps } from "../mock_data/imageData";
import CardBackground from "./Card/CardBackground";
import CardButton from "./Card/CardButton";
import CardContent from "./Card/CardContent";
import CardHeader from "./Card/CardHeader";
import CardImage from "./Card/CardImage";
import CardSubtitle from "./Card/CardSubtitle";
import CardTitle from "./Card/CardTitle";

interface NewsCardProps {
  img_data: imageDataProps;
  category: string;
  tag: string;
  date: string;
  title: string;
  content: string;
  is_large: boolean;
}

export default function NewsCard({
  img_data,
  category,
  tag,
  date,
  title,
  content,
  is_large,
}: NewsCardProps) {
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
          <div className="flex justify-between">
            <CardHeader>{category}</CardHeader>
            <p className="text-sm font-bold"> {tag} </p>
          </div>
          <CardTitle> {title} </CardTitle>
          <CardSubtitle> {date} </CardSubtitle>
          <CardContent body_truncated> {content} </CardContent>
        </div>
        <CardButton> Read More </CardButton>
      </div>
      {is_large && <CardImage is_large={true} img={img_data} />}
    </CardBackground>
  );
}
