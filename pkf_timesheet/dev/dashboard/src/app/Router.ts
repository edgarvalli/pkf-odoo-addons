import { createHashRouter } from "react-router";
import { Dashboard } from "@/components/pages";

export const routerPath = createHashRouter([
  {
    path: "",
    Component: Dashboard,
  },
]);
