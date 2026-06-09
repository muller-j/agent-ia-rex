import React, { createContext, useContext, useEffect, useReducer, useCallback } from "react";
import type { AuthState, AuthAction, User } from "../types/auth.ts";
import { authService } from "../services/authService.ts";

// --- State initial ---
const initialState: AuthState = {
  isAuthenticated: false,
  user: null,
  accessToken: null,
  refreshToken: null,
  loading: true, // true jusqu'à la vérification du localStorage
  error: null,
};

// --- Reducer ---
function authReducer(state: AuthState, action: AuthAction): AuthState {
  switch (action.type) {
    case "LOGIN_SUCCESS":
    case "RESTORE_SESSION":
      return {
        ...state,
        isAuthenticated: true,
        user: action.payload.user,
        accessToken: action.payload.accessToken,
        refreshToken: action.payload.refreshToken,
        loading: false,
        error: null,
      };
    case "LOGIN_FAILURE":
      return {
        ...state,
        isAuthenticated: false,
        user: null,
        accessToken: null,
        refreshToken: null,
        loading: false,
        error: action.payload,
      };
    case "LOGOUT":
      authService.logout();
      return {
        ...state,
        isAuthenticated: false,
        user: null,
        accessToken: null,
        refreshToken: null,
        loading: false,
        error: null,
      };
    case "SET_LOADING":
      return { ...state, loading: action.payload };
    case "CLEAR_ERROR":
      return { ...state, error: null };
    default:
      return state;
  }
}

// --- Interface du contexte ---
interface AuthContextType extends AuthState {
  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string, name: string) => Promise<void>;
  logout: () => void;
  clearError: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

// --- Provider ---
export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [state, dispatch] = useReducer(authReducer, initialState);

  // Restauration de session au montage
  useEffect(() => {
    const stored = authService.getStoredAuth();
    if (stored) {
      // On vérifie que le token est encore valide via /auth/me
      authService
        .getMe()
        .then((user: User) => {
          dispatch({
            type: "RESTORE_SESSION",
            payload: {
              user,
              accessToken: stored.accessToken,
              refreshToken: stored.refreshToken,
            },
          });
        })
        .catch(() => {
          // Token invalide ou expiré : on déconnecte
          authService.logout();
          dispatch({ type: "SET_LOADING", payload: false });
        });
    } else {
      dispatch({ type: "SET_LOADING", payload: false });
    }
  }, []);

  const login = useCallback(async (email: string, password: string) => {
    dispatch({ type: "SET_LOADING", payload: true });
    dispatch({ type: "CLEAR_ERROR" });
    try {
      const loginResponse = await authService.login({ email, password });

      // Récupérer les infos utilisateur
      localStorage.setItem("access_token", loginResponse.access_token);
      localStorage.setItem("refresh_token", loginResponse.refresh_token);

      const user = await authService.getMe();
      localStorage.setItem("user", JSON.stringify(user));

      dispatch({
        type: "LOGIN_SUCCESS",
        payload: {
          user,
          accessToken: loginResponse.access_token,
          refreshToken: loginResponse.refresh_token,
        },
      });
    } catch (err: unknown) {
      const message =
        err && typeof err === "object" && "response" in err
          ? (err as { response: { data: { detail: string } } }).response?.data?.detail || "Erreur de connexion"
          : "Erreur de connexion";
      dispatch({ type: "LOGIN_FAILURE", payload: message });
    }
  }, []);

  const register = useCallback(async (email: string, password: string, name: string) => {
    dispatch({ type: "SET_LOADING", payload: true });
    dispatch({ type: "CLEAR_ERROR" });
    try {
      await authService.register({ email, password, name });
      // Après inscription, on connecte automatiquement
      await login(email, password);
    } catch (err: unknown) {
      const message =
        err && typeof err === "object" && "response" in err
          ? (err as { response: { data: { detail: string } } }).response?.data?.detail || "Erreur d'inscription"
          : "Erreur d'inscription";
      dispatch({ type: "LOGIN_FAILURE", payload: message });
    }
  }, [login]);

  const logout = useCallback(() => {
    dispatch({ type: "LOGOUT" });
  }, []);

  const clearError = useCallback(() => {
    dispatch({ type: "CLEAR_ERROR" });
  }, []);

  return (
    <AuthContext.Provider
      value={{
        ...state,
        login,
        register,
        logout,
        clearError,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

// --- Hook ---
export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error("useAuth doit être utilisé à l'intérieur d'un AuthProvider");
  }
  return context;
};
