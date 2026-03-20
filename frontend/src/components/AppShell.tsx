import type { ReactNode } from "react";
import { NavLink } from "react-router-dom";
import { useAuth } from "../app/auth";

const links = [
  { to: "/", label: "Overview" },
  { to: "/animals", label: "Animals" },
  { to: "/sessions", label: "Sessions" },
  { to: "/missions", label: "Missions" },
  { to: "/assets", label: "Assets" },
];

export function AppShell({ children }: { children: ReactNode }) {
  const { role, setRole } = useAuth();

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <h1>UAV Bovine Re-ID</h1>
          <p>Cadastro cientifico, ingestao e trilha auditavel para o pipeline UAV-only.</p>
        </div>

        <nav className="nav" aria-label="Main navigation">
          {links.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              end={link.to === "/"}
              className={({ isActive }) => `nav-link${isActive ? " active" : ""}`}
            >
              {link.label}
            </NavLink>
          ))}
        </nav>

        <div className="sidebar-footer">
          <div className="field">
            <label htmlFor="role">Role</label>
            <select
              id="role"
              value={role}
              onChange={(event) => setRole(event.target.value as typeof role)}
            >
              <option value="admin">Admin</option>
              <option value="researcher">Researcher</option>
              <option value="annotator">Annotator</option>
            </select>
          </div>
        </div>
      </aside>

      <main className="content">{children}</main>
    </div>
  );
}
