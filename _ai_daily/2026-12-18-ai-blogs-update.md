---
title: AI Workflows Evolve - Sandbox Security and Automation Trends
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-18"
---
**Meta-Summary of Blog Post Announcements and Trends**

The collected blog post summaries highlight rapid advancements in AI-driven agent workflows, with a strong emphasis on sandboxed execution environments, enhanced integrations, and new automation features:

**Key Trends and Announcements:**

1. **Proliferation of Sandboxed Execution**: Providers such as DigitalOcean, Databricks, Blaxel, Daytona, and Modal have introduced or upgraded sandbox capabilities for securely running AI agents and executor tasks. These sandboxes offer application-managed and webhook-managed modes, improved credential security, and automated session/game lifecycle management—including setup, execution, output retrieval, and cleanup—ensuring robust, isolated, and reproducible agent operations.

2. **Integration with Established Platforms**: New integrations enable seamless operations between the OpenAI Agents API and widely used platforms such as Databricks (for scalable serverless compute), Slack (for collaboration and SRE/incident response), GitHub (for automated issue investigation), and cloud providers’ management runtimes (DigitalOcean MARS, Harness, etc.). These integrations automate complex workflows, facilitate end-to-end task orchestration, enable persistent sessions, and ensure enterprise-grade security and resource governance.

3. **Introduction of Webhook-Managed Sandboxes**: Several posts detail the rollout of webhook-managed execution models, where application-specific controllers respond to events and dynamically provision/reconnect sandboxes across providers, increasing automation, flexibility, and resource efficiency.

4. **Emphasis on Reusable Workflows ("Skills") and Policy Customization**: OpenAI’s introduction of the Skills feature empowers developers to package, version, and execute reusable, manifest-driven workflows inside agent environments, supporting standardized task execution, code reuse, and clarity. Additionally, various tools highlight customizable policy enforcement, enabling users to tailor agent behavior to organizational requirements.

5. **Security, Session, and Credential Management**: Across implementations, there is consistent focus on credential isolation (using restricted keys), secure storage, session isolation (especially in collaborative settings like Slack bots), and the importance of explicit session teardown/cleanup to minimize risk.

6. **Human Oversight and Manual Approval**: Despite automation advances—such as automated contract/invoice review and SRE incident investigation—the posts reinforce that agents either require or recommend human approval for key actions, preserving accountability and trustworthiness.

7. **Expanded Asset Generation and Productivity Tools**: Extensions into asset generation (e.g., transparent PNGs for campaigns and presentations) and enhanced productivity workflows (Slack and Notion bots, GitHub issue auto-investigation) demonstrate a shift toward supporting both technical and non-technical use cases with agent-based automation.

**Conclusion:**  
The overarching trend is the maturation and widening adoption of secure, customizable, and automated agent-driven workflows, enabled by modular sandboxing, tight API integrations, and new features like reusable Skills. These developments significantly broaden the applicability of AI agents for both developer and enterprise audiences, while maintaining necessary safeguards through strong credential management and required human oversight.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/e072c7cf5ba84d0a63ca509ecb797e194715c4e9/examples/agents_api/apps/document_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a new bulk invoice and contract review tool using the `gpt-6-luna` agent and the Agents API. This tool allows for the efficient delegation of document reviews to specialist subagents, utilizing a shared accounts-payable policy. Each document is analyzed, and individual reports, along with a consolidated summary, are generated while human approval remains mandatory.

To set up the workspace, users need Python 3.14+, Docker, and an OpenAI API key. The article provides detailed instructions on installing the tool, reviewing batches of documents, validating outputs, and managing session activities. Additionally, it emphasizes the importance of maintaining manual oversight during the review process to ensure accuracy. Users can customize the system with their own policies and choose their preferred sandbox provider for implementation.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a922c0f59acb36357e4007bd21e25c7b950f8244/examples/agents_api/sandboxes/daytona/README.md)
**Source:** openai/openai-cookbook

