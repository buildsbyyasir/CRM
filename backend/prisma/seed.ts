import "dotenv/config";
import { PrismaClient } from "@prisma/client";
import * as bcrypt from "bcryptjs";
const prisma=new PrismaClient();
async function main(){
 const email="demo@crm.local";
 const found=await prisma.user.findUnique({where:{email}});
 if(found){ console.log("Demo workspace already seeded."); return; }
 const org=await prisma.organization.create({data:{name:"CRM Demo Workspace"}});
 const user=await prisma.user.create({data:{orgId:org.id,name:"Demo Owner",email,passwordHash:await bcrypt.hash("ChangeMe123!",12),role:"owner"}});
 const delegate=(prisma as any)["contact"];
 await delegate.createMany({data:[{"title": "Amelia Wilson", "status": "qualified", "priority": "high", "description": "Operations Director at Northstar Labs", "metadata": {"email":"amelia@example.com","phone":"+1-555-0101","company":"Northstar Labs","jobTitle":"Operations Director","source":"REFERRAL","estimatedValue":12000}, "orgId": "__ORG_ID__"}, {"title": "Lucas Taylor", "status": "new", "priority": "normal", "description": "Founder at Brightpath", "metadata": {"email":"lucas@example.com","company":"Brightpath","jobTitle":"Founder","source":"WEBSITE","estimatedValue":4500}, "orgId": "__ORG_ID__"}, {"title": "Sophia Anderson", "status": "customer", "priority": "normal", "description": "Customer at Cedar Works", "metadata": {"email":"sophia@example.com","phone":"+1-555-0103","company":"Cedar Works","source":"LINKEDIN","estimatedValue":9000}, "orgId": "__ORG_ID__"}] .map((x:any)=>({...x,orgId:org.id}))});
 const rows=await delegate.findMany({where:{orgId:org.id},select:{id:true,title:true}});
 await prisma.activity.createMany({data:rows.map((row:any)=>({orgId:org.id,recordId:row.id,actorId:user.id,action:"seed.created",details:`Demo record: ${row.title}`}))});
 console.log("Seeded CRM. Login: "+email+" / ChangeMe123!");
}
main().catch((e)=>{console.error(e);process.exit(1);}).finally(()=>prisma.$disconnect());
