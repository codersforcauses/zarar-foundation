import { ArrowRight } from "lucide-react";
import Link from "next/link";

import { NEWS_LIST_HREF } from "@/lib/news";

/** The centred "View More →" link under a grid of news cards. */
export default function MoreNewsLink() {
  return (
    <div className="mt-6 flex justify-center">
      <Link
        href={NEWS_LIST_HREF}
        className="text-forest inline-flex items-center gap-1 font-semibold hover:underline"
      >
        View More
        <ArrowRight aria-hidden className="size-4" />
      </Link>
    </div>
  );
}
