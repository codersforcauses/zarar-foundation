import Image from "next/image";
import Link from "next/link";

import { Button } from "./button";

const FOUR_K_RES_WIDTH = 4096;
const FOUR_K_RES_HEIGHT = 2160;

type HeroProps = {
  img_src: string;
  img_alt: string;
  title?: string;
  subtitle?: string;
  donate?: boolean;
};

export function Hero({
  img_src,
  img_alt,
  title,
  subtitle,
  donate = true,
}: HeroProps) {
  return (
    <div className="relative aspect-2/1 max-h-[80vh] w-screen bg-black">
      <Image
        className="absolute top-0 left-0 z-0 h-full w-full object-cover"
        width={FOUR_K_RES_WIDTH}
        height={FOUR_K_RES_HEIGHT}
        src={img_src}
        alt={img_alt}
        preload={true}
      />
      <div className="absolute top-0 left-0 z-10 flex h-full w-full flex-col justify-center gap-4 px-[10vw]">
        <div className="flex flex-col gap-0">
          <h1 className="font-sans text-4xl font-bold text-white sm:text-5xl md:text-6xl">
            {title}
          </h1>
          <p className="font-sans text-base text-white sm:text-lg md:text-xl">
            {subtitle}
          </p>
        </div>
        {donate && (
          <Link href="/donate" className="w-fit">
            <Button
              type="button"
              className="bg-gold hover:bg-gold w-fit font-serif text-black hover:brightness-80 sm:text-lg md:text-xl"
            >
              Donate
            </Button>
          </Link>
        )}
      </div>
    </div>
  );
}
