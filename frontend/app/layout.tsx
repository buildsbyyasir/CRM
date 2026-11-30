import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";
export const metadata:Metadata={title:"CRM | Workspace",description:"An CRM workspace for contact records, departments, deals and activities, follow-ups, onboarding, and sales pipeline tracking."};
export default function RootLayout({children}:Readonly<{children:ReactNode}>){return <html lang="en"><body>{children}</body></html>}
