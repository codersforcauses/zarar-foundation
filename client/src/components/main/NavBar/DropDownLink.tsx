"use client";

interface DropDownLinkProps {
  label: string;
  onClick?: () => void;
}

export default function DropDownLink({ label, onClick }: DropDownLinkProps) {
  return (
    <div
      className="cursor-pointer p-4 transition hover:bg-green-300"
      onClick={onClick}
    >
      {label}
    </div>
  );
}
