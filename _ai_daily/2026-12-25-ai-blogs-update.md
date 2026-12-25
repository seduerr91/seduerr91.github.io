---
title: AI Ecosystem Updates - Trends and Tools You Need to Know
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-25"
---
**Meta-Summary of Blog Post Trends and Key Announcements**

The collection of recent blog posts highlights several major trends and developments in the OpenAI ecosystem, focusing on robust tooling, integration with third-party platforms, new model capabilities, and best practices for the AI developer community. Key highlights include:

**1. Advancements in Agent Workflows and Evaluation**
- The rollout of the OpenAI Agents API, SDK, and supporting deployment managers has enabled streamlined creation, tracing, and local deployment of agent-based applications. There is a focus on automation for use cases including incident management (SRE agents), GitHub issue investigation, prior authorization workflow, and custom assistants (like those leveraging Amazon Bedrock).
- Evaluation tools such as CRAWL support automated, scenario-driven testing of voice and conversational agents, with enhanced comparative analysis and reporting capabilities.
- Emphasis on regression detection, reproducibility, and rigorous evaluation methods—often referencing CI integration and maintenance cataloging—to ensure reliability of examples and workflows.

**2. Expanded Platform and Sandbox Integrations**
- Substantial progress in integrating OpenAI agents and tools with cloud and infrastructure providers, notably:
    - Cloudflare sandboxes (both application- and webhook-managed modes)
    - Databricks for serverless, governed agent execution
    - Azure (for file search, Whisper audio transcription, and OAuth integration)
    - Oracle AI Database for vector search and semantic memory
    - Vercel and E2B sandboxes for isolated execution
- These integrations enable secure, scalable, and managed environments, with detailed guidance on setup, lifecycle management, resource cleanup, and security best practices (e.g., key handling, permissions).

**3. New Model Features and Implementation Guidelines**
- Announcement of novel models and methods, such as the open-weight safety reasoning model (gpt-oss-safeguard) designed for Trust & Safety with harmonized response formats and policy-driven classification.
- Introduction of the Harmony response/message format, with libraries for structured interaction across agent platforms, supporting improved explainability and tool compatibility.
- Guidance for developers on integrating and adapting to new model capabilities, including response format expectations, CoT handling, and using test harnesses for verification.

**4. Best Practices and Community Resources**
- The OpenAI Cookbook and its contributions guidelines foster a culture of clarity, reproducibility, security, and community review. Emphasis is placed on proper code organization, dependency management, commit protocols, documentation, and sample maintenance (with cataloging and evidence review).
- Practical guides for prompt engineering (especially for enterprise users) are provided to help users extract optimal performance through iterative, structured prompt design.
- Support resources are clarified, directing users away from misused channels (e.g., issues page for general questions) and toward appropriate forums and official documentation.

**5. Practical Solutions and Example Workflows**
- Numerous hands-on examples illustrate integration patterns and automation: real-time phone translation, sandboxed code execution and benchmarking, modernizing legacy codebases, and local plugin evaluation.
- There is a consistent theme of providing detailed instructions, reference scripts, and troubleshooting guidance to ensure users can replicate, adapt, and maintain workflows.

**Summary:**  
Overall, the blog posts collectively demonstrate a maturing ecosystem that prioritizes robust agent architectures, deep integrations with cloud providers, enhanced evaluation and maintenance practices, support for novel safety and interactivity features, and a commitment to community-driven documentation and reproducibility. The OpenAI community is encouraged to leverage these advancements, follow best practices, and engage in collaborative improvement and support channels.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/f0784441f222704304c24bc6ba7f1d644591c2ba/examples/voice_solutions/realtime_translation_guide/twilio-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post presents a server-side demonstration of two-person phone translation using Twilio Media Streams and `gpt-realtime-translate`. Each caller dials the same Twilio number, indicating their preferred language. The server processes audio between the two callers using a real-time translation session that handles audio conversions and communications with the Twilio API. 

Key features include the ability to simulate calls without a phone number, detailed setup instructions for connecting a Twilio number, and deployment considerations. The demo requires proper environmental configuration and utilizes Twilio’s webhooks for call management. A known limitation is that if a translated audio output is not available, callers may hear silence instead of original audio. The call flow involves multiple steps to gather language preferences and manage audio streams.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/25ea1c9e50ecfba9272a02088eafa223462b40d2/examples/audio/duplex_voice_agent_evaluation/crawl_harness/README.md)
**Source:** openai/openai-cookbook

