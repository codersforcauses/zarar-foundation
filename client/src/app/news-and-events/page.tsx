/* Temporary code to display card components in context. */
import EventCard from "@/components/main/Card/EventCard";
import { carouselPlaceholders } from "@/components/main/Card/mock_data/carouselData";
import { categoryPlaceholder } from "@/components/main/Card/mock_data/categoryData";
import { eventPlaceholder } from "@/components/main/Card/mock_data/eventData";
import { imagePlaceholder } from "@/components/main/Card/mock_data/imageData";
import { newsPlaceholder } from "@/components/main/Card/mock_data/newsData";
import { projectPlaceholder } from "@/components/main/Card/mock_data/projectData";
import { tagPlaceholder } from "@/components/main/Card/mock_data/tagData";
import NewsCard from "@/components/main/Card/NewsCard";
import ProjectCard from "@/components/main/Card/ProjectCard";

export default function NewsAndEventsPage() {
  // News Card
  const news_id = 0;
  const img_key_news: number = newsPlaceholder[news_id].cover_image_id;
  const category_key_news: number = newsPlaceholder[news_id].category_id;
  const tag_key_news: number = newsPlaceholder[news_id].tag_id;
  // Event Card
  const event_id = 0;
  const img_key_event: number = eventPlaceholder[event_id].cover_image_id;
  // Project Card
  const project_id = 0;
  const img_key_project: number = projectPlaceholder[project_id].cover_image_id;

  return (
    <>
      <div className="bg-forest space-y-3 p-6">
        <p className="text-accent"> News Cards </p>
        <NewsCard
          img_data={imagePlaceholder[img_key_news]}
          category={categoryPlaceholder[category_key_news].name}
          tag={tagPlaceholder[tag_key_news].name}
          date={newsPlaceholder[news_id].published_at}
          title={newsPlaceholder[news_id].title}
          content={newsPlaceholder[news_id].content}
          is_large
        />
        <NewsCard
          img_data={imagePlaceholder[img_key_news]}
          category={categoryPlaceholder[category_key_news].name}
          tag={tagPlaceholder[tag_key_news].name}
          date={newsPlaceholder[news_id].published_at}
          title={newsPlaceholder[news_id].title}
          content={newsPlaceholder[news_id].content}
          is_large={false}
        />
      </div>
      <div className="bg-gold space-y-3 p-6">
        <p className="text-accent"> Event Cards </p>
        <EventCard
          img_data={imagePlaceholder[img_key_event]}
          date={eventPlaceholder[event_id].start_at}
          is_upcoming={
            new Date(eventPlaceholder[event_id].start_at) > new Date()
          }
          title={eventPlaceholder[event_id].title}
          description={eventPlaceholder[event_id].description}
          location={eventPlaceholder[event_id].location}
          is_large
        />
        <EventCard
          img_data={imagePlaceholder[img_key_event]}
          is_upcoming={
            new Date(eventPlaceholder[event_id].start_at) > new Date()
          }
          date={eventPlaceholder[event_id].start_at}
          title={eventPlaceholder[event_id].title}
          description={eventPlaceholder[event_id].description}
          location={eventPlaceholder[event_id].location}
          is_large={false}
        />
      </div>
      <div className="bg-forest space-y-3 p-6">
        <p className="text-accent"> Project Cards </p>
        <ProjectCard
          carousel_img={carouselPlaceholders[img_key_project]}
          last_update={projectPlaceholder[project_id].updated_at}
          title={projectPlaceholder[project_id].title}
          description={projectPlaceholder[project_id].description}
          location={projectPlaceholder[project_id].location}
          is_large
        />
        <ProjectCard
          carousel_img={carouselPlaceholders[img_key_project]}
          last_update={projectPlaceholder[project_id].updated_at}
          title={projectPlaceholder[project_id].title}
          description={projectPlaceholder[project_id].description}
          location={projectPlaceholder[project_id].location}
          is_large={false}
        />
      </div>
    </>
  );
}
