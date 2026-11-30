export const project = {
  name: "CRM",
  tagline: "Manage contacts, companies, deals, activities, and your sales pipeline.",
  description: "A multi-tenant CRM MVP for contact and company records, sales opportunities, pipeline stages, tasks, follow-up history, and contact quality scoring.",
  entity: "Contact",
  plural: "Contacts",
  statuses: ["new", "qualified", "customer", "inactive"],
  defaultStatus: "new",
  actions: [
    { key: "qualify", label: "Qualify", status: "qualified" },
    { key: "convert", label: "Convert to customer", status: "customer" },
    { key: "deactivate", label: "Deactivate", status: "inactive" },
  ],
  fields: [
    { key: "email", label: "Email", type: "email" },
    { key: "phone", label: "Phone", type: "text" },
    { key: "company", label: "Company", type: "text" },
    { key: "jobTitle", label: "Job title", type: "text" },
    { key: "source", label: "Lead source", type: "text" },
    { key: "estimatedValue", label: "Estimated value", type: "number" },
  ],
  children: ["Companies", "Deals", "Activities", "Tasks", "Notes"],
  delegate: "contact",
} as const;
