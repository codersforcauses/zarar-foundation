interface CardTitleProps extends React.PropsWithChildren {
  body_truncated: boolean;
}

export default function CardContent({
  body_truncated,
  children,
}: CardTitleProps) {
  return (
    <p
      className={`text-ink text-sm text-wrap ${body_truncated && "line-clamp-3"}`}
    >
      {children /* Content / Description */}
    </p>
  );
}
