import CardBackground from "./Generic Card/CardBackground";
import CardButton from "./Generic Card/CardButton";
import CardContent from "./Generic Card/CardContent";
import CardHeader from "./Generic Card/CardHeader";
import CardImage, { CardImageData } from "./Generic Card/CardImage";
import CardSubtitle from "./Generic Card/CardSubtitle";
import CardTitle from "./Generic Card/CardTitle";

interface NewsCardProps {
  img_data?: CardImageData;
  category: string;
  tag: string;
  date: string;
  title: string;
  content: string;
  is_large: boolean;
  /** Where "Read More" goes, e.g. newsArticleHref(article.slug). */
  href?: string;
}

export default function NewsCard({
  img_data,
  category,
  tag,
  date,
  title,
  content,
  is_large,
  href,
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
          <CardSubtitle>
            {new Date(date).toDateString().substring(3)}
          </CardSubtitle>
          <CardContent body_truncated> {content} </CardContent>
        </div>
        <CardButton href={href} label={title}>
          Read More
        </CardButton>
      </div>
      {is_large && <CardImage is_large={true} img={img_data} />}
    </CardBackground>
  );
}
