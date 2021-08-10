import hashlib, json, time
class ProcurementContract:
    def __init__(s,buyer,supplier,item,qty,unit_price,milestones):
        s.id=hashlib.md5(f"{buyer}{supplier}{time.time()}".encode()).hexdigest()[:12]
        s.buyer=buyer; s.supplier=supplier; s.item=item; s.qty=qty
        s.unit_price=unit_price; s.total=qty*unit_price; s.milestones=milestones
        s.status="active"; s.payments=[]; s.events=[]
    def complete_milestone(s,milestone_name):
        for m in s.milestones:
            if m["name"]==milestone_name and not m.get("completed"):
                m["completed"]=True; m["timestamp"]=time.time()
                payment=s.total*m["payment_pct"]
                s.payments.append({"milestone":milestone_name,"amount":round(payment,2)})
                s.events.append(f"Milestone '{milestone_name}' completed, ${payment:,.2f} released")
                if all(m.get("completed") for m in s.milestones): s.status="fulfilled"
                return True
        return False
    def summary(s):
        paid=sum(p["amount"] for p in s.payments)
        return {"contract_id":s.id,"status":s.status,"total":s.total,"paid":round(paid,2),
                "remaining":round(s.total-paid,2),"milestones_done":sum(1 for m in s.milestones if m.get("completed"))}
if __name__=="__main__":
    c=ProcurementContract("ACME","SupplierX","Widget-A",10000,2.50,
        [{"name":"PO Accepted","payment_pct":0.10},{"name":"Production Complete","payment_pct":0.40},
         {"name":"Shipped","payment_pct":0.30},{"name":"Delivered & Inspected","payment_pct":0.20}])
    c.complete_milestone("PO Accepted"); c.complete_milestone("Production Complete")
    print(c.summary()); print("Events:",c.events)
