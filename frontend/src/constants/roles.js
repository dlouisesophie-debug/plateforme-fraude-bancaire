// Pages accessibles par rôle (CDC 5.1). L'admin voit tout.
export const NAV_ITEMS = [
  { to: "/", label: "Tableau de bord", roles: ["admin", "analyst", "agent"] },
  { to: "/transactions", label: "Transactions", roles: ["admin", "analyst", "agent"] },
  { to: "/transactions/new", label: "Nouvelle transaction", roles: ["admin", "agent"] },
  { to: "/alerts", label: "Alertes", roles: ["admin", "analyst"] },
  { to: "/reports", label: "Rapports", roles: ["admin", "agent"] },
  { to: "/users", label: "Utilisateurs", roles: ["admin"] },
  { to: "/model", label: "Modèle IA", roles: ["admin"] },
  { to: "/audit", label: "Audit", roles: ["admin"] },
];

// Export CSV des transactions et génération de rapports : Agent Financier ou
// Administrateur (CDC §4). L'API répond 403 à l'analyste.
export const EXPORT_ROLES = ["admin", "agent"];

// Un superutilisateur Django sans rôle métier est traité comme un admin,
// comme le fait la permission IsAdmin côté backend.
export function effectiveRole(user) {
  if (!user) return null;
  if (user.is_superuser) return "admin";
  return user.role || null;
}

export function canAccess(user, roles) {
  const role = effectiveRole(user);
  return Boolean(role && roles.includes(role));
}
