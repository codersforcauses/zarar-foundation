import CardBackground from "./Card/CardBackground";
import CardButton from "./Card/CardButton";
import CardContent from "./Card/CardContent";
import CardHeader from "./Card/CardHeader";
import CardImage from "./Card/CardImage";
import CardSubtitle from "./Card/CardSubtitle";
import CardTitle from "./Card/CardTitle";
import GenericCard from "./GenericCard";

interface NewsCardProps {
  img_data: {
    width: number;
    height: number;
    url: string;
  };
  category: string;
  date: string;
  title: string;
  content: string;
  is_large: boolean;
}

export default function NewsCard({
  img_data,
  category,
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
          <CardHeader>{category}</CardHeader>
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
