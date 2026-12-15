interface CardBackgroundProps extends React.PropsWithChildren {
  is_large: boolean;
}

export default function CardBackground({
  children,
  is_large,
}: CardBackgroundProps) {
  return (
    <div
      className={`bg-card flex justify-center p-2 ${is_large ? "w-75 md:w-full" : "w-75"}`}
    >
      {children}
    </div>
  );
}