The blog post discusses recent updates to Daytona sandboxes, specifically the introduction of the Agents API tasks managed through `codex exec-server`. Two modes are featured: **Application-managed**, which allows users to create a sandbox, execute a task, retrieve output, and clean up afterward; and **Webhook-managed**, which enables the deployment of a controller to provision and restart workers as needed. Both modes utilize `sandbox.py` for executor management, ensuring that only restricted keys are given to workers while keeping application credentials secured. The examples mentioned utilize the Daytona 0.x SDK and highlight changes expected in Daytona 2.x, particularly concerning imports and endpoint selection.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/8fea045664af2672c020db71f6a581ed8c86c861/examples/agents_api/sandboxes/modal/application_managed/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the application-managed Modal sandbox, which allows users to remotely build images, initiate a sandbox, connect executors, and run agents against specific files. To operate, users must set the `OPENAI_API_KEY` and a restricted `OPENAI_EXECUTOR_API_KEY`, ensuring they are from the same owner, organization, and project. The setup instructions include commands to run the Modal setup and a Python example. Notably, the sandbox's maximum lifetime is 15 minutes, and it does not support inbound connections, with the executor connecting outbound to OpenAI. Additionally, the post mentions the availability of a webhook-managed Modal example for provisioning compute from OpenAI webhooks.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/3ab411ded29026ce1f83a61cef76198dcdc5f94c/examples/agents_api/sandboxes/blaxel/application_managed/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the setup and execution of an application-managed Blaxel sandbox using the Agents API. The application initiates a sandbox environment by starting the `codex exec-server`, prompting the agent to convert `brief.txt` into `plan.md`. Key setup requirements include configuring the `BL_API_KEY`, `BL_WORKSPACE`, and both OpenAI API keys with congruent ownership and organization. The execution script allows for a six-minute setup and execution window, while the sandbox itself has a ten-minute time-to-live (TTL). In case of timeout, users are advised to verify the sandbox name in Blaxel before retrying. For subsequent operations, the resources should remain intact until the application completes, and users should avoid attaching a provisioning webhook handler to these sessions. Reference links to Blaxel documentation and the Python SDK are provided for further guidance.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f3b4b815090dfa11325a30543269ae0eeb2b8a27/examples/agents_api/apps/sev_bot/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the development of a Site Reliability Engineering (SRE) agent designed for incident response. The agent initiates a Slack thread upon receiving an incident alert and conducts an investigation by analyzing production telemetry, GitHub activity, AWS infrastructure, and past incidents, subsequently communicating its findings for rollback approval.

Key features include the use of the Agents API for managing investigation workflows within a persistent session and facilitating application-specific decisions such as alert deduplication and historical record management. Essential setup requirements involve Python, a self-hosted sandbox or third-party provider, proper API keys, and various operational tools.

The post also outlines instructions for configuring the agent, connecting to Slack, integrating with GitHub and AWS, and using skills to enhance incident investigations. It emphasizes that while rollback proposals can be approved, the agent does not execute any deployments, ensuring that the investigation process remains controlled and documented.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/2baf04b502be7e577ae1b835ae64e2996f44ad95/examples/agents_api/apps/slack_bot/README.md)
**Source:** openai/openai-cookbook

This blog post provides a detailed guide on building a Slack bot using the Agents API, designed to enhance productivity by allowing users to search conversations, analyze data, and manage GitHub pull requests directly within Slack. Key features include the creation of isolated sessions for each thread, enabling seamless follow-ups without loss of context. 

To implement the bot, requirements include Python 3.14+, a sandbox environment (self-hosted Docker or a third-party service), and relevant API keys for OpenAI and Slack. The guide walks through building the sandbox image, setting up the Slack app, tagging the bot in conversations, and handling session management. Additionally, it covers integrating shared workplace tools such as Notion and Google Drive. The post concludes with details on resource management and the cleanup process after each session.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/18184f1f3d6f8a7d36ff4f348c732bd4db31092a/examples/agents_api/sandboxes/digitalocean/README.md)
**Source:** openai/openai-cookbook

