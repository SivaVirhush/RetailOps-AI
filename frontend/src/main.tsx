import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router-dom";

import { Shell } from "./components/Shell";
import "./index.css";
import { ArchitecturePage } from "./pages/ArchitecturePage";
import { AssistantDashboard } from "./pages/AssistantDashboard";
import { InventoryPage } from "./pages/InventoryPage";
import { KnowledgeBasePage } from "./pages/KnowledgeBasePage";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <BrowserRouter>
      <Routes>
        <Route element={<Shell />}>
          <Route index element={<AssistantDashboard />} />
          <Route path="inventory" element={<InventoryPage />} />
          <Route path="knowledge" element={<KnowledgeBasePage />} />
          <Route path="architecture" element={<ArchitecturePage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  </React.StrictMode>
);
