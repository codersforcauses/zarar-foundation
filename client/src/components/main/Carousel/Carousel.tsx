"use client";

import { CircleArrowLeft, CircleArrowRight, CircleSmall } from "lucide-react";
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
    <div className={`relative ${className}`}>
      <button onClick={showPrevious} className="absolute inset-y-0 left-0 px-2">
        <CircleArrowLeft className="text-paper cursor-pointer" />
      </button>
      {images.map(({ width, height, download_url }, index) => (
        <Image
          className={`overflow-clip object-cover ${index != imageIndex && "hidden"}`}
          key={download_url}
          src={download_url}
          alt="placeholder carousel"
          width={width}
          height={height}
        />
      ))}
      <button onClick={showNext} className="absolute inset-y-0 right-0 px-2">
        <CircleArrowRight className="text-paper cursor-pointer" />
      </button>
      <div className="absolute inset-x-0 bottom-0 m-2 flex justify-center">
        {images.map((images, index) => {
          return (
            <button
              key={index}
              className="text-paper cursor-pointer"
              onClick={() => setImageIndex(index)}
            >
              <CircleSmall
                size={16}
                className={`${imageIndex === index ? "fill-paper" : ""}`}
              />
            </button>
          );
        })}
      </div>
    </div>
  );
}
