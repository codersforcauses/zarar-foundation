"use client";

/** Shown when the news API fails. */
export default function NewsError({
  retry,
}: {
  error: Error & { digest?: string };
  retry: () => void;
}) {
  return (
    <div
      role="alert"
      className="mx-auto w-full max-w-3xl space-y-4 px-4 py-16 text-center"
    >
      <h1 className="text-2xl font-semibold text-black">
        We couldn&apos;t load the news
      </h1>
      <p className="text-brand-muted">
        Something went wrong on our side. Please try again in a moment.
      </p>
      <button
        type="button"
        onClick={retry}
        className="border-forest text-forest h-12 cursor-pointer border-2 px-6 font-semibold"
      >
        Try again
      </button>
    </div>
  );
}
