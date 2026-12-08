import dns.resolver 
domain = "broadridge.com"
answers = dns.resolver.resolve(domain,"A")
for answer in answers:
    print("IP Address:",answer)
