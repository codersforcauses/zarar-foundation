import os from "node:os";

import isInsideContainer from "is-inside-container";

const isWindowsDevContainer = () =>
  os.release().toLowerCase().includes("microsoft") && isInsideContainer();

// Cover images are served by Django at <backend>/media/... . next/image only
// loads images from hosts listed in remotePatterns, so allow the backend's
// media folder. NEXT_PUBLIC_BACKEND_URL is e.g. "http://localhost:8000/api".
const backendMedia = process.env.NEXT_PUBLIC_BACKEND_URL
  ? [new URL("/media/**", process.env.NEXT_PUBLIC_BACKEND_URL)]
  : [];

/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Host for placeholder images
  images: {
    remotePatterns: [new URL("https://picsum.photos/**"), ...backendMedia],
    // In development Django runs on localhost, which next/image blocks by
    // default. Allow it only in development, never in production.
    dangerouslyAllowLocalIP: process.env.NODE_ENV === "development",
  },
  // dumb fix for windows docker
  webpack: isWindowsDevContainer()
    ? (config) => {
        config.watchOptions = {
          poll: 1000,
          aggregateTimeout: 300,
        };
        return config;
      }
    : undefined,
};

export default nextConfig;
