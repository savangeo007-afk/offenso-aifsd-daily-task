#A payment gateway sometimes sends duplicate webhook events represented as (event_type, transaction_id). 
# Remove duplicates while preserving the exact arrival order.

events = [("charge", "TXN1"), ("refund", "TXN2"), ("charge", "TXN1"), ("charge", "TXN3")]

unique_events = []
duplicated_event = set()

for event in events :
    if event not in duplicated_event:
        unique_events.append(event)
        duplicated_event.add(event)
print(unique_events)




events = [("charge", "TXN1"), ("refund", "TXN2"), ("charge", "TXN1"), ("charge", "TXN3")]

unique_events = []
seen = set()

for event in events:
    if event not in seen:
        unique_events.append(event)
        seen.add(event)

print(unique_events)