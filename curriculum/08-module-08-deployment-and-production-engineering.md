# Module 08: Deployment and Production Engineering

*Software Engineering Academy · Programme A: Software Engineering*
*Intermediate · 4-5 weeks · 20 lessons · 8-10 hours/week*

**Prerequisites:** Modules 01-07

**Primary stack:** Linux, Bash, GitHub, Node.js, TypeScript, Next.js, PostgreSQL, Docker, Docker Compose, Nginx, GitHub Actions and a cloud VPS.

## 1. Module purpose

Writing an application locally is only part of software engineering. A professional developer must also understand how to make that application available to real users, keep it running, monitor its behaviour and recover it when something goes wrong.

This module teaches students how to move software from a development environment into a production environment.

Students will learn how servers operate, how applications are configured, how Docker packages software, how domains and HTTPS work, how deployments are automated and how production systems are monitored.

The central principle is:

- A software application is not production-ready simply because it works on a developer's computer.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Explain the differences between development, staging and production.
2. Navigate and administer a Linux server using the command line.
3. Understand basic networking, ports, DNS and HTTP.
4. Configure applications using environment variables.
5. Protect credentials and application secrets.
6. Build production-ready frontend and backend applications.
7. Create Docker images and containers.
8. Use Docker Compose to run multi-service applications.
9. Configure Nginx as a reverse proxy.
10. Connect domains and configure HTTPS.
11. Build automated CI/CD workflows.
12. Deploy applications to a cloud server.
13. Configure application logs and basic monitoring.
14. Back up and restore databases.
15. Investigate and resolve common production failures.
16. Document deployment and operational procedures.

## 3. Curriculum: 20 lessons

| # | Lesson | Main subject |
|---|---|---|
| 01 | Understanding Production Environments | Development, staging and production |
| 02 | Linux Fundamentals for Developers | Filesystems, permissions and processes |
| 03 | Linux Server Administration | SSH, users, services and system resources |
| 04 | Networking Fundamentals | IP addresses, ports, TCP, HTTP and firewalls |
| 05 | Domain Names and DNS | Domains, records and resolution |
| 06 | Environment Variables and Secrets | Configuration and credential protection |
| 07 | Production Application Builds | Build processes and production configuration |
| 08 | Introduction to Docker | Images, containers and Dockerfiles |
| 09 | Docker Compose | Running multi-container applications |
| 10 | Persistent Storage and Container Networking | Volumes, networks and service communication |
| 11 | Reverse Proxies with Nginx | Routing and application exposure |
| 12 | HTTPS and SSL Certificates | TLS, certificates and secure connections |
| 13 | CI/CD Fundamentals | Continuous integration and delivery |
| 14 | GitHub Actions in Practice | Automated workflows and deployment pipelines |
| 15 | Cloud Infrastructure Fundamentals | VPS, cloud resources and deployment architecture |
| 16 | Deploying a Full-Stack Application | Frontend, backend and database deployment |
| 17 | Logging and Monitoring | Application health and system visibility |
| 18 | Database Backups and Disaster Recovery | Backup strategies and restoration |
| 19 | Production Troubleshooting and Reliability | Incidents, recovery and operational practices |
| 20 | Project: Production Deployment | Deploy and operate a complete application |

## 4. Lesson specifications and narration

### Lesson 01: Understanding Production Environments

Learning objective: Understand the environments used to develop, test and operate software.

#### Narration script

When developers build software, they usually work in an environment on their own computers.

This is called the development environment.

It contains the tools, source code, dependencies and configuration required to build and test the application.

However, developers should not normally experiment directly on the system used by real customers.

That is why professional teams separate their environments.

A typical setup contains development, staging and production.

Development is where developers implement features and investigate problems.

Staging is a controlled environment used to test changes before release. Ideally, it resembles production in its configuration and behaviour, while using appropriate test data and credentials.

Production is the live environment where the application serves its actual users.

These environments should have separate configurations, credentials and data access.

A mistake in development should not be able to accidentally modify production records.

For example, a developer testing a customer deletion feature should be working with test data, not the real customer database.

Environment separation is an important foundation for reliable software delivery.

#### Code demonstration

Show three configurations for the same application, each connecting to a different database and using different credentials.

#### Visual storyboard

**Three application environments**

| Environment | Purpose |
|---|---|
| Development | Local development and experimentation |
| Staging | Pre-release testing |
| Production | Live users and real operations |

Each environment should have appropriately separated configuration, credentials and data.

#### Practical exercise

Create a configuration plan for a customer management application with separate development, staging and production environments.

#### Knowledge check

1. Why should development and production databases be separated?

2. What is the purpose of staging?

3. Should production credentials be committed to Git?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Development data is often test data that is reset or changed freely. Separation protects real customer data from accidental changes, deletions and exposure during development.
2. Staging is a production-like environment for testing releases with realistic configuration before they reach real users.
3. No. They belong in a secrets manager or the server's protected environment configuration, and any committed credential must be rotated.

**Competency:** `PRODUCTION_ENVIRONMENTS_01`

### Lesson 02: Linux Fundamentals for Developers

Learning objective: Navigate a Linux filesystem and use essential terminal commands.

#### Narration script

Linux is widely used to operate servers, cloud infrastructure and software applications.

Many developers interact with Linux servers through a terminal rather than a graphical desktop.

The terminal allows you to execute commands, inspect files, manage processes and configure the operating system.

A Linux filesystem begins at the root directory, represented by a forward slash.

Directories such as /etc, /var, /home and /usr have different responsibilities.

For example, /etc commonly contains system configuration files, while /var/log commonly stores logs.

Developers should understand basic commands such as pwd, ls, cd, mkdir, cp, mv, rm, cat and grep.

They should also understand the difference between absolute and relative file paths.

Linux permissions control who can read, write or execute files.

Understanding these concepts makes it possible to operate and troubleshoot servers confidently.

