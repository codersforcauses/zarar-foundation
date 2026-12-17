import Link from "next/link";

import { Button } from "./button";

type HeroProps = {
  img_src?: string;
  title?: string;
  subtitle?: string;
  donate?: boolean;
};

export function Hero({ img_src, title, subtitle, donate = true }: HeroProps) {
  return (
    <div className="flex aspect-2/1 max-h-[80vh] w-screen flex-col justify-center gap-4 bg-black p-[10vw]">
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
  );
}
