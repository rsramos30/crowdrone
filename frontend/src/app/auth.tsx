/* eslint-disable react-refresh/only-export-components */
import { createContext, useContext, useEffect, useState, type ReactNode } from "react";

type Role = "admin" | "researcher" | "annotator";

type AuthContextValue = {
  role: Role;
  setRole: (role: Role) => void;
  username: string;
};

const AuthContext = createContext<AuthContextValue | null>(null);
const STORAGE_KEY = "uav-bovine-reid-role";

export function AuthProvider({ children }: { children: ReactNode }) {
  const [role, setRole] = useState<Role>("researcher");

  useEffect(() => {
    const saved = window.localStorage.getItem(STORAGE_KEY) as Role | null;
    if (saved) {
      setRole(saved);
    }
  }, []);

  useEffect(() => {
    window.localStorage.setItem(STORAGE_KEY, role);
  }, [role]);

  return (
    <AuthContext.Provider value={{ role, setRole, username: "scientist-ui" }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth must be used within AuthProvider");
  }
  return context;
}
