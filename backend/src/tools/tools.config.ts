export const tools = [
  {
    key: "contact_quality_score",
    name: "Contact quality score",
    description: "Prioritize CRM contacts using completeness and source quality; this is a heuristic, not a prediction of a person's worth.",
    fields: [
      { key: "email", label: "Email present", type: "boolean", default: true },
      { key: "phone", label: "Phone present", type: "boolean", default: true },
      { key: "company", label: "Company linked", type: "boolean", default: true },
      { key: "jobTitle", label: "Job title present", type: "boolean", default: false },
      { key: "source", label: "Source", type: "text", default: "REFERRAL" }
    ]
  }
] as const;
