export default function CardButton({ children }: React.PropsWithChildren) {
  return (
    <button className="mt-2 w-full cursor-pointer border px-4 py-2">
      {children /* More Info / Read More */}
    </button>
  );
}