DigitalOcean has announced the public preview of its Managed Agents, which allows users to create and manage sandboxes using the Harness Runtime. Two key modes are offered: 

1. **Application-managed**: Users can create a sandbox, execute tasks, retrieve outputs, and clean up sessions.
2. **Webhook-managed**: This mode supports a signed webhook controller that provisions and resumes sandboxes upon reconnection.

Both modes utilize an `environment.yaml` configuration file. The `codex-agentapi` template initiates the executor with access via a restricted executor key. Notably, the webhook controller operates independently from sandbox compute, enabling it to function locally or on the App Platform.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/18184f1f3d6f8a7d36ff4f348c732bd4db31092a/examples/agents_api/sandboxes/digitalocean/application_managed/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the application-managed DigitalOcean sandbox, which utilizes the `codex-agentapi` template to create and manage an Agents API session. The process includes running `codex exec-server` via OpenAI, downloading a generated `plan.md`, and subsequently cleaning up the sandbox and session. 

Key requirements for execution include a sandbox-enabled DigitalOcean account, access to the `codex-agentapi` template, and the use of PyDo version 0.49.0 or later with async support. Users must set environment variables for DigitalOcean and OpenAI API keys, ensuring they are linked to the same owner and project. 

The script allows ten minutes for setup and execution before cleanup actions are invoked. Users are advised to monitor DigitalOcean for the session ID if a timeout occurs. Additional resources and examples are provided for reference.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/18184f1f3d6f8a7d36ff4f348c732bd4db31092a/examples/agents_api/sandboxes/digitalocean/webhook_managed/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the new DigitalOcean Managed Agents Runtime Service (MARS) sandbox, designed to verify signatures and provision sandboxes for OpenAI sessions. Each sandbox is named after the OpenAI session ID and uses a Firecracker microVM to run the Codex CLI without managing containers directly. Key features include automated pausing of idle sandboxes, local process locks for webhook reconciliation, and a deployment process that requires Python 3.11+, DigitalOcean account access, and specific package installations like PyDo and OpenAI SDK. Instructions for setup, including environment variable configurations and cleanup procedures, are provided, along with command examples for deploying and managing sandboxes. The post emphasizes the importance of secure credential management and proper webhook configuration for successful implementation.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/47503ed743efc0d63dddcef9e2e392106f5637a3/examples/agents_api/sandboxes/databricks/README.md)
**Source:** openai/openai-cookbook

The blog post announces the integration of the OpenAI Agents API with the Databricks Sandbox, enabling developers to execute AI agent code and tool calls in a secure, serverless environment. This integration allows OpenAI to manage agent orchestration while Databricks provides on-demand computing resources, ensuring network and file access control suitable for enterprise workloads.

Key features include the ability for applications to manage the entire sandbox lifecycle—creation, execution, and teardown—through the Databricks SDK without needing to accept inbound connections. The blog provides a detailed usage example illustrating how to create an agent session, provision a sandbox, and execute commands. Additionally, it outlines prerequisites, networking rules, and troubleshooting tips for successful implementation. 

Resources for further exploration, including documentation links, are also provided.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/47503ed743efc0d63dddcef9e2e392106f5637a3/examples/agents_api/sandboxes/databricks/application_managed/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Application-managed Databricks Sandbox, detailing how to create and manage a sandbox environment for executing agents using OpenAI’s Codex. It highlights the process of establishing an Agents API session, provisioning the sandbox, running the `codex exec-server`, and executing tasks such as writing and reading a greeting file. Key prerequisites include having a Databricks workspace with sandbox features, the appropriate Python version, and specific OpenAI API keys. The post notes that the Agents API currently does not support Zero Data Retention (ZDR) and provides configuration and execution instructions. It includes references to related Databricks and OpenAI documentation for further guidance.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/25d8474c2f4a82e6bf11d7ca6e37d1336c44bc4c/examples/agents_api/apps/github_issues/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a new workflow for automating the investigation of GitHub issues using the Agents API. When an issue is opened, an agent retrieves the repository, reproduces the problem in a sandboxed environment, and posts detailed findings back to GitHub without developer intervention. Key components include setting up a self-hosted Docker sandbox, using OpenAI API keys, and configuring GitHub webhooks.

The post outlines the requirements, including Python 3.14+, a GitHub token, and sandbox setup instructions. It provides step-by-step guidance on executing the investigation, verifying GitHub signatures, and posting findings directly to linked issues. Security measures ensure that sensitive credentials are protected, and the agent acts solely as an investigative tool, leaving code modifications to human developers. Full implementation examples are available on GitHub.

---

### [transparent-image-assets-for-campaigns-and-presentations.ipynb](https://github.com/openai/openai-cookbook/blob/668625fd993a0d00c5be83d34de2184d80ed43f7/examples/multimodal/transparent-image-assets-for-campaigns-and-presentations.ipynb)
**Source:** openai/openai-cookbook

The blog post introduces new capabilities for generating transparent image assets aimed at enhancing campaign efficiency and presentation aesthetics. Key use cases include creating transparent product images for seasonal e-commerce campaigns, transparent charts for branded presentations, design-template assets, and print-on-demand merchandise. Users can generate high-quality PNG images via Python by installing necessary packages and adjusting specific parameters to ensure transparency. The process demonstrates how to maintain visual consistency across different backgrounds and platforms, avoiding common pitfalls associated with manual background removal. Included are practical examples, such as generating seasonal storefronts and enterprise-ready charts, emphasizing the importance of transparency for preserving fine details in product presentations. Detailed guidelines for setup and execution are provided, reinforcing the utility of these assets in various professional contexts.

---

### [skills_in_api.ipynb](https://github.com/openai/openai-cookbook/blob/a70e5de2184fa476d6141cad402135fbb3eddeab/examples/skills_in_api.ipynb)
**Source:** openai/openai-cookbook

OpenAI has introduced a new feature called "Skills" in its API, designed to facilitate the packaging and execution of reusable workflows. Skills are bundles of files, including instructions and code, defined by a `SKILL.md` manifest. Users can attach skills to a hosted shell environment or run them locally, enhancing the model's capability to execute complex procedures that require scripts and conditions.

Key features include:
- **Reusable Workflows**: Skills allow for the versioning and independent updating of procedures.
- **Execution Environment**: Skills are uploaded and executed in a controlled environment, providing clarity and stability to user interactions.
- **Structured Use Cases**: Ideal for repeatable actions, conditional logic, and code execution—skills maintain slim prompts by managing stable procedures separately.

This functionality supports diverse applications, from data analysis to standardized report generation, making it an essential tool for users requiring structured task execution.

---

### [webhook_managed.md](https://github.com/openai/openai-cookbook/blob/39a156b7b6f98ec54bd5d0830cbb1601ccc33d9b/examples/agents_api/sandboxes/webhook_managed.md)
**Source:** openai/openai-cookbook

The blog post introduces a new feature allowing users to manage sandboxes via webhooks using the Agents API. Each provider, including Modal, Vercel, Cloudflare, Blaxel, Daytona, E2B, and DigitalOcean, offers a specific handler code that facilitates sandbox execution through OpenAI webhooks. Users can set up their environment by deploying the relevant handler, configuring credentials, and creating an agent with the required API keys. The process enables connecting to sandboxes, running commands, and managing session lifecycles. Notably, it emphasizes the importance of ensuring unique agent IDs for different providers and offers guidance on session management, cleanup, and handling errors. This feature enhances flexibility and control over cloud resources for application developers.