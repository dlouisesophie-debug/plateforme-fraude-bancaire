import { EXPORT_ROLES, canAccess } from "./roles";

describe("EXPORT_ROLES (export CSV et génération de rapports, CDC §4)", () => {
  it("autorise l'administrateur et l'agent financier", () => {
    expect(canAccess({ role: "admin" }, EXPORT_ROLES)).toBe(true);
    expect(canAccess({ role: "agent" }, EXPORT_ROLES)).toBe(true);
  });

  it("refuse l'analyste, comme l'API (403)", () => {
    expect(canAccess({ role: "analyst" }, EXPORT_ROLES)).toBe(false);
  });

  it("traite un superutilisateur sans rôle comme un admin", () => {
    expect(canAccess({ is_superuser: true, role: "" }, EXPORT_ROLES)).toBe(true);
  });

  it("refuse sans utilisateur connecté", () => {
    expect(canAccess(null, EXPORT_ROLES)).toBe(false);
  });
});
