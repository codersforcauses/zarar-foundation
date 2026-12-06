export default function CardSubtitle({ children }: React.PropsWithChildren) {
  return (
    <h6 className="text-muted-foreground text-sm">
      {children /* Date / Location */}
    </h6>
  );
}
