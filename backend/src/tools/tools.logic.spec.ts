import { runDomainTool } from "./tools.logic";

describe("CRM business logic", () => {
  it("returns a valid result for the demo input", () => {
    const result = runDomainTool("leave_balance", {annualEntitlement:20,daysUsed:5,pendingDays:2});
    expect(result).toBeDefined();
  });

  it("rejects invalid input", () => {
    expect(runDomainTool("leave_balance",{annualEntitlement:20,daysUsed:18,pendingDays:3})).toThrow();
  });

  it("rejects unknown tool keys", () => {
    expect(() => runDomainTool("unknown_tool", {})).toThrow("Unknown tool.");
  });
});
