import { useFullHeight } from "@/hooks/useFullHeight";
import type { ReactNode } from "react";

export function AppContainer(props: { children: ReactNode }) {
  const { targetRef } = useFullHeight();
  return (
    <div ref={targetRef} className="d-flex flex-column min-h-0">
      {props.children}
    </div>
  );
}