The blog post introduces CRAWL, a new evaluation harness designed for synthetic single-turn assessments of GPT Live voice agents. It enables the conversion of scenario text into reusable audio for testing how well the voice assistant handles spoken requests, evaluating aspects like response relevance, tool selection, and application state management. CRAWL excels in regression detection and comparative analysis among prompts and configurations while avoiding the need for recorded audio.

Key functionalities include streamlined session management, batch execution, and extensive output data detailing captured audio and performance metrics. Users can setup evaluations using a simple command-line interface, and the output includes comprehensive reports with graded assessments. Advanced options allow for customization and controls over execution conditions. CRAWL is positioned as a crucial tool in ensuring the reliability of voice interactions in AI applications.

---

### [AGENTS.md](https://github.com/openai/openai-cookbook/blob/2fe0eedf26973f65f2d90c92cc424ce6569bba84/AGENTS.md)
**Source:** openai/openai-cookbook

The blog post presents comprehensive guidelines for organizing projects and development practices in the OpenAI API cookbook. Key points include structuring the project into directories for examples, articles, and images, and emphasizing the use of a virtual environment for dependency management. Coding standards are defined, advocating for PEP 8 compliance, proper naming conventions, and secure handling of secrets through environment variables. Testing is highlighted through specific recommendations for notebook execution and the inclusion of self-check protocols. The post details commit and pull request procedures, stressing thorough checks and documentation for new content. Additionally, recent learnings note issues with virtual environments, real-time evaluations, and grading methods, providing solutions to enhance project integrity. Overall, the guidelines aim to foster clarity and consistency in contributions to the cookbook.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/2fe0eedf26973f65f2d90c92cc424ce6569bba84/examples/codex/prompting/README.md)
**Source:** openai/openai-cookbook

The blog post compares two methods for editing code using the Responses API: `apply_patch` and `insert_button`. Both approaches utilize a provided prompt and React component, but differ in execution; `apply_patch` allows the model to select the file and propose changes, while `insert_button` enables the application to determine the insertion point with the model supplying a JSX line.

The blog outlines the setup for testing these methods in a Python environment using OpenAI's API, with explicit commands for running local tests and live comparisons. It emphasizes the importance of validating outputs, handling errors, and ensuring proper usage of API requests. The sample implementation is under maintenance, awaiting a designated owner, and advises users to refer to the Apply Patch guide for support if needed.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/06e8eb7f290531f69c21ef2fee1648733d3cae63/examples/agents_sdk/deployment_manager/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Agents SDK Deployment Manager, enabling users to run demo projects locally and view their traces in a browser. Key prerequisites include Python 3.12+, Node.js 24, Docker, and the `uv` framework. 

Users can start the manager with `make run`, check deployments at `http://127.0.0.1:8732`, and stop it using Ctrl+C. The manager allows inspection of projects, creation of local deployment records, and Docker container management. It also supports tracing, capturing data via an HTTP endpoint while storing records in a local SQLite database.

Additionally, developers are guided on creating deployable apps with specific configurations, ensuring compatibility with the manager. Various `make` targets facilitate project management, including start, health checks, and deployment commands for local or Docker setups.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/574f18dde7ead627eb95e9ab87e9179e8167a95d/examples/agents_api/apps/sev_bot/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the creation of an SRE (Site Reliability Engineering) agent designed for incident response within a production environment. Key features include the integration of a Slack bot to manage incident alerts, a persistent session via the Agents API for real-time investigation, and automated reporting of findings, including rollback proposals based on gathered evidence.

Key announcements involve the necessary tools and configurations, such as Python requirements, self-hosted environments, and specific AWS and GitHub integrations. The post outlines a step-by-step workflow for incidents, detailing the agent's investigation process, decision-making pauses for responder approvals, and maintenance of incident history.

The configuration of Slack bot interaction and webhook setup for incident alerts are clearly laid out, alongside guidelines for connecting with various operational tools and capabilities, such as AWS and GitHub APIs. Ultimately, the agent aims to streamline incident management and enhance responsiveness during outages.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/338741cdec57cc59c251123224bbe318e26010e4/examples/agents_api/sandboxes/cloudflare/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the introduction of Cloudflare sandboxes with two management modes: Application-managed and Webhook-managed. Application-managed allows a Python application to initiate and manage sandboxes, while Webhook-managed utilizes a signed OpenAI webhook to control provisioning. Both modes share common configurations but differ in their authentication and lifecycle management. 

Key prerequisites include having a Cloudflare account with Workers Paid and Containers enabled, as well as Node.js 24 and Docker for image builds. Each Worker can support up to four active sandboxes and requires unique names for configuration. Important instructions are provided for deployment, as transitioning from existing sandbox versions to Durable Object scheduling is irreversible. Developers are encouraged to maintain version consistency in their package configurations and follow README documentation for detailed setup and maintenance instructions.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/338741cdec57cc59c251123224bbe318e26010e4/examples/agents_api/sandboxes/cloudflare/application_managed/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the deployment and management of an application-controlled Cloudflare sandbox using a Python application. It describes the process of creating an Agents API session and initiating a sandbox via a Cloudflare Worker, which runs a command to generate a plan. Key features include the streamlined operation of starting, reading files, and destroying the sandbox without relying on webhooks. 

To deploy the Worker, users follow specific command-line instructions, including the configuration of sensitive API keys. The application runs with a set time limit for execution, manages cleanup proactively, and emphasizes securing OpenAI keys. The post also mentions that follow-up sessions should maintain resources until completion and warns against attaching provisioning webhook handlers. Finally, it provides links to pertinent documentation and additional resources for users.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/338741cdec57cc59c251123224bbe318e26010e4/examples/agents_api/sandboxes/cloudflare/webhook_managed/README.md)
**Source:** openai/openai-cookbook

The blog post announces the introduction of a Cloudflare webhook-managed sandbox that enables session-based execution for a web application. The main features include the ability to verify signatures, manage sessions using Durable Object storage, and handle retries efficiently. 

To deploy the sandbox, users need to set up the provider and create an agent using a specific Python client script. Essential configurations, such as storing API keys and secrets, are made through the CLI. Users can register their webhook with OpenAI, ensuring a secure connection and managing sessions. 

Clean-up procedures are outlined, including authenticated endpoints to delete sessions post-use, ensuring that any subsequent inputs initiate a new connection. The post also references an application-managed mode for direct provisioning alternatives.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/5608be73e9f47c2bfa10deadb4ca074b5ca57251/examples/agents_api/apps/github_issues/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a workflow utilizing the Agents API to automate the investigation of GitHub issues. When an issue is opened, an agent checks out the repository in a sandbox environment, reproduces the problem, and posts a detailed investigation back to GitHub, all without requiring developer intervention.

Key features include:
- Automatic initiation of investigations through webhooks.
- Use of a sandbox for testing, which can be self-hosted or third-party.
- Detailed setup instructions for using Python and Docker.
- A structured agent session that collects test reports and proposes fixes.

To implement this solution, developers will need an OpenAI API key, GitHub token, and specific environment configurations. The post outlines the process of verifying webhooks, cloning repositories, running tests, and submitting findings directly to the relevant GitHub issues. The example provided demonstrates robust handling of issue investigations and reporting back clear, actionable insights.

---

### [CONTRIBUTING.md](https://github.com/openai/openai-cookbook/blob/44859d63eaac1cbba788dcc50a9c62d1a761accd/CONTRIBUTING.md)
**Source:** openai/openai-cookbook

The OpenAI Cookbook is being cultivated as a community resource for sharing practical patterns and guides related to OpenAI technologies. Contributions are encouraged, with guidelines for addressing issues, submitting new examples or features, and ensuring content is maintained and runnable. Key steps for contributors include proposing changes, securing author credits, and ensuring reproducibility of examples. All contributions are subject to review and must include proper documentation, validation commands, and security measures for handling sensitive data. Maintainers will assess submissions based on criteria such as relevance, uniqueness, clarity, and correctness. Additionally, contributors are advised on organizing content and selecting appropriate tags for better accessibility. For assistance, specific channels are available, including issue reporting and consultation with the developer community.

---

### [gpt-oss-safeguard-guide.md](https://github.com/openai/openai-cookbook/blob/44859d63eaac1cbba788dcc50a9c62d1a761accd/articles/gpt-oss-safeguard-guide.md)
**Source:** openai/openai-cookbook

