\# URL Shortener (DevOps learning project)



Turns a long link into a short code that redirects to it.



\## How it works



Browser -> Kubernetes Service -> app pods (Python) -> DynamoDB (Floci)



\## Tools



\- Docker and Docker Compose: package and run the app

\- Terraform: create the DynamoDB table

\- GitHub Actions: build the image and check the app starts

\- Kubernetes: run copies of the app, scale and roll back

\- Floci: local AWS emulator (not yet tested on real AWS)



\## A problem I solved

