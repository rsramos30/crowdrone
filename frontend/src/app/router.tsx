import { createBrowserRouter } from "react-router-dom";
import { App } from "./App";
import { DashboardPage } from "../components/DashboardPage";
import { AnimalsPage } from "../features/animals/AnimalsPage";
import { AssetsPage } from "../features/assets/AssetsPage";
import { MissionsPage } from "../features/missions/MissionsPage";
import { SessionsPage } from "../features/sessions/SessionsPage";

export const router = createBrowserRouter([
  {
    path: "/",
    element: <App />,
    children: [
      { index: true, element: <DashboardPage /> },
      { path: "animals", element: <AnimalsPage /> },
      { path: "sessions", element: <SessionsPage /> },
      { path: "missions", element: <MissionsPage /> },
      { path: "assets", element: <AssetsPage /> },
    ],
  },
]);