The blog post introduces the **gpt-oss-safeguard**, an open weight reasoning model developed by ROOST and OpenAI, designed for safety classification tasks. It allows users to integrate their customized policy prompts for content moderation, enabling flexible, real-time Trust & Safety processes. Key features of the model include its ability to follow user-defined policies, explain classification decisions, and provide nuanced outputs through the structured **harmony response format**, which separates reasoning from final decisions.

The guide emphasizes the importance of well-structured policy prompts, recommending clear segmentation into instructions, definitions, criteria, and examples. It also discusses optimal policy length for effective reasoning, suggesting a range of 400-600 tokens. Various methods for running the model are highlighted, including integration with Hugging Face Transformers, Google Colab, and LM Studio. The post is aimed at ML/AI engineers and Trust & Safety teams looking to enhance content moderation capabilities using AI.

---

### [verifying-implementations.md](https://github.com/openai/openai-cookbook/blob/44859d63eaac1cbba788dcc50a9c62d1a761accd/articles/gpt-oss/verifying-implementations.md)
**Source:** openai/openai-cookbook

The blog post outlines key guidance for developers implementing OpenAI's new gpt-oss models. It highlights critical differences in implementing these models, such as the need for the "harmony response format" and handling "chain of thought" (CoT) between tool calls. Developers are encouraged to adopt the Responses API, which has been specifically designed for optimal performance, particularly in outputting CoT. The post also introduces verification tools available in a Node.js script for testing API compatibility and function calling accuracy. Moreover, it recommends conducting evals using provided test harnesses to ensure correct implementation. Developers can access detailed documentation and code via the gpt-oss GitHub repository link provided. For optimal implementation, maintaining accurate response formats and running comprehensive tests is crucial.

---

### [openai-harmony.md](https://github.com/openai/openai-cookbook/blob/44859d63eaac1cbba788dcc50a9c62d1a761accd/articles/openai-harmony.md)
**Source:** openai/openai-cookbook

The blog post discusses the response format for the OpenAI models and introduces the Harmony renderer library. Key announcements include the structured message format, which employs roles (such as system, developer, user, assistant, and tool) to delineate interactions. The messaging channels, including final, analysis, and commentary, guide how responses are processed and displayed.

The post provides a Python example for using the Harmony library to facilitate weather requests and demonstrate message parsing functionalities. It illustrates the process of defining tools within a developer message for function calling and how to manage structured outputs effectively using special tokens. Additionally, it outlines best practices for generating and handling responses, including scenarios for tool calls and reasoning outputs while ensuring readable formats are maintained throughout the interaction.

---

### [chatgpt_prompt_guide.md](https://github.com/openai/openai-cookbook/blob/44859d63eaac1cbba788dcc50a9c62d1a761accd/examples/chatgpt/chatgpt_prompt_guide/chatgpt_prompt_guide.md)
**Source:** openai/openai-cookbook

The blog post provides a practical guide for Enterprise users to effectively utilize ChatGPT through optimized prompt engineering. Key highlights include the importance of clarity in prompts, treating prompts as clear task assignments, and the iterative nature of refining prompts for better results. Users are encouraged to scope their prompts narrowly to achieve depth and accuracy. The guide introduces a downloadable Skill to streamline the prompting process and enhance consistency. It emphasizes a structured approach using labeled sections for context, instructions, and additional constraints to minimize ambiguity. Additionally, it recommends techniques like meta-prompting, accuracy checks, and iterative improvement to yield reliable outputs. This resource aims to empower users to integrate ChatGPT into their daily tasks for summarizing, drafting, and analyzing information efficiently.

---

### [Using_Azure_Functions_and_Microsoft_Graph_to_Query_SharePoint.md](https://github.com/openai/openai-cookbook/blob/44859d63eaac1cbba788dcc50a9c62d1a761accd/examples/chatgpt/sharepoint_azure_function/Using_Azure_Functions_and_Microsoft_Graph_to_Query_SharePoint.md)
**Source:** openai/openai-cookbook

This blog post outlines a solution for integrating Azure Functions with OAuth and the Microsoft Graph API to enable ChatGPT to access and search Office 365/SharePoint files. The solution offers two distinct approaches: 

1. **Solution 1** returns a base64 encoded file directly to ChatGPT, allowing the AI to interact with the file as if it were uploaded in conversation. This method accommodates various file types but is limited by the file size and number restrictions of GPT Actions.

