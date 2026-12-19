import Image from "next/image";

import Carousel, { CarouselProps } from "../../Carousel/Carousel";
import { imageDataProps } from "../mock_data/imageData";

/** The image fields the card needs. API images and the mock data both fit. */
export type CardImageData = Pick<
  imageDataProps,
  "file_path" | "alt_text" | "width" | "height"
>;

interface CardImageProps {
  is_large: boolean;
  carousel_img?: CarouselProps["images"];
  img?: CardImageData;
  className?: string;
}

export default function CardImage({
  is_large,
  carousel_img,
  img,
  className,
}: CardImageProps) {
  if (is_large && carousel_img) {
    return (
      <Carousel
        className={`ml-2 hidden max-h-69 w-1/2 overflow-clip object-cover md:block ${className}`}
        images={carousel_img}
      />
    );
  } else if (carousel_img) {
    return (
      <Carousel
        className={`h-35 w-72 overflow-clip object-cover ${className}`}
        images={carousel_img}
      />
    );
  } else if (is_large && img) {
    return (
      <Image
        className={`ml-2 hidden h-69 w-1/2 overflow-clip object-cover md:block ${className}`}
        alt={img.alt_text}
        src={img.file_path}
        width={img.width}
        height={img.height}
      />
    );
  } else if (img) {
    return (
      <Image
        className={`h-35 w-75 overflow-clip object-cover ${className}`}
        alt={img.alt_text}
        src={img.file_path}
        width={img.width}
        height={img.height}
      />
    );
  } else if (is_large) {
    return (
      <p className={`ml-2 hidden h-69 w-1/2 text-center md:block ${className}`}>
        No image provided.
      </p>
    );
  } else {
    return (
      <p className={`h-35 w-75 text-center ${className}`}>No image provided.</p>
    );
  }
}
