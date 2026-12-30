#Appending a Tag to a Mutable Record Inside a Tuple
#A system stores an immutable user session tuple (session_id, username, active_roles_list). Add a new role "admin" to the user's active roles list without recreating the session tuple.

session = ("SES-9842", "arjun_k", ["viewer", "editor"])

session[2].append("admin")
print(session)


