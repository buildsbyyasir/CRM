export const transitions: Record<string, string> = {
  "activate": "active",
  "start_leave": "on_leave",
  "return": "active",
  "offboard": "offboarded"
};
export function resolveAction(action: string): string {
  const next = transitions[action];
  if (!next) throw new Error(`Unsupported workflow action: ${action}`);
  return next;
}
