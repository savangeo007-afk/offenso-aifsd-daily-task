#A payment gateway sometimes sends duplicate webhook events represented as (event_type, transaction_id). 
# Remove duplicates while preserving the exact arrival order.

events = [("charge", "TXN1"), ("refund", "TXN2"), ("charge", "TXN1"), ("charge", "TXN3")]

unique_events = []

for event in events :
    if event not in unique_events:
        unique_events.append(event)
print(unique_events)




