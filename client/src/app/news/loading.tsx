/** Shown while the news list loads from the API. */
export default function NewsLoading() {
  return (
    <div
      role="status"
      aria-live="polite"
      className="mx-auto w-full max-w-5xl animate-pulse px-4 py-12"
    >
      <span className="sr-only">Loading news…</span>
      <div aria-hidden className="grid gap-6 md:grid-cols-3">
        {Array.from({ length: 6 }, (_, index) => (
          <div key={index} className="bg-line h-96 w-full" />
        ))}
      </div>
    </div>
  );
}
