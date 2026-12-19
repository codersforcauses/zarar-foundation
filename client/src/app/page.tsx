"use client";

import { Inter as FontSans } from "next/font/google";
import { useState } from "react";

import { Hero } from "@/components/ui/hero";
import { usePings } from "@/hooks/pings";
import { cn } from "@/lib/utils";

import { Button } from "../components/ui/button";

const fontSans = FontSans({
  subsets: ["latin"],
  variable: "--font-sans",
});

export default function Home() {
  const [clicked, setClicked] = useState(false);
  const { data, isLoading } = usePings({
    enabled: clicked,
  });

  return (
    <main
      className={cn(
        "flex min-h-screen flex-col items-center gap-4 font-sans",
        fontSans.variable,
      )}
    >
      <Hero
        img_src="/demo-background.jpg"
        img_alt="Demo img"
        title="About Us"
        subtitle="About the Zarar Foundation"
      />
      <h1 className="text-primary text-3xl">Test title</h1>
      <Button onClick={() => setClicked(true)}>
        {isLoading ? "Loading" : "Ping"}
      </Button>
      <p>
        Response from server: <span>{data as string}</span>
      </p>
    </main>
  );
}
