import Carousel from "@/components/main/Carousel/Carousel";
import EventCard from "@/components/main/EventCard";
import NewsCard from "@/components/main/NewsCard";
import ProjectCard from "@/components/main/ProjectCard";
import { carouselPlaceholders } from "@/components/mock_data/carouselData";
import { categoryPlaceholder } from "@/components/mock_data/categoryData";
import { eventPlaceholder } from "@/components/mock_data/eventData";
import { imagePlaceholder } from "@/components/mock_data/imageData";
import { newsPlaceholder } from "@/components/mock_data/newsData";

export default function NewsAndEventsPage() {
  // Temporary
  const img_key_news: number = newsPlaceholder[0].cover_image_id;
  const category_key_news: number = newsPlaceholder[0].category_id;

  const img_key_event: number = eventPlaceholder[0].cover_image_id;

  return (
    <>
      <div className="bg-forest space-y-3 p-6">
        <p className="text-accent"> News Cards </p>
        <NewsCard
          img_data={imagePlaceholder[img_key_news]}
          category={categoryPlaceholder[category_key_news].name}
          tag="Tag"
          date={newsPlaceholder[0].published_at}
          title={newsPlaceholder[0].title}
          content={newsPlaceholder[0].content}
          is_large
        />
        <NewsCard
          img_data={imagePlaceholder[img_key_news]}
          category={categoryPlaceholder[category_key_news].name}
          tag="Tag"
          date={newsPlaceholder[0].published_at}
          title={newsPlaceholder[0].title}
          content={newsPlaceholder[0].content}
          is_large={false}
        />
      </div>
      <div className="bg-gold space-y-3 p-6">
        <p className="text-accent"> Event Cards </p>
        <EventCard
          img_data={imagePlaceholder[img_key_event]}
          date={eventPlaceholder[0].published_at}
          is_upcoming
          title={eventPlaceholder[0].title}
          description={eventPlaceholder[0].description}
          location={eventPlaceholder[0].location}
          is_large
        />
        <EventCard
          img_data={imagePlaceholder[img_key_event]}
          is_upcoming
          date={eventPlaceholder[0].published_at}
          title={eventPlaceholder[0].title}
          description={eventPlaceholder[0].description}
          location={eventPlaceholder[0].location}
          is_large={false}
        />
      </div>
      <div className="bg-forest space-y-3 p-6">
        <p className="text-accent"> Project Cards </p>
        <ProjectCard
          carousel_img={carouselPlaceholders}
          last_update={"25 November 2026"}
          title="Project Card Title"
          description="This description includes the summary of the project and should be displayed in full. 
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full. Variation in line.
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full.
            This description includes the summary of the project and should be displayed in full."
          location="University of Western Australia, WA"
          is_large
        />
        <ProjectCard
          carousel_img={carouselPlaceholders}
          last_update={"25 November 2026"}
          title="Project Card Title"
          description="This description includes the summary of the project and should be displayed in full. 
            This description includes the summary of the project and should be displayed in full. Variation in line.
            This description includes the summary of the project and should be displayed in full. A larger variation in line.
            This description includes the summary of the project and should be displayed in full. An even larger variation in line.
            This description includes the summary of the project and should be displayed in full. An even even larger variation in line.
            This description includes the summary of the project and should be displayed in full."
          location="University of Western Australia, WA"
          is_large={false}
        />
      </div>
      <div className="bg-gold space-y-3 p-6">
        <p className="text-accent"> Carousel </p>
        <Carousel images={carouselPlaceholders} />
      </div>
    </>
  );
}