2. **Solution 2** extracts text from files instead, providing a format suitable for large unstructured documents. This solution is particularly beneficial for analyzing more files in a single query.

Both solutions necessitate an Azure Function setup with proper authentication and permissions to interact with Microsoft Graph, along with detailed installation and coding procedures provided for implementation.

---

### [get-help.md](https://github.com/openai/openai-cookbook/blob/ad5212f9cb953931895b01c5f5bc166fa020e7ca/.github/ISSUE_TEMPLATE/get-help.md)
**Source:** openai/openai-cookbook

The blog post emphasizes that the issues page should not be used for general inquiries about the OpenAI API, as such questions typically go unanswered. Instead, it encourages users to report specific problems with code examples, suggest new examples, or ask pointed questions regarding these examples. For broader discussions, the post provides alternative resources: the OpenAI API Community Forum, OpenAI Discord, and relevant subreddits. For general assistance, it recommends consulting the OpenAI Documentation and Help Center for comprehensive support.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b7a34e6ef13a697197b97bb1c69ddca119efa767/examples/agents_api/sandboxes/databricks/README.md)
**Source:** openai/openai-cookbook

The blog post announces that the Databricks Sandbox now supports the OpenAI Agents API, allowing developers to run AI agent code and tool calls in a secure, serverless environment. This integration enables OpenAI to manage agent orchestration while leveraging Databricks for on-demand computing and governance. The guide details how to provision and manage the sandbox lifecycle using the Databricks SDK, including creating an agent session, provisioning the sandbox, launching the exec-server, and managing execution. Key features include out-of-the-box network connectivity controls, persistent sandbox storage, and a straightforward lifecycle management process. Developers will need both OpenAI and executor API keys for operation, and are advised to configure IP allowlists accordingly. The blog also addresses monitoring, troubleshooting, and resource management within the sandbox environment.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b7a34e6ef13a697197b97bb1c69ddca119efa767/examples/agents_api/sandboxes/databricks/application_managed/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a new feature for managing Databricks sandboxes through an application-driven approach using the Agents API. Key highlights include the lifecycle management of a Databricks sandbox, which allows an application to create sessions, execute code, and run tests without requiring any inbound endpoints or webhooks. Essential prerequisites include enabling the sandbox feature in Databricks, utilizing Python 3.11+, and configuring OpenAI keys with specific permission settings.

The example workflow involves creating a self-hosted OpenAI session, provisioning the sandbox, executing tasks, and finally cleaning up by stopping and deleting the session and sandbox. Notably, the Agents API does not currently support Zero Data Retention (ZDR), a consideration for customers using this feature. The post also provides references for further documentation on Databricks and the Agents API.

---

### [whisper.ipynb](https://github.com/openai/openai-cookbook/blob/b7a34e6ef13a697197b97bb1c69ddca119efa767/examples/azure/whisper.ipynb)
**Source:** openai/openai-cookbook

The blog post outlines how to utilize Azure's OpenAI Whisper model for audio transcriptions. Key features include:

1. **Setup and Authentication:** Users can authenticate using either an Azure API Key or Azure Active Directory (AAD) token credentials. The post provides installation instructions for necessary libraries and details on setting up the OpenAI SDK for both authentication methods.

2. **Deployment:** It guides users on creating a deployment for the Whisper model via Azure OpenAI Studio, emphasizing the importance of the deployment name in subsequent code.

3. **Audio Transcription:** The post demonstrates how to transcribe an audio file by fetching a sample from GitHub and employing the `client.audio.transcriptions.create` method.

For further details, users can refer to the Azure documentation linked within the post.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/README.md)
**Source:** openai/openai-cookbook

The OpenAI Cookbook has been launched, providing example code and guides for common tasks utilizing the OpenAI API. Users need an OpenAI account and an API key, which can be set as an environment variable for easy access in development environments. Most examples are presented in Python, though the principles can be applied in various programming languages. The Cookbook also features an archive of historical examples, although these may reference outdated models or APIs. Users can access the original code and data through a GitHub repository snapshot or search for specific recipes by title in the registry. Additionally, related resources are available for further learning. The Cookbook is released under the MIT License.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/agents_api/sandboxes/e2b/application_managed/README.md)
**Source:** openai/openai-cookbook

The blog post details the implementation of an application-managed E2B sandbox. It defines a process where an Agents API session is created alongside an E2B sandbox, which then executes a command to convert `brief.txt` into `plan.md`. Key setup requirements include configuring `E2B_API_KEY`, `OPENAI_API_KEY`, and a restricted `OPENAI_EXECUTOR_API_KEY`, all tied to the same account and project. The execution script allows six minutes for setup and cleanup and features a ten-minute sandbox timeout. Users are advised to check the E2B for session IDs before retrying creation on timeout. It is emphasized that resource retention is necessary for follow-up operations, and no provisioning webhook handler should be attached to these sessions. Additional references to E2B documentation and examples are also provided for further guidance.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/agents_api/sandboxes/vercel/application_managed/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the implementation of an application-managed Vercel sandbox designed for executing tasks within an isolated environment. The application initiates an Agents API session and a Vercel sandbox to convert a file (`brief.txt`) into a plan (`plan.md`) using the `codex exec-server`. 

Key setup requirements include setting environment variables such as `VERCEL_TOKEN`, `VERCEL_TEAM_ID`, `VERCEL_PROJECT_ID`, and both `OPENAI_API_KEY` and a restricted `OPENAI_EXECUTOR_API_KEY`. The execution has a time limit of ten minutes and allows for cleanup operations on failure.

To run the application, users must execute a script from the Cookbook repository, and it’s essential to monitor any potential timeout issues during sandbox creation. The post provides references to relevant documentation for further guidance on Vercel Sandbox functionality and SDK usage.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/codex/goals/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a method for checking a Codex goal against a checkout benchmark using Python. Users can prepare an offline exercise with Python 3.14 to execute a checkout script and tests exclusively utilizing the standard library, eliminating the need for external keys or services. The post details the steps to run a goal in Codex, including using the Codex CLI and submitting specific commands to measure checkout latencies. It emphasizes verifying the outcome by running a checker that matches expected values, highlighting the trade-off between worker count and correctness. Additionally, the exercise is noted as a candidate for future maintenance and review, with ongoing CI testing and necessitating repeated runs if there are changes to the model or benchmarks.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/codex/iterative_repair/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of Codex in non-interactive mode to repair outdated Python examples. Users can test the examples offline using Python 3.14 without the need for Jupyter, simply running a script that checks for successful edits. For live testing, participants should utilize a trusted Codex CLI, ensuring their API keys are secure. The process involves sending public code and check results to Codex, with the expectation of incurring API charges for CLI invocations. The post provides instructions for troubleshooting issues, such as checking the CLI version or comparing fixture changes. It emphasizes careful review of changes and suggests using a fresh output directory for each test run. The examples provided await future maintenance and review.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/codex/reporting_parity/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a hands-on exercise for modernizing codebases using Codex, specifically focusing on reporting migrations. It details how to execute a script, `report.py`, using Python 3.14 to evaluate reporting parity against a fixed set of synthetic data. The script highlights differences in output formatting for amounts with two rounding rules: 'even' and 'away'. Users can run offline checks and live diagnostics using specified commands with the Codex CLI. The post emphasizes observing legacy report conventions, particularly in formatting signed zeros. It includes instructions for maintaining the example through testing and linting tools. The exercise is part of a broader effort to modernize codebases, with continuous integration to ensure accuracy in future modifications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/codex/workflow_review/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a workflow for reviewing a Codex plan prior to writing files, demonstrated through a four-phase to-do list app example. Users are instructed to start offline in a specific directory using Python 3.14 to run a review command, expecting an error due to missing files. The process includes a live correction using the Codex CLI, which operates in a read-only sandbox, ensuring that file paths are accurately matched without validating contents. The checker verifies that required paths are presented correctly. Additionally, the post details how to verify changes using unit tests and linting tools, with CI support for offline tests. It emphasizes that the workflow requires maintenance and periodic reviews to adapt to changes in CLI, models, and planning rules.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/README.md)
**Source:** openai/openai-cookbook

The blog post details the process of building a private flight assistant using the OpenAI Agents SDK and Amazon Bedrock. It provides a comprehensive guide on connecting ChatGPT to a workflow that utilizes Amazon Bedrock, focusing on a fictional airline named Eliza Airlines. Key features include creating validated, read-only tools for flight status checking, secure connection setups (Secure MCP Tunnel), and the use of a local agent to interact with Amazon’s services.

The post emphasizes necessary prerequisites, such as required AWS configurations and access permissions, alongside detailed development instructions, including software installation, project cloning, and environment variable setups. Additionally, it discusses the use of tracing for monitoring agent operations, with options for exporting data to both AWS and OpenAI traces. The guide is structured to assist developers in customizing the solution for their specific needs.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/partners/harness_aware_plugin_evals/README.md)
**Source:** openai/openai-cookbook

The blog post discusses a local evaluation of a data plugin for assessing employment and pricing questions without querying external databases. It outlines a walkthrough for comparing responses from a resolver, a Responses API loop, and a Codex plugin across various testing scenarios. Essential components include using Python 3.14, setting up dependencies, and running tests, which are expected to achieve high accuracy scores. A separate live execution using an OpenAI API incurs charges and requires specific configurations for accurate assessment. The post also details how to adapt the experiments and maintain the evaluation setup, highlighting the need for systematic checks and reruns after any updates. Finally, it emphasizes maintaining original recordings for comparison and continuous integration testing for reliability.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/42315de7755f2691bf60a49011fe4b4df8635137/examples/vector_databases/oracle_db/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the integration of OpenAI's embeddings with Oracle AI Database, emphasizing its use for vector search and durable agent memory. It highlights key files, notably two notebooks that build deep-research agents and semantic search workflows using LangChain. 

The architecture allows for efficient semantic retrieval by combining OpenAI embeddings with LangChain’s vector store and Oracle AI Database, making it easier for developers to prototype and deploy applications without complex infrastructure. 

The post outlines the prerequisites and steps to set up the environment, including installing required Python packages and configuring connection settings. By the end, users will have created a functional semantic search example and a foundation for expanding into larger retrieval or agent-based applications.

---

### [model-checks.md](https://github.com/openai/openai-cookbook/blob/ef1089a8fc779c680e6e18a8c88e5962c7a7e0ec/.github/model-checks.md)
**Source:** openai/openai-cookbook

The blog post provides guidance on utilizing a Python script to check for upcoming and past shutdowns of models and APIs. It details how to run the script with Python 3.11 or later to identify any shutdown warnings within the next 30 days, including usage instructions for various command-line options. The script covers checks for model settings in Python, JavaScript, and TypeScript, and scans relevant Markdown and notebook files, while also monitoring configuration files in TOML, YAML, and JSON formats. The post emphasizes the importance of verifying model IDs and endpoints against the OpenAI API deprecations table before making replacements. It encourages proper documentation of any shutdowns and suggests running unit tests to ensure compliance with update rules.

---

### [policy_to_review_prior_authorization_agents_sdk_agentcore.ipynb](https://github.com/openai/openai-cookbook/blob/9afcd266741a22cab36a4141836f196ba2766f04/examples/partners/AWS/policy_to_review_prior_authorization_agents_sdk_agentcore.ipynb)
**Source:** openai/openai-cookbook

The blog post outlines the development of a prior authorization review assistant utilizing the OpenAI Agents SDK and Amazon Bedrock AgentCore. It details the creation of an application that processes sample prior authorization submissions alongside public CMS policy documents to generate assessments for human reviewers. Key features include extracting policy criteria, validating submitted evidence, and producing a human-review queue through a series of OpenAI models—specifically GPT-5.6 agents named Luna, Terra, and Sol. An essential part of the setup involves configuring the environment and managing AWS resources through a notebook interface. The application is designed to ensure a qualified reviewer finalizes coverage decisions, leveraging the robust model suite available through Amazon Bedrock and the OpenAI SDK. The example focuses on synthetic data and specific policy mapping for demonstration purposes.

---

### [sample-catalog.md](https://github.com/openai/openai-cookbook/blob/01653852827fde157bd7318a99415785899492fb/.github/sample-catalog.md)
**Source:** openai/openai-cookbook

The blog post outlines guidelines for maintaining a sample maintenance catalog, which tracks maintenance evidence for application examples. Key announcements include the use of a unique `entry` for each example, documentation of sources, and the importance of listing model IDs and dependencies. The workflow emphasizes regular review processes, with evidence summaries published weekly. It details steps for triaging reports, including checking for overdue reviews and missing Continuous Integration (CI) paths. Additionally, the post highlights the necessity of documenting offline coverage to support samples and emphasizes the responsibilities of GitHub users or teams in maintaining ownership of samples. Users are encouraged to validate entries against the provided schema and utilize specific commands for summary generation and testing.