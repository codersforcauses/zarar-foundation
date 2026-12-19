export default function CardTitle({ children }: React.PropsWithChildren) {
  return (
    <h1 className="text-ink line-clamp-2 text-xl text-wrap"> {children} </h1>
  );
}
