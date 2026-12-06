import CardButton from "./CardButton";
import CardContent from "./CardContent";
import CardHeader from "./CardHeader";
import CardImage from "./CardImage";
import CardSubtitle from "./CardSubtitle";
import CardTitle from "./CardTitle";

// Generic test - will use this structure for each subtype.
interface CardProps {
  is_large: boolean;
}

export default function Card({ is_large }: CardProps) {
  return (
    <div
      className={`bg-card flex justify-center p-2 ${is_large ? "w-75 md:w-full" : "w-75"}`}
    >
      <div
        className={`flex flex-col justify-between ${is_large && "md:w-1/2"}`}
      >
        <div className="space-y-2">
          <CardImage
            is_large={false}
            img={
              {
                width: 1920,
                height: 1285,
                url: "/card-image-placeholder-cat.jpg",
              } /* Change to prop */
            }
            className={`${is_large && "md:hidden"}`}
          />
          <CardHeader> Category / Date </CardHeader>
          <CardTitle> Title </CardTitle>
          <CardSubtitle> Date / Location </CardSubtitle>
          <CardContent body_truncated> Content / Description </CardContent>
        </div>
        <CardButton> More Info / Read More </CardButton>
      </div>
      {is_large && (
        <CardImage
          is_large={true}
          img={
            {
              width: 1920,
              height: 1285,
              url: "/card-image-placeholder-cat.jpg",
            } /* Change to prop */
          }
        />
      )}
    </div>
  );
}
