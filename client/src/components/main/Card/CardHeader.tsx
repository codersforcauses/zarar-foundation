interface CardHeaderProps extends React.PropsWithChildren {
  pretext?: string;
}

export default function CardHeader({ pretext, children }: CardHeaderProps) {
  return (
    <h6 className="text-card-foreground text-sm font-bold">
      {pretext} {children /* Category / Date */}
    </h6>
  );
}
