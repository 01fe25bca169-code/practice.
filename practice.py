# DevOps Branching Example

environment = input("Enter environment (dev/test/prod): ").lower()

if environment == "dev":
    print("Deploying application to Development Server")
elif environment == "test":
    print("Deploying application to Testing Server")
elif environment == "prod":
    print("Deploying application to Production Server")
else:
    print("Invalid environment selected")