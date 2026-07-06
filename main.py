from database import init_db, add_ticket, list_tickets
init_db()
while True:
    print("\n1.Add Ticket\n2.View Tickets\n3.Exit")
    c=input("Choice: ")
    if c=="1":
        t=input("Title: "); u=input("User: ")
        add_ticket(t,u)
    elif c=="2":
        for r in list_tickets(): print(r)
    else: break
