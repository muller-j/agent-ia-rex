import React from "react";
import { useAuth } from "../contexts/AuthContext.tsx";

const DashboardPage: React.FC = () => {
  const { user, logout } = useAuth();

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <div style={styles.header}>
          <h1 style={styles.title}>Tableau de bord</h1>
          <button onClick={logout} style={styles.logoutButton}>
            Se déconnecter
          </button>
        </div>

        <div style={styles.welcome}>
          <div style={styles.avatar}>
            {user?.name?.charAt(0).toUpperCase() || "?"}
          </div>
          <div>
            <h2 style={styles.greeting}>Bienvenue, {user?.name} !</h2>
            <p style={styles.email}>{user?.email}</p>
          </div>
        </div>

        <div style={styles.infoCard}>
          <h3 style={styles.infoTitle}>Informations du compte</h3>
          <div style={styles.infoRow}>
            <span style={styles.infoLabel}>ID :</span>
            <span style={styles.infoValue}>{user?.id}</span>
          </div>
          <div style={styles.infoRow}>
            <span style={styles.infoLabel}>Email :</span>
            <span style={styles.infoValue}>{user?.email}</span>
          </div>
          <div style={styles.infoRow}>
            <span style={styles.infoLabel}>Nom :</span>
            <span style={styles.infoValue}>{user?.name}</span>
          </div>
          <div style={styles.infoRow}>
            <span style={styles.infoLabel}>Créé le :</span>
            <span style={styles.infoValue}>
              {user?.created_at
                ? new Date(user.created_at).toLocaleDateString("fr-FR")
                : "-"}
            </span>
          </div>
        </div>

        <div style={styles.successBanner}>
          ✓ Authentification réussie avec JWT
        </div>
      </div>
    </div>
  );
};

const styles: Record<string, React.CSSProperties> = {
  container: {
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    minHeight: "100vh",
    backgroundColor: "#f5f7fa",
    fontFamily: "system-ui, sans-serif",
  },
  card: {
    backgroundColor: "#fff",
    borderRadius: 12,
    padding: "40px 32px",
    boxShadow: "0 4px 24px rgba(0,0,0,0.08)",
    width: "100%",
    maxWidth: 500,
  },
  header: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: 32,
  },
  title: {
    fontSize: 24,
    fontWeight: 700,
    color: "#1a1a2e",
    margin: 0,
  },
  logoutButton: {
    padding: "8px 16px",
    borderRadius: 8,
    border: "1px solid #e5e7eb",
    backgroundColor: "#fff",
    color: "#666",
    fontSize: 14,
    cursor: "pointer",
    transition: "all 0.2s",
  },
  welcome: {
    display: "flex",
    alignItems: "center",
    gap: 16,
    marginBottom: 28,
    padding: 20,
    backgroundColor: "#f0f4ff",
    borderRadius: 10,
  },
  avatar: {
    width: 48,
    height: 48,
    borderRadius: "50%",
    backgroundColor: "#4f46e5",
    color: "#fff",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    fontSize: 20,
    fontWeight: 700,
  },
  greeting: {
    fontSize: 18,
    fontWeight: 600,
    color: "#1a1a2e",
    margin: 0,
  },
  email: {
    fontSize: 14,
    color: "#666",
    margin: "4px 0 0 0",
  },
  infoCard: {
    backgroundColor: "#f9fafb",
    borderRadius: 10,
    padding: 20,
    marginBottom: 20,
  },
  infoTitle: {
    fontSize: 16,
    fontWeight: 600,
    color: "#1a1a2e",
    margin: "0 0 16px 0",
  },
  infoRow: {
    display: "flex",
    justifyContent: "space-between",
    padding: "8px 0",
    borderBottom: "1px solid #f0f0f0",
  },
  infoLabel: {
    fontSize: 14,
    color: "#666",
    fontWeight: 500,
  },
  infoValue: {
    fontSize: 14,
    color: "#1a1a2e",
    fontWeight: 600,
  },
  successBanner: {
    backgroundColor: "#ecfdf5",
    color: "#059669",
    padding: "12px 16px",
    borderRadius: 8,
    fontSize: 14,
    fontWeight: 500,
    textAlign: "center",
  },
};

export default DashboardPage;
