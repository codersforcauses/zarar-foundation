import Image from "next/image";

import Carousel, { CarouselProps } from "../Carousel/Carousel";

interface CardImageProps {
  is_large: boolean;
  carousel_img?: CarouselProps["images"];
  img?: {
    width: number;
    height: number;
    url: string;
  };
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
        className={`h-35 w-70 overflow-clip object-cover ${className}`}
        images={carousel_img}
      />
    );
  } else if (is_large && img) {
    return (
      <Image
        className={`ml-2 hidden h-69 w-1/2 overflow-clip object-cover md:block ${className}`}
        alt="Placeholder image"
        src={img.url}
        width={img.width}
        height={img.height}
      />
    );
  } else if (img) {
    return (
      <Image
        src={img.url}
        alt="Placeholder image"
        className={`h-35 w-70 overflow-clip object-cover ${className}`}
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
      <p className={`h-35 w-70 text-center ${className}`}>No image provided.</p>
    );
  }
}
