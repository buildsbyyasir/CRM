import { resolveAction } from "./workflow";
describe("workflow actions", () => {
  it("maps valid actions to a status", () => { expect(resolveAction(Object.keys({"activate": "active", "start_leave": "on_leave", "return": "active", "offboard": "offboarded"})[0])).toBe(Object.values({"activate": "active", "start_leave": "on_leave", "return": "active", "offboard": "offboarded"})[0]); });
  it("rejects unsupported actions", () => { expect(() => resolveAction("not-a-real-action")).toThrow("Unsupported workflow action"); });
});
