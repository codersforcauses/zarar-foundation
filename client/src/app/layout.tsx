import "@/styles/globals.css";

import type { Metadata } from "next";
import { Inter, Lora } from "next/font/google";

import Footer from "@/components/main/footer";
import NavBar from "@/components/main/NavBar/NavBar";
import Providers from "@/components/main/providers";

export const metadata: Metadata = {
  title: "Template - Please rename to project",
  description: "Home Page",
};

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });
const lora = Lora({ subsets: ["latin"], variable: "--font-lora" });

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={`${inter.variable} ${lora.variable} font-sans`}>
        <Providers>
          <NavBar />
          <main>{children}</main>
          <Footer />
        </Providers>
      </body>
    </html>
  );
}