#### Visual direction

- Linux directory tree drawn from / with /etc, /var, /home and /usr labelled by purpose.
- Terminal capture of navigation, file creation, permissions and process commands.
- Permission string -rwxr-x--- decoded into owner, group and others.

#### Code demonstration

```bash
pwd
ls -la
mkdir deployment-lab
cd deployment-lab
touch app.log
echo "Application started" > app.log
cat app.log
grep "started" app.log
```

#### Practical exercise

Navigate a Linux environment, create a directory structure, manage files and inspect permissions.

#### Knowledge check

1. What is the purpose of /var/log? What does chmod do?

2. What does sudo do?

3. How can you see which processes are using the most CPU or memory?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. /var/log holds system and application log files. chmod changes a file's permissions, which control who can read, write and execute it.
2. It runs a single command with elevated, usually root, privileges for an authorised user.
3. With top or htop, or ps aux sorted by usage.

**Competency:** `LINUX_FUNDAMENTALS_01`

### Lesson 03: Linux Server Administration

Learning objective: Connect to and administer a remote Linux server.

#### Narration script

A cloud server is a computer that runs software and makes services available over a network.

Developers commonly administer remote Linux servers using SSH, which stands for Secure Shell.

SSH provides an encrypted connection between the local computer and the remote server.

A developer can use SSH to inspect the server, install software, manage application processes and investigate problems.

A server also contains users and permission groups.

Applications should not automatically run with unrestricted administrator privileges.

A dedicated application user with limited permissions is usually a safer choice.

Linux services can be managed using tools such as systemd.

Developers should understand how to inspect running services, restart failed services and examine system resource usage.

Server administration requires care. A command executed with elevated privileges can modify critical system files or disrupt running applications.

#### Visual direction

- Fresh server hardening checklist ticked off live: updates, new user, SSH keys, disabling root login, firewall.
- systemd unit file for the application, with systemctl status showing it running.
- journalctl output following the service logs.

#### Code demonstration

```bash
ssh deploy@your-server-ip

whoami
```

hostname · uptime · free -h · df -h · systemctl status nginx

```bash
journalctl -u nginx --since "30 minutes ago"
```

#### Practical exercise

Connect to a disposable Linux server, inspect its resources and create a non-root deployment user.

#### Knowledge check

1. Why should an application normally run as a restricted user instead of root?

2. Why use SSH keys instead of passwords?

3. What does a systemd service provide for an application?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. If the application is compromised, an attacker only gains that user's limited permissions rather than full control of the server.
2. Keys are far harder to guess or brute-force, and password logins can then be disabled entirely.
3. Automatic start at boot, restart on failure, log collection and standard start and stop commands.

**Competency:** `LINUX_SERVER_ADMINISTRATION_01`

### Lesson 04: Networking Fundamentals

Learning objective: Understand how applications communicate over networks.

#### Narration script

When a user opens a web application, their browser communicates with a server over a network.

To understand deployment, developers need to understand a few basic networking concepts.

An IP address identifies a network interface.

A port identifies a particular service or communication endpoint on a machine.

For example, an application might listen on port 3000, while a web server listens on port 80 for HTTP traffic and port 443 for HTTPS traffic.

TCP provides reliable, ordered communication between endpoints.

HTTP defines how web clients and servers exchange requests and responses.

A firewall controls which network connections are allowed.

A server might expose ports 80 and 443 publicly while keeping its database port accessible only to trusted internal services.

This is an important security principle: not every service running on a server should be publicly accessible.

#### Visual direction

- Packet journey from a laptop through the internet to a server's IP address and port.
- A server drawn as a building with numbered doors for ports 22, 80, 443 and 5432.
- Firewall rules allowing 22, 80 and 443 while blocking the database port.

#### Code demonstration

```bash
ip addr
ss -tulpn
curl -I https://example.com
ping -c 4 example.com
```

Explain the purpose of each command and why ping alone cannot establish that a web application is healthy.

#### Practical exercise

Inspect a server's listening ports and document which services should be publicly accessible.

#### Knowledge check

1. What is the difference between an IP address and a port?

2. Why should a production database normally not be publicly exposed?

3. What does HTTPS add to HTTP?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. An IP address identifies a machine on a network. A port identifies a specific service on that machine.
2. An exposed database can be attacked directly through brute-force or exploits. Keeping it internal means only the application can reach it.
3. Encryption, server authentication through certificates and integrity protection, so data cannot be read or altered in transit.

**Competency:** `NETWORKING_FUNDAMENTALS_01`

### Lesson 05: Domain Names and DNS

Learning objective: Understand how domain names direct users to servers.

#### Narration script

People usually access websites through domain names rather than remembering numerical IP addresses.

The Domain Name System, or DNS, translates domain names into information that allows clients to locate services.

For example, when someone enters example.com, their device performs DNS resolution to discover where the website is hosted.

Different DNS record types perform different functions.

An A record maps a domain name to an IPv4 address.

An AAAA record maps a domain name to an IPv6 address.

A CNAME record creates an alias to another domain name.

MX records identify mail servers.

TXT records can contain information used for verification and email authentication.

A domain can also have subdomains.

For example, a company might use app.example.com for its application and api.example.com for its API.

DNS changes may take time to become visible everywhere because DNS information is cached.

Understanding DNS helps developers configure production websites and troubleshoot connectivity problems.

#### Visual direction

- DNS lookup animation from browser to resolver to root, TLD and authoritative servers and back with an IP address.
- DNS records table for a domain: A, AAAA, CNAME, MX, TXT.
- dig output for the academy domain with the TTL highlighted.

#### Code demonstration

```bash
dig example.com
dig A example.com
dig MX example.com
nslookup example.com
```

#### Practical exercise

Design the DNS configuration for a frontend application, backend API and business email service.

#### Knowledge check

1. What is the difference between an A record and a CNAME record?

2. What is TTL in a DNS record?

3. Why might a DNS change not appear immediately for everyone?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. An A record maps a name directly to an IPv4 address. A CNAME record makes a name an alias of another name, which is then resolved to an address.
2. Time to live: how long resolvers may cache the record before looking it up again.
3. Resolvers keep cached answers until the old record's TTL expires.

**Competency:** `DNS_DOMAIN_CONFIGURATION_01`

### Lesson 06: Environment Variables and Secrets

Learning objective: Configure applications safely without exposing sensitive information.

#### Narration script

Applications often require configuration values that differ between environments.

These may include database connection strings, API keys, payment credentials, encryption keys and application URLs.

Environment variables allow applications to receive configuration without embedding every value directly into source code.

For example, a backend application might read its database connection string from DATABASE_URL.

However, environment variables are not automatically secure.

They must be protected from unauthorised access, accidental logging, source-control exposure and insecure deployment configuration.

A frontend application requires additional care.

Values exposed to browser code are not secret, even if they originally came from environment variables.

For example, a public API URL may be exposed to the browser, but a private database password must remain on the server.

Production secrets should be stored in an appropriately protected deployment configuration or secrets-management system.

They should also be rotated when exposure is suspected.

#### Visual direction

- A browser's developer tools exposing a key bundled into frontend code.
- .env file stored locally, excluded by .gitignore, with .env.example committed instead.
- Secret flow from a secrets manager into the production environment at start-up.

#### Code demonstration

```javascript
const databaseUrl = process.env.DATABASE_URL;

if (!databaseUrl) {
  throw new Error("DATABASE_URL is required");
}
```

Explain the difference between server-only variables and deliberately public frontend configuration.

#### Practical exercise

Configure a sample application using separate development and production environment variables without committing secrets.

#### Knowledge check

1. Why is a database password unsafe in frontend code?

2. Why should .env files generally be excluded from Git?

3. Are environment variables always secret?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Frontend code is downloaded to every user's browser, so anyone can read the password and connect to the database directly.
2. They usually contain secrets and machine-specific settings. A committed .env exposes those secrets to anyone with repository access.
3. No. They are a way of supplying configuration. Some values, such as a port or a log level, are not secret, while others are, and must be protected.

**Competency:** `ENVIRONMENT_VARIABLES_SECRETS_01`

### Lesson 07: Production Application Builds

Learning objective: Understand how application source code becomes a production-ready build.

#### Narration script

Applications are often developed using tools that provide debugging features, automatic reloads and development-only functionality.

These features are useful during development but are not necessarily appropriate for production.

A production build prepares the application for deployment.

For a Next.js application, this normally involves compiling and optimising application code and generating the required production output.

The production server should run using the intended production configuration.

Developers should verify that the application builds successfully, that required dependencies are available and that the application can start in the target environment.

Build failures should be investigated rather than ignored.

A successful build also does not guarantee that the application will operate correctly after deployment. Runtime configuration, database connectivity and external integrations still need to be tested.

#### Visual direction

- Development and production builds compared by size, speed and debugging features.
- Build command output producing an optimised bundle and compiled server files.
- A production process started with NODE_ENV=production and a process manager.

#### Code demonstration

```bash
npm ci
npm run build
npm run start
```

Explain dependency installation, production compilation and application startup.

#### Practical exercise

Build a supplied Next.js application and verify that it starts in production mode.

#### Knowledge check

1. Why is running a development server in production generally inappropriate?

2. Why should the build process be repeatable?

3. What is a lockfile used for?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Development servers prioritise fast reloads and debugging over performance and security. They are slower and may expose detailed errors and source information.
2. The same source must produce the same output in every environment, so what was tested is what is deployed.
3. It pins the exact versions of every dependency, so installs are consistent across machines and over time.

**Competency:** `PRODUCTION_BUILD_PROCESS_01`

### Lesson 08: Introduction to Docker

Learning objective: Understand images, containers and Dockerfiles.

#### Narration script

One common deployment problem is that software behaves differently on different computers.

An application may work on a developer's machine but fail on a server because the operating system, runtime or dependencies differ.

Docker helps address this problem by packaging applications into containers.

A Docker image is a packaged template containing the application and its required runtime components.

A container is a running instance of an image.

A Dockerfile describes how to build an image.

For example, a Node.js application might use a Node runtime, install dependencies, copy source files and execute a production command.

Containers are isolated processes, but they share the host operating system kernel. They are not equivalent to full virtual machines and should not be treated as an automatic security boundary.

Docker makes application deployment more repeatable, but images must still be configured, updated and secured properly.

#### Visual direction

- Image drawn as a recipe with stacked layers and containers as meals made from it.
- Dockerfile written line by line, with each instruction creating a layer.
- docker build and docker run in the terminal, with the application responding in the browser.

#### Code demonstration

```dockerfile
FROM node:22-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .

RUN npm run build

EXPOSE 3000

CMD ["npm", "run", "start"]
```

Explain why production Dockerfiles should use controlled dependencies, suitable build stages, a restricted runtime user and an appropriate .dockerignore.

#### Practical exercise

Containerise a simple Node.js application and run it locally.

#### Knowledge check

1. What is the difference between a Docker image and a container?

2. What is the purpose of a Dockerfile?

3. Why should containers not automatically run as root?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. An image is a read-only template containing the application and its dependencies. A container is a running instance created from an image.
2. It defines, step by step, how to build the image: the base image, files to copy, commands to run and how to start the application.
3. If the application is compromised, a root user inside the container has more power to damage the container and attempt to escape to the host.

**Competency:** `DOCKER_FUNDAMENTALS_01`

### Lesson 09: Docker Compose

Learning objective: Run multiple application services together.

#### Narration script

Most real applications consist of several connected services.

A business management application might have a frontend, backend and PostgreSQL database.

Running each service independently can become difficult to manage.

Docker Compose allows developers to define and operate multiple containers through a single configuration file.

The configuration describes the services, their images or build instructions, their networks, volumes and environment settings.

For example, the backend can communicate with PostgreSQL through an internal service name rather than relying on a public database address.

Compose also supports service dependencies and health checks.

However, service startup order does not automatically mean a dependency is ready to accept connections. Applications should implement retry logic or readiness checks where appropriate.

#### Visual direction

- docker-compose.yml shown beside a diagram of the app, database and proxy services it defines.
- docker compose up starting the services in order, with health checks turning green.
- Internal network diagram with only the proxy port published to the host.

#### Code demonstration

```yaml
services:
  api:
    build: ./api
    ports:
      - "3001:3001"
    environment:
      DATABASE_URL: postgresql://app:example@db:5432/business
    depends_on:
      db:
        condition: service_healthy

  db:
    image: postgres:17
    environment:
      POSTGRES_DB: business
      POSTGRES_USER: app
      POSTGRES_PASSWORD: example
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app -d business"]
      interval: 5s
      timeout: 3s
      retries: 10

volumes:
  postgres_data:
```

This is a local educational example. Production secrets must be supplied securely, not embedded as shown.

#### Practical exercise

Create a Compose project containing an API and PostgreSQL database.

#### Knowledge check

1. Why is an internal Docker network useful? What does a health check verify?

2. What does depends_on with a health condition achieve?

3. How do services find each other in Docker Compose?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Services can talk to each other by name while staying hidden from the outside world. A health check verifies that a service is actually ready to work, for example that it responds on its port or endpoint, not just that its process is running.
2. A service waits until the service it depends on reports healthy before starting.
3. By service name, through Compose's built-in DNS on the shared network.

**Competency:** `DOCKER_COMPOSE_01`

### Lesson 10: Persistent Storage and Container Networking

Learning objective: Understand how containers store data and communicate.

#### Narration script

Containers can be created and destroyed.

This creates an important question: what happens to the data stored inside a container?

A database must not depend on temporary container storage.

Docker volumes provide persistent storage that can exist independently of a container's lifecycle.

When a PostgreSQL container is recreated, its database data should remain available through the configured volume.

Container networking allows services to communicate using their network names.

For example, an API container can connect to a database container using the hostname db when both services share the appropriate Docker network.

Port publishing exposes a container port through the host machine.

Not every service needs a published port.

A production database should generally remain accessible only to authorised internal services.

Persistent volumes are useful, but they are not backups. Data can still be corrupted, deleted or lost if the underlying storage fails.

#### Visual direction

- Container deleted and recreated, with data lost from its filesystem but kept in a volume.
- Named volume and bind mount compared on a diagram.
- Two networks separating the public-facing proxy from the database.

#### Code demonstration

Create a Docker volume, write database records, recreate the database container and verify that the records remain.

#### Practical exercise

Configure a frontend, API and database with appropriate network boundaries and persistent storage.

#### Knowledge check

1. Why is a Docker volume different from the writable filesystem inside a container?

2. When is a bind mount useful?

3. Why put the database on a network that the proxy cannot reach?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The container's writable layer is deleted with the container. A volume is managed separately and keeps data across container restarts, replacements and upgrades.
2. In development, to share source code from the host into a container so changes appear immediately.
3. It limits exposure. Only the services that need the database can connect to it.

**Competency:** `CONTAINER_STORAGE_NETWORKING_01`

### Lesson 11: Reverse Proxies with Nginx

Learning objective: Configure a reverse proxy to route incoming requests to application services.

#### Narration script

An application running inside a container may listen on an internal port.

Users should not necessarily connect directly to every internal service.

A reverse proxy provides an entry point that receives incoming requests and forwards them to the appropriate application.

Nginx is commonly used for this purpose.

For example, requests to app.example.com might be forwarded to a frontend service, while requests to api.example.com are forwarded to an API service.

A reverse proxy can also handle TLS termination, request routing and certain connection-management responsibilities.

It can provide a consistent public interface while application services remain on private internal networks.

The proxy must be configured carefully. Incorrect forwarding headers, routing rules or timeout settings can cause security and reliability problems.

#### Visual direction

- Request flow: browser to Nginx, then proxied to the application container, with the response returning.
- Nginx configuration written block by block: server, listen, server_name, location, proxy_pass.
- Nginx serving static files directly while forwarding API calls.

#### Code demonstration

```nginx
server {
    listen 80;
    server_name api.example.com;

    location / {
        proxy_pass http://api:3001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Explain that trusted proxy configuration in the backend must be appropriate to the deployment topology.

#### Practical exercise

Configure Nginx to route requests to two local application services.

#### Knowledge check

1. What is the difference between a reverse proxy and a forward proxy?

2. Name two jobs a reverse proxy commonly performs.

3. Why must the proxy forward headers such as X-Forwarded-For?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A forward proxy acts for clients, sending their requests out to the internet. A reverse proxy acts for servers, receiving incoming requests and forwarding them to backend services.
2. TLS termination and routing requests to the right service. Others include serving static files, compression, rate limiting and load balancing.
3. Without them, the application only sees the proxy's address and cannot know the real client IP address or protocol.

**Competency:** `NGINX_REVERSE_PROXY_01`

### Lesson 12: HTTPS and SSL Certificates

Learning objective: Understand TLS and configure secure website connections.

#### Narration script

When a user enters sensitive information into a website, the connection should be protected.

HTTPS is HTTP carried over TLS, which provides encryption and helps authenticate the server.

TLS protects information while it travels between the browser and the server.

A website uses a digital certificate to establish its identity.

Certificates are issued by certificate authorities and must be valid for the domain being used.

Developers commonly use automated certificate-management tools to obtain and renew certificates.

A certificate expiring unexpectedly can make a website inaccessible or cause browser security warnings.

HTTPS is necessary, but it does not automatically make an application secure.

Authentication, authorisation, secure cookies, input validation and application security remain important.

#### Visual direction

- TLS handshake drawn step by step: hello, certificate, key exchange, encrypted session.
- Certbot obtaining a certificate, with the browser padlock appearing.
- Certificate expiry date and automatic renewal timer shown.

#### Code demonstration

Demonstrate an HTTPS reverse-proxy configuration and the certificate renewal process using a disposable test domain or local lab.

#### Practical exercise

Configure HTTPS for a test application and verify the certificate and redirect behaviour.

#### Knowledge check

1. What does TLS protect? Why is certificate renewal important?

2. What does a certificate authority do?

3. Why redirect HTTP requests to HTTPS?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. TLS protects data in transit between client and server: it encrypts it, proves the server's identity and detects tampering. Renewal matters because certificates expire, and an expired certificate makes browsers block or warn users away from the site.
2. It verifies that the requester controls a domain and issues a signed certificate that browsers trust.
3. So every connection is encrypted, even when a user types the address without https.

**Competency:** `HTTPS_TLS_CONFIGURATION_01`

### Lesson 13: CI/CD Fundamentals

Learning objective: Understand continuous integration and continuous delivery.

#### Narration script

Software teams frequently make changes to their applications.

If every developer must manually build, test and deploy every change, mistakes can become common and releases can become slow.

Continuous Integration, or CI, involves regularly integrating changes into a shared codebase and automatically validating them.

A CI pipeline might install dependencies, run linting, execute tests and build the application.

Continuous Delivery extends this by preparing software for release in a repeatable way.

Continuous Deployment goes further by automatically releasing qualifying changes to production.

These terms describe different levels of automation.

A pipeline should not simply deploy every change without considering its risk.

Production deployments should have appropriate approval, testing, security and rollback controls.

Automation reduces repetitive work, but it does not remove the need for engineering judgement.

#### Visual direction

- Pipeline drawn as stages: commit, build, test, scan, deliver, deploy.
- Continuous delivery with a manual approval gate compared with continuous deployment with none.
- Feedback time shown from a push to a failed test notification.

#### Code demonstration

Draw and explain a pipeline from a GitHub pull request to a production release.

#### Practical exercise

Design a CI pipeline with dependency installation, linting, unit tests and a production build.

#### Knowledge check

1. What is the difference between continuous delivery and continuous deployment?

2. What is continuous integration?

3. Why build the deployment artifact once and promote it through environments?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. In continuous delivery every change is kept releasable, but deploying to production needs a manual decision. In continuous deployment every change that passes the pipeline goes to production automatically.
2. Merging small changes into the shared branch frequently, with each change built and tested automatically.
3. The exact artifact that was tested is the one deployed, which avoids differences between builds.

**Competency:** `CI_CD_FUNDAMENTALS_01`

### Lesson 14: GitHub Actions in Practice

Learning objective: Build an automated workflow using GitHub Actions.

#### Narration script

GitHub Actions allows development teams to automate tasks in response to repository events.

For example, a team can run tests whenever a developer opens a pull request.

A workflow is defined in a YAML file inside the repository's .github/workflows directory.

The workflow can specify events, jobs, execution environments and steps.

A job might check out the repository, install dependencies, run linting and execute tests.

GitHub Actions can also be used for deployment.

However, deployment credentials must be protected through suitable secrets or identity-based authentication.

Permissions should be limited to what each workflow actually requires.

A reliable pipeline should fail when a required test or build fails.

#### Visual direction

- Workflow YAML written step by step: triggers, jobs, steps, actions.
- GitHub Actions run with a failed test step stopping the deploy job.
- Repository secrets used in a workflow, with their values masked in the logs.

#### Code demonstration

```yaml
name: Application CI

on:
  pull_request:
    branches: [main]
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: npm

      - name: Install dependencies
        run: npm ci

      - name: Run linting
        run: npm run lint

      - name: Run tests
        run: npm test

      - name: Build application
        run: npm run build
```

#### Practical exercise

Implement a CI workflow for a supplied TypeScript application and demonstrate that it catches a failing test.

#### Knowledge check

1. Why should a pipeline stop when a required test fails?

2. Where should credentials used by a workflow be stored?

3. What does caching dependencies in a workflow achieve?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Continuing would deploy code that is known to be broken. Stopping the pipeline keeps defects out of production.
2. In the repository or organisation secrets, or through OIDC federation, never in the workflow file.
3. Faster runs, because packages are not downloaded again on every run.

**Competency:** `GITHUB_ACTIONS_01`

### Lesson 15: Cloud Infrastructure Fundamentals

Learning objective: Understand cloud infrastructure and basic server deployment choices.

#### Narration script

Cloud computing allows organisations to access computing resources without purchasing and operating every physical server themselves.

A Virtual Private Server, or VPS, provides a virtual machine with allocated resources such as CPU, memory and storage.

Developers can install operating systems, deploy applications and configure services on a VPS.

Other cloud services provide managed databases, object storage, networking, monitoring and application hosting.

The choice depends on the application's requirements, budget, operational complexity and reliability needs.

A VPS provides flexibility, but the team is responsible for much of its maintenance.

Managed services can reduce operational work, but they may introduce additional costs and platform dependencies.

Infrastructure decisions should consider security, backups, scaling, availability and recovery.

A production system needs a clear understanding of which components are managed by the cloud provider and which responsibilities remain with the application team.

#### Visual direction

- Shared responsibility diagram for a VPS, managed platform and serverless option.
- Server provisioning walkthrough: region, size, SSH key, firewall.
- Monthly cost estimate comparing options for the academy platform.

#### Code demonstration

Compare a simple VPS deployment architecture with an architecture using a managed PostgreSQL service.

#### Practical exercise

Design a cloud deployment architecture for a small business application with a monthly operating budget.

#### Knowledge check

1. What responsibilities remain with a team operating its own VPS?

2. What is one advantage of a managed database service over running your own?

3. Why choose a server region close to users?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Operating system updates and security patches, firewall and SSH access, monitoring, backups, scaling, certificate renewal and incident response.
2. The provider handles backups, patching, failover and monitoring.
3. Lower latency, and possibly data residency requirements.

**Competency:** `CLOUD_INFRASTRUCTURE_01`

### Lesson 16: Deploying a Full-Stack Application

Learning objective: Deploy a frontend, backend and database as a connected production application.

#### Narration script

A full-stack application contains multiple parts that must work together.

The frontend presents the user interface.

The backend processes requests and enforces business rules.

The database stores application records.

Deploying these components requires more than starting three processes.

The frontend must know where to send API requests.

The backend must connect to the correct database.

The database must be protected from public access.

The domain must route traffic to the intended service.

Secrets must be configured securely.

Database migrations must be applied in a controlled way.

The application must also be tested after deployment.

A useful deployment process verifies that the website loads, users can authenticate, business operations work and the application produces useful logs.

The objective is to produce a repeatable deployment rather than a collection of manual commands that only one developer understands.

#### Visual direction

- Full deployment architecture: DNS, Nginx with TLS, application containers, internal database, volumes.
- Deployment script run end to end, with the site checked in the browser afterwards.
- Rollback to the previous image tag after a failed release.

#### Code demonstration

Deploy a prepared Next.js, Node.js and PostgreSQL application using Docker Compose and Nginx.

#### Practical exercise

Deploy the supplied application to a disposable cloud server, configure its domain and verify critical workflows.

#### Knowledge check

1. Why should the production database normally remain on an internal network?

2. What should be checked immediately after a deployment?

3. Why tag images with a version or commit hash rather than only latest?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Only the application needs to reach it. An internal network removes the risk of direct attacks from the internet.
2. Health checks, key user journeys, error rates in the logs and that database migrations completed.
3. Each deployment is traceable and rollbacks can return to a known version.

**Competency:** `FULL_STACK_DEPLOYMENT_01`

### Lesson 17: Logging and Monitoring

Learning objective: Monitor application health and investigate operational problems.

#### Narration script

Once an application is live, developers need to know whether it is working correctly.

Monitoring provides information about the condition and performance of a system.

Logs record events that happen inside the application.

Metrics measure values such as CPU usage, memory consumption, request latency and error rates.

Health checks allow infrastructure and monitoring tools to determine whether a service is functioning.

For example, an API might provide a health endpoint that checks whether the application is running.

A separate readiness check may verify whether critical dependencies, such as the database, are available.

Developers should use structured logs that provide useful context without exposing passwords, tokens or private user information.

Monitoring should help teams detect problems before they become major incidents.

#### Visual direction

- Log stream compared with a metrics dashboard for the same incident.
- Dashboard showing request rate, error rate, latency and resource usage.
- Alert firing when the error rate crosses a threshold and being acknowledged.

#### Code demonstration

Add structured application logging and a basic health endpoint to a Node.js API.

#### Practical exercise

Create a monitoring plan with five metrics, three useful log events and two health checks.

#### Knowledge check

1. What is the difference between a log and a metric?

2. What makes a good alert?

3. Why include a request ID in log entries?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A log is a timestamped record of an individual event with details. A metric is a numeric measurement aggregated over time, such as requests per minute or error rate.
2. It signals a real problem that needs human action, with a clear message and a link to a runbook. Alerts that fire constantly get ignored.
3. It ties together all log lines for one request across services, which makes problems easier to trace.

**Competency:** `LOGGING_MONITORING_01`

### Lesson 18: Database Backups and Disaster Recovery

Learning objective: Create backups and demonstrate database restoration.

#### Narration script

Databases contain important application information.

A production database can be damaged by software defects, accidental deletion, security incidents or infrastructure failure.

Backups provide a way to recover data after a problem.

However, creating a backup file is not enough.

The backup must be stored securely, protected from unauthorised access and tested through restoration.

Two important concepts are Recovery Point Objective and Recovery Time Objective.

Recovery Point Objective, or RPO, describes how much data loss an organisation is prepared to tolerate, expressed as a time interval.

Recovery Time Objective, or RTO, describes how long the organisation can tolerate the system being unavailable.

For example, a business might set an RPO of one hour and an RTO of four hours.

The backup strategy must be designed to meet those targets.

Students should also understand that database migrations, backups and restoration are different activities.

A migration changes database structure. A backup preserves recoverable data. Restoration uses a backup to recover a database.

#### Visual direction

- Timeline marking the last backup, the failure, the data lost (RPO) and the downtime (RTO).
- Automated backup job copying encrypted dumps to separate storage.
- Restore drill into a fresh server with row counts verified.

#### Code demonstration

```bash
pg_dump -Fc -d business_db -f business_backup.dump
```

createdb business_restore_test

```bash
pg_restore \
  -d business_restore_test \
  business_backup.dump
```

#### Practical exercise

Back up a PostgreSQL test database, restore it into a separate database and verify record counts and relationships.

#### Knowledge check

1. What is the difference between RPO and RTO?

2. Why should backups be tested?

3. Why should a backup not simply be stored beside the original database on the same server?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. RPO, the recovery point objective, is the maximum acceptable data loss measured in time. RTO, the recovery time objective, is the maximum acceptable time to restore service.
2. An untested backup may be incomplete, corrupt or impossible to restore within the RTO. Only a test restore proves it works.
3. If the server fails, is compromised or is deleted, the backup is lost along with the original. Backups need a separate location.

**Competency:** `DATABASE_BACKUPS_RECOVERY_01`

### Lesson 19: Production Troubleshooting and Reliability

Learning objective: Investigate and resolve common production failures.

#### Narration script

Production systems sometimes fail.

A website may become unavailable, an API may return errors, a database may run out of storage or a deployment may introduce a defect.

Professional engineers need a structured incident-response process.

First, establish the impact.

Determine which users and services are affected.

Next, gather evidence from application logs, system metrics, recent deployments and infrastructure health checks.

Identify the most likely cause and decide whether a rollback, configuration change or service recovery is appropriate.

After service has been restored, investigate the underlying cause.

A post-incident review should explain what happened, how the issue was detected, how it was resolved and what changes can prevent recurrence.

The objective is to improve the system rather than simply assign blame.

Reliability is not the absence of every failure. It is the ability to detect, respond to and recover from failures effectively.

#### Visual direction

- Incident timeline from alert to diagnosis, mitigation, recovery and review.
- Troubleshooting checklist applied to a 502 error from Nginx.
- Post-incident review document with blameless findings and actions.

#### Code demonstration

Investigate a simulated outage caused by an invalid application configuration.

#### Practical exercise

Resolve three controlled incidents involving an application process, database connectivity and reverse-proxy configuration.

#### Knowledge check

1. Why should teams document incidents after restoring service?

2. What is the first priority during a production incident?

3. What does a 502 Bad Gateway from Nginx usually indicate?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. To understand the root cause, record what worked and what did not, and agree actions that prevent a repeat or speed up recovery.
2. Restoring service for users, for example by rolling back, then investigating the root cause.
3. Nginx could not get a valid response from the upstream application, which may be down, crashed or listening on the wrong port.

**Competency:** `PRODUCTION_TROUBLESHOOTING_01`

### Lesson 20: Project: Production Deployment

Learning objective: Deploy and operate a complete full-stack application.

#### Narration script

In this final module project, you will take an application from its development environment and deploy it to a production-like environment.

You will configure the server, package the application, connect its services and expose it through a secure domain.

You will also automate testing, build processes and deployment tasks.

Once the application is live, you will monitor it, investigate problems and demonstrate that you can recover its database.

This project brings together the technical skills developed throughout the programme.

You will be assessed not only on whether the website loads, but also on whether the deployment is repeatable, secure, documented and recoverable.

A production deployment is a complete engineering responsibility.

#### Visual direction

- Live tour of the deployed application over HTTPS on its domain.
- Architecture diagram of the production setup with each component labelled.
- Pipeline run, backup restore and monitoring dashboard shown as evidence for assessment.

#### Practical exercise

Complete the production deployment project below.

**Competency:** `MODULE_08_PROJECT`

## 5. Module project: Production Deployment

*Major practical assessment*

Project name: BizTrack Production Environment

Objective: Deploy a complete business management application to a cloud server and demonstrate that it can operate reliably.

Students will use a prepared full-stack application developed across the previous modules. They should not need to build a new application from scratch.

#### Required application architecture

**Production deployment architecture**

| Layer | Detail |
|---|---|
| Users and browsers | HTTPS requests |
| DNS and Nginx reverse proxy | Domain routing and TLS termination |
| Frontend | Next.js |
| Backend | Node.js / TypeScript |
| PostgreSQL | Private network and persistent storage |
| CI/CD | GitHub Actions, testing and deployment |
| Operations | Logs, monitoring and backups |

#### Technical requirements

| Component | Requirement |
|---|---|
| Server | Linux VPS |
| Frontend | Next.js production build |
| Backend | Node.js and TypeScript |
| Database | PostgreSQL |
| Containers | Docker |
| Orchestration | Docker Compose |
| Reverse proxy | Nginx |
| Domain | Configured DNS records |
| Security | HTTPS and protected secrets |
| CI | Automated linting, tests and builds |
| CD | Repeatable deployment workflow |
| Monitoring | Application logs and health checks |
| Recovery | Automated or documented backups and tested restoration |

#### Required project functionality

The deployed application must allow an authorised user to:

- Sign in.
- View a business dashboard.
- Create and manage customers.
- Create and manage products.
- Record transactions.
- View transaction history.
- Retrieve information from the database.
- Receive appropriate errors when something goes wrong.

#### Required deliverables

##### 1. Infrastructure documentation

- Server specifications.
- Network and port configuration.
- Environment configuration.
- Deployment architecture diagram.

##### 2. Docker configuration

- Dockerfiles.
- Docker Compose configuration.
- Persistent database volume.
- Internal service networking.
- Appropriate container permissions.

##### 3. Domain and HTTPS configuration

- DNS records.
- Nginx configuration.
- Valid HTTPS certificate.
- HTTP-to-HTTPS redirect.

##### 4. CI/CD pipeline

- Automated dependency installation.
- Linting.
- Automated testing.
- Production build.
- Controlled deployment.

##### 5. Production application

- Working frontend.
- Working backend.
- Database connectivity.
- Protected application routes.
- Verified critical business workflows.

##### 6. Monitoring

- Application logs.
- Health checks.
- Resource monitoring.
- Basic incident investigation.

##### 7. Backup and recovery

- Database backup procedure.
- Secure backup storage.
- Restoration procedure.
- Successful restoration demonstration.

##### 8. Operational documentation

- Deployment instructions.
- Environment configuration guide.
- Troubleshooting guide.
- Backup and recovery instructions.
- Rollback procedure.

#### Required deployment demonstration

Students must demonstrate the following:

- Application loads through its domain using HTTPS.
- Frontend communicates successfully with the backend.
- Backend connects to PostgreSQL.
- Database is not publicly exposed.
- Application secrets are not committed to Git.
- CI pipeline executes successfully.
- A controlled deployment can be completed.
- Application logs can be inspected.
- A database backup can be restored.
- Students can explain how to recover from a failed deployment.

## 6. Assessment rubric

Total: 100 marks.

| Assessment area | Marks |
|---|---|
| Linux server configuration | 10 |
| Networking and DNS | 10 |
| Environment variables and secrets | 10 |
| Docker and Docker Compose | 15 |
| Nginx and HTTPS | 10 |
| Full-stack application deployment | 15 |
| CI/CD pipeline | 10 |
| Logging and monitoring | 5 |
| Database backups and recovery | 10 |
| Documentation and explanation | 5 |
| Total | 100 |

Pass requirement: 70%.

Mandatory requirements regardless of the overall score:

- Application must be accessible securely over HTTPS.
- Database must not be unnecessarily exposed publicly.
- Secrets must not be committed to the repository.
- Application must successfully connect to its database.
- A backup must be restored successfully.
- Students must demonstrate understanding of the deployment.

A deployment that works only because the instructor manually fixes it should not qualify as a successful submission.

## 7. Automated assessment design

The academy should use deterministic tests wherever possible.

| Assessment | Automated verification |
|---|---|
| Docker configuration | Docker build and Compose validation |
| Application build | Production build command |
| Frontend | HTTP response and browser checks |
| Backend | Health endpoint and API tests |
| Database | Connection and schema checks |
| DNS | DNS resolution checks |
| HTTPS | Certificate and TLS verification |
| CI/CD | Workflow execution and result |
| Secrets | Repository and configuration scanning |
| Backups | Restore into an isolated test database |
| Application workflows | Playwright tests |
| Documentation | Required document checks |

Some deployment requirements, such as server permissions, network exposure and recovery quality, require additional review.

The academy should never give students access to production credentials or shared infrastructure belonging to other students.

## 8. Examination

#### Module 08 examination

**Format:** 60 marks, 90 minutes.

| Section | Marks |
|---|---|
| Production environments | 6 |
| Linux administration | 8 |
| Networking and DNS | 8 |
| Environment variables and secrets | 6 |
| Docker and Compose | 10 |
| Nginx and HTTPS | 6 |
| CI/CD | 6 |
| Monitoring and troubleshooting | 5 |
| Backups and recovery | 5 |
| Total | 60 |

Suggested pass mark: 70% (42/60).

The examination should include configuration interpretation, terminal commands, deployment scenarios, troubleshooting and short technical exercises.

## 9. Competency framework

| Competency ID | Demonstrated skill |
|---|---|
| PRODUCTION_ENVIRONMENTS_01 | Distinguish deployment environments |
| LINUX_FUNDAMENTALS_01 | Navigate Linux |
| LINUX_SERVER_ADMINISTRATION_01 | Administer a remote server |
| NETWORKING_FUNDAMENTALS_01 | Understand application networking |
| DNS_DOMAIN_CONFIGURATION_01 | Configure DNS |
| ENVIRONMENT_VARIABLES_SECRETS_01 | Manage configuration and secrets |
| PRODUCTION_BUILD_PROCESS_01 | Produce production builds |
| DOCKER_FUNDAMENTALS_01 | Build and run containers |
| DOCKER_COMPOSE_01 | Configure multi-service deployments |
| CONTAINER_STORAGE_NETWORKING_01 | Configure volumes and networks |
| NGINX_REVERSE_PROXY_01 | Configure reverse proxies |
| HTTPS_TLS_CONFIGURATION_01 | Configure HTTPS |
| CI_CD_FUNDAMENTALS_01 | Explain CI/CD |
| GITHUB_ACTIONS_01 | Build automated workflows |
| CLOUD_INFRASTRUCTURE_01 | Design basic cloud infrastructure |
| FULL_STACK_DEPLOYMENT_01 | Deploy full-stack applications |
| LOGGING_MONITORING_01 | Monitor application health |
| DATABASE_BACKUPS_RECOVERY_01 | Back up and restore databases |
| PRODUCTION_TROUBLESHOOTING_01 | Investigate production incidents |
| MODULE_08_PROJECT | Complete production deployment |

Competencies should only be awarded when the student submits evidence and passes the associated checks.

## 10. AI tutor and assessment behaviour

The AI tutor should act as a deployment and operations assistant.

During lessons:

- Explain Linux commands.
- Interpret Docker errors.
- Explain DNS resolution.
- Help students understand Nginx configurations.
- Explain CI/CD failures.
- Interpret application logs.
- Guide students through backup and restoration concepts.

During the project:

- Ask students to explain their architecture.
- Inspect Docker and Compose configurations.
- Identify exposed ports and configuration mistakes.
- Review deployment documentation.
- Explain failed health checks.
- Assess troubleshooting reasoning.
- Verify that students understand their backup and recovery procedures.

Assessment safeguards:

- Students should not receive full credit merely for pasting commands generated by AI.

The assessment agent should introduce controlled changes, such as an incorrect environment variable or a simulated service failure, and ask students to diagnose the problem.

Students should demonstrate that they can operate the system independently.

## 11. Content production requirements

The following interactive learning assets should be developed:

- **Linux terminal laboratory:** Simulated server commands, files, permissions and processes.
- **Docker visualiser:** Explore images, containers, networks, volumes and Compose services.
- **DNS and networking simulator:** Follow a browser request through DNS, network routing and reverse proxy.
- **CI/CD pipeline simulator:** Simulate builds, tests, failed deployments and recovery.
- **Production monitoring dashboard:** Inspect resource usage, errors, health checks and simulated incidents.

Content production pipeline:

1. Write original lesson scripts.
2. Generate narration with the instructor's cloned voice and refine it.
3. Create technical diagrams and animations.
4. Capture scripted terminal and server demonstrations.
5. Compose narrated lessons using Remotion.
6. Process audio and video with FFmpeg.
7. Review every command and configuration for technical accuracy.
8. Publish lessons and interactive laboratories.
9. Connect practical evidence to the competency engine.

Important implementation decision: The academy should not give every beginner an unrestricted cloud server. Linux and deployment exercises should initially use disposable sandboxes. The final project should use isolated student infrastructure with strict spending limits, restricted permissions and automated cleanup.
