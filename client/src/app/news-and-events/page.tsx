import Card from "@/components/main/Card/Card";
import Carousel from "@/components/main/Carousel/Carousel";
import { carouselPlaceholders } from "@/components/main/Carousel/carouselData";
import EventCard from "@/components/main/EventCard";
import GenericCard from "@/components/main/GenericCard";
import NewsCard from "@/components/main/NewsCard";
import ProjectCard from "@/components/main/ProjectCard";

export default function NewsAndEventsPage() {
  return (
    <>
      <div className="bg-gold space-y-3 p-6">
        <p className="text-accent"> Generic Cards </p>
        <GenericCard
          img_url="/card-image-placeholder-cat.jpg"
          original_img_width={1920}
          original_img_height={1285}
          top_subtitle_pretext=""
          top_subtitle="Category / Date"
          title="Title"
          mid_subtitle="Date / Location"
          body="Content / Description"
          body_truncated
          btn_text="Read More"
          is_large
        />
        <GenericCard
          img_url="/card-image-placeholder-cat.jpg"
          original_img_width={1920}
          original_img_height={1285}
          top_subtitle_pretext=""
          top_subtitle="Category / Date"
          title="Title"
          mid_subtitle="Date / Location"
          body="Content / Description"
          body_truncated={false}
          btn_text="Read More"
          is_large={false}
        />
      </div>
      <div className="bg-forest space-y-3 p-6">
        <p className="text-accent"> News Cards </p>
        <NewsCard
          img_data={{
            width: 1920,
            height: 1285,
            url: "/card-image-placeholder-cat.jpg",
          }}
          category="Category"
          date={"25 November 2026"}
          title="News Card Title. Only Show Two Lines Max. News Card Title. Only Show Two Lines Max."
          content="The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating."
          is_large
        />
        <NewsCard
          img_data={{
            width: 1920,
            height: 1285,
            url: "/card-image-placeholder-cat.jpg",
          }}
          category="Category"
          date={"25 November 2026"}
          title="News Card Title. Only Show Two Lines Max. News Card Title. Only Show Two Lines Max."
          content="The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating."
          is_large={false}
        />
      </div>
      <div className="bg-gold space-y-3 p-6">
        <p className="text-accent"> Event Cards </p>
        <EventCard
          img_data={{
            width: 1920,
            height: 1285,
            url: "/card-image-placeholder-cat.jpg",
          }}
          date={"25 November 2026"}
          is_upcoming
          title="Event Card Title"
          description="The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating."
          location="EZONE Central Giumelli Learning Studios 3 & 4, UWA"
          is_large
        />
        <EventCard
          img_data={{
            width: 1920,
            height: 1285,
            url: "/card-image-placeholder-cat.jpg",
          }}
          is_upcoming
          date="25 November 2026"
          title="Event Card Title"
          description="The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating. 
            The beginning of the news article's content, this should continue on for a three lines before truncating."
          location="EZONE Central Giumelli Learning Studios 3 & 4, UWA"
          is_large={false}
        />
      </div>
      <div className="bg-forest space-y-3 p-6">
        <p className="text-accent"> Project Cards </p>
        <ProjectCard
          img_data={{
            width: 1920,
            height: 1285,
            url: "/card-image-placeholder-cat.jpg",
          }}
          last_update={"25 November 2026"}
          title="Project Card Title"
          description="This description includes the summary of the project and should be displayed in full. 
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full."
          location="University of Western Australia, WA"
          is_large
        />
        <ProjectCard
          img_data={{
            width: 1920,
            height: 1285,
            url: "/card-image-placeholder-cat.jpg",
          }}
          last_update={"25 November 2026"}
          title="Project Card Title"
          description="This description includes the summary of the project and should be displayed in full. 
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full."
          location="University of Western Australia, WA"
          is_large={false}
        />
      </div>
      <div className="bg-gold space-y-3 p-6">
        <p className="text-accent"> Carousel </p>
        <Carousel images={carouselPlaceholders} />
      </div>
      <div className="bg-forest space-y-3 p-6">
        <p className="text-accent"> Generic Card 2 </p>
        <Card is_large />
        <Card is_large={false} />
      </div>
    </>
  );
}
