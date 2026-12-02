import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { RouterProvider } from "react-router";

import { AppProvider, routerPath } from "@/app";
import "./styles/app.css";
import "./styles/colors.css";
import "./styles/dimensions.css";

createRoot(document.getElementById("timesheet-dashboard")!).render(
  <StrictMode>
    <AppProvider>
      <RouterProvider router={routerPath} />
    </AppProvider>
  </StrictMode>,
);
