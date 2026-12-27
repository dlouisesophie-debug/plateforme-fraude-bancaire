export const TRANSACTION_STATUS_CHOICES = [
  { value: "pending", label: "En attente" },
  { value: "legitimate", label: "Légitime" },
  { value: "fraudulent", label: "Frauduleuse" },
  { value: "under_review", label: "En cours d'examen" },
];

export const CHANNEL_CHOICES = [
  { value: "card", label: "Carte" },
  { value: "mobile_money", label: "Mobile Money" },
  { value: "transfer", label: "Virement" },
  { value: "online", label: "Paiement en ligne" },
];

// Familles de modèles : un modèle actif par famille, chacun avec son seuil.
export const MODEL_FAMILY_CHOICES = [
  { value: "carte", label: "Carte (et autres canaux)" },
  { value: "mobile_money", label: "Mobile Money" },
];

// Types d'opération mobile money : variable du modèle mobile money (données PaySim).
export const OPERATION_TYPE_CHOICES = [
  { value: "cash_in", label: "Dépôt" },
  { value: "cash_out", label: "Retrait" },
  { value: "transfer", label: "Transfert" },
  { value: "payment", label: "Paiement" },
  { value: "debit", label: "Débit vers un compte bancaire" },
];

export const ALERT_STATUS_CHOICES = [
  { value: "open", label: "Ouverte" },
  { value: "confirmed", label: "Fraude confirmée" },
  { value: "rejected", label: "Rejetée" },
  { value: "resolved", label: "Résolue" },
];

export const SEVERITY_CHOICES = [
  { value: "low", label: "Faible" },
  { value: "medium", label: "Moyenne" },
  { value: "high", label: "Élevée" },
  { value: "critical", label: "Critique" },
];

export const ROLE_CHOICES = [
  { value: "admin", label: "Administrateur" },
  { value: "analyst", label: "Analyste Fraude" },
  { value: "agent", label: "Agent Financier" },
];

export const ALGORITHM_CHOICES = [
  { value: "logistic_regression", label: "Régression logistique" },
  { value: "random_forest", label: "Random Forest" },
  { value: "xgboost", label: "XGBoost" },
];

export const REPORT_TYPE_CHOICES = [
  { value: "pdf", label: "PDF" },
  { value: "csv", label: "CSV" },
];

// EF-20 : actions nommées du journal d'audit. Les autres écritures arrivent
// sous la forme "MÉTHODE /chemin" et s'affichent telles quelles (labelFor
// retombe sur la valeur brute si elle n'est pas dans cette liste).
export const AUDIT_ACTION_CHOICES = [
  { value: "LOGIN_SUCCESS", label: "Connexion réussie" },
  { value: "LOGIN_FAILED", label: "Connexion échouée" },
  { value: "USER_CREATED", label: "Compte créé" },
  { value: "USER_UPDATED", label: "Compte modifié" },
  { value: "USER_DELETED", label: "Compte supprimé" },
];

// Catégories et régions connues du pipeline ML (pipeline["categories_connues"]
// et pipeline["regions_connues"]) : une valeur hors liste est ignorée par le modèle.
export const CATEGORY_CHOICES = [
  { value: "achats", label: "Achats" },
  { value: "achats_en_ligne", label: "Achats en ligne" },
  { value: "auto_transport", label: "Auto / Transport" },
  { value: "courses", label: "Courses" },
  { value: "courses_en_ligne", label: "Courses en ligne" },
  { value: "divers", label: "Divers" },
  { value: "divers_en_ligne", label: "Divers en ligne" },
  { value: "divertissement", label: "Divertissement" },
  { value: "enfants_animaux", label: "Enfants / Animaux" },
  { value: "maison", label: "Maison" },
  { value: "restauration", label: "Restauration" },
  { value: "sante_sport", label: "Santé / Sport" },
  { value: "soins_personnels", label: "Soins personnels" },
  { value: "voyage", label: "Voyage" },
];

// Les 14 régions du Sénégal, écrites comme dans les données du modèle carte
// (regions_connues) : une région mal orthographiée serait inconnue du modèle.
export const REGION_CHOICES = [
  "Dakar",
  "Diourbel",
  "Fatick",
  "Kaffrine",
  "Kaolack",
  "Kédougou",
  "Kolda",
  "Louga",
  "Matam",
  "Saint-Louis",
  "Sédhiou",
  "Tambacounda",
  "Thiès",
  "Ziguinchor",
].map((r) => ({ value: r, label: r }));

export function labelFor(choices, value) {
  return choices.find((c) => c.value === value)?.label ?? value;
}
