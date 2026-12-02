import { useAppContext } from "@/hooks/useAppContext";
import { useEffect } from "react";

export function Dashboard() {
  const { orm } = useAppContext();

  useEffect(() => {
    orm
      .call({
        model: "pkf.timesheet.dashboard.service",
        method: "get_metadata",
      })
      .then((resp) => {
        console.log(resp);
      });
  }, []);
  return (
    <div className="d-flex flex-column flex-grow-1 min-h-0">
      <aside className="flex-grow-1 w-20 shadow-sm bg-white">Helo</aside>
    </div>
  );
}
