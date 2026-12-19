/** Shown while the article loads from the API. */
export default function NewsArticleLoading() {
  return (
    <div
      role="status"
      aria-live="polite"
      className="mx-auto w-full max-w-3xl animate-pulse px-4 py-8 md:py-12"
    >
      <span className="sr-only">Loading article…</span>
      <div aria-hidden className="space-y-4">
        <div className="bg-line h-4 w-28" />
        <div className="bg-line h-8 w-3/4" />
        <div className="bg-line aspect-square w-full md:aspect-720/230" />
        <div className="bg-line h-4 w-1/2" />
        <div className="bg-line h-4 w-full" />
        <div className="bg-line h-4 w-full" />
        <div className="bg-line h-4 w-2/3" />
      </div>
    </div>
  );
}
