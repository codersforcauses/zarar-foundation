"use client";

import { CircleArrowLeft, CircleArrowRight } from "lucide-react";
import Image from "next/image";
import { useState } from "react";

export interface CarouselProps {
  // Modify to match backend data
  images: {
    width: number;
    height: number;
    download_url: string;
  }[];
  className?: string;
}

export default function Carousel({ className, images }: CarouselProps) {
  const [imageIndex, setImageIndex] = useState(0);

  function showPrevious() {
    setImageIndex(imageIndex === 0 ? images.length - 1 : imageIndex - 1);
  }

  function showNext() {
    setImageIndex(imageIndex === images.length - 1 ? 0 : imageIndex + 1);
  }

  return (
    <div className={`relative w-1/2 ${className}`}>
      <button onClick={showPrevious} className="absolute inset-y-0 left-0 px-2">
        <CircleArrowLeft className="text-accent cursor-pointer" />
      </button>
      {images.map(({ width, height, download_url }, index) => (
        <Image
          className={`h-69 overflow-clip object-cover ${index != imageIndex && "hidden"}`}
          key={download_url}
          src={download_url}
          alt="placeholder carousel"
          width={width}
          height={height}
        />
      ))}
      <button onClick={showNext} className="absolute inset-y-0 right-0 px-2">
        <CircleArrowRight className="text-accent cursor-pointer" />
      </button>
    </div>
  );
}
