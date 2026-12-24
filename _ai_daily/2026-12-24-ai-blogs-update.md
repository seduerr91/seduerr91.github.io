---
title: AI Agent Evolution – Trends and Key Announcements
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-24"
---
**Meta-Summary of Key Trends and Announcements:**

Across the collection of blog posts, several major trends and important announcements stand out in the evolution of AI agent applications, development workflows, and evaluation methodologies:

1. **Migration to Modern APIs & Infrastructure:**  
   There is a strong emphasis on migrating legacy systems and models—such as transitioning from Whisper, Claude, and Chat Completions—to OpenAI’s latest APIs (Agents SDK, Responses API, Realtime, GPT-Transcribe, Promptfoo, etc.). Step-by-step migration guides, automated checks, and sandboxed agents are frequently highlighted, making these transitions safer, more auditable, and less risky for production systems.

2. **Enhanced Evaluation and Testing Frameworks:**  
   Numerous posts introduce robust tools for evaluating AI models and conversational agents, including local and live testing harnesses (Crawl, Walk, Run), macro evaluation of synthetic traces, and structured image and audio analysis. There’s an increased focus on reproducibility, data privacy, and systematic validation of both AI outputs and migrations.

3. **Improved Developer Tools for Productivity and Safety:**  
   Key improvements include new SDK deployment managers, parallel request processors, security scanning integrations (Bandit/Ruff), and structured project and code review workflows. Features like guardrails, compensation for cost control (budget controllers), and maintenance catalogs are promoted to ensure application safety, security, cost-effectiveness, and accountability.

4. **Advances in Voice, Transcription, and Multimodal Capabilities:**  
   The rollout of live and offline evaluation tools for voice agents, real-time translation technologies, improved speaker diarization, and audio understanding for meeting notes demonstrates rapid gains in multimodal AI capabilities. Special attention is paid to pronunciation, regional voice tuning, speaker attribution, and integrating audio with visual (image, document) analysis.

5. **Structured Output and Function-Calling:**  
   Posts detail standardization around message structuring, prompt formatting, and the use of structured outputs and function calls (e.g., Harmony response, Model Context Protocol, tool integration) across dialogues, document understanding, and plugin evaluations—raising reliability and interoperability.

6. **Focus on Realistic and Interactive Applications:**  
   There is a continued drive toward real-world deployments: from SOP-adhering customer service agents, travel concierge and data analysis assistants, to support ticket budgeting and product listing reviews. Demo applications with detailed setup, privacy, and troubleshooting guidance are provided for hands-on experience.

7. **Continuous Maintenance, Accountability, and Security:**  
   The launch of maintenance tracking catalogs, guidelines for safe code contributions, and rigorous review/ownership assignment ensures long-term code and data integrity. Security practices—such as reporting vulnerabilities, sandboxing, and safeguarding sensitive information—are consistently reinforced.

8. **Collaborative and Open Frameworks:**  
   Many posts invite developer contributions, highlight multi-team and external collaborations, and provide comprehensive documentation, code samples, and open references for reproducibility and shared progress across the community.

**In summary:**  
The blog series signals a shift toward more robust, secure, and maintainable AI agent systems, with clear paths for migration, comprehensive evaluation harnesses, broader modality support (text, audio, images), structured interoperability, and a strong commitment to safety, cost control, and collaborative improvement.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/6b579a83ee23412bdbe872578170643bab9d5bf2/examples/agents_sdk/deployment_manager/README.md)
**Source:** openai/openai-cookbook

The blog post announces the release of the Agents SDK Deployment Manager, enabling users to run Agents SDK demo projects locally and inspect their traces via a web interface. Key prerequisites include Python 3.12+, Node.js 24, and Docker for the default local deployment. Users can start the manager with `make run` and view deployments at `http://127.0.0.1:8732`. The manager supports local process and Docker deployments, allowing for detailed inspections of app entry points, dependencies, environment variables, and logs. It captures traces locally while also integrating with the OpenAI Platform for broader trace analytics. The post emphasizes the configuration needed for deploying applications and introduces several make targets for deployment management.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/61d193350e063239fc8a6f9529c39978112e5e1f/examples/evals/realtime_evals/README.md)
**Source:** openai/openai-cookbook

The blog post provides a technical guide for evaluating a Realtime voice agent through simulated support calls. Key features include the ability to replay fictional support calls using specific datasets, with detailed instructions for setup and data validation. Users can utilize Python 3.12 or later along with the `uv` CLI tool to install necessary components and run evaluations without API keys. The guide outlines three test approaches: Crawl, Walk, and Run, each with unique methodologies for assessing the assistant's performance. It also highlights the importance of data security, advising users to maintain the privacy of generated run directories and to validate results meticulously. Additionally, the post encourages users to visualize evaluation outcomes locally and offers step-by-step commands to facilitate the testing process.

---

### [model-checks.md](https://github.com/openai/openai-cookbook/blob/9d3c655794c91f6b25e07a2ef0f63f18848c0092/.github/model-checks.md)
**Source:** openai/openai-cookbook

The blog post announces a new script for tracking upcoming and past model shutdowns in a codebase. Users can run `python3 .github/scripts/check_models.py` to identify model IDs set to retire within the next 30 days. This script integrates with GitHub Actions to provide warnings for upcoming shutdowns and will mark retired models as failed in pull requests if there is an increase in references within the code. The article outlines the procedure for updating a model shutdown date table and emphasizes the importance of monitoring specific model references in various programming languages. The initial database will include 173 model IDs, with updates required for accuracy. Additionally, it highlights the need for manual review of dynamic values and changes that may not alter the reference counts.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/5127c1c4e1b45420d68fb345eef518ab9080bcf9/examples/agents_api/migrate-from-claude-managed-agents/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the migration process from Claude Managed Agents to the OpenAI Agents API. Key announcements include step-by-step guidelines to establish a baseline conversation, run local checks, and map functionality between the two platforms. It emphasizes maintaining authorization during lookups, ensures both turns of conversation occur within a single session, and highlights the importance of error handling and session management in production. The post also provides examples of code and commands to test and implement the migration using Python, with recommendations for managing multiple agents in workflows and transferring existing conversations. Additional considerations for authorization, testing failures, and configuration options are also discussed, ensuring a comprehensive approach to migration.

---

### [openai-harmony.md](https://github.com/openai/openai-cookbook/blob/77dbd324ff441439d8bd712486e56295a5dae5af/articles/openai-harmony.md)
**Source:** openai/openai-cookbook

The blog post discusses the OpenAI Harmony response format for utilizing the gpt-oss model. Key features include defining roles (such as system, developer, user, and assistant) to clarify message sources and purposes, alongside a structured channel system that determines how replies are handled. It introduces the Harmony renderer library, providing a Python example that illustrates how to send structured messages and parse responses without needing model weights or an API key. Additionally, it elaborates on prompt formatting, special tokens, and message formats essential for generating chat-like interactions. The post emphasizes the importance of ensuring messages are properly structured and utilizes function calls for tool integration, such as fetching weather data.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/77dbd324ff441439d8bd712486e56295a5dae5af/examples/harmony_response_format/README.md)
**Source:** openai/openai-cookbook

This blog post details how to render and parse a weather inquiry using the Harmony tool in a token-level interface for gpt-oss. It introduces the `weather.py` script, which employs the official Harmony renderer with fixed messages to simulate a weather report without actual model execution or external API calls. Instructions are provided for setting up a Python virtual environment and running the script, which caches necessary vocabulary for efficiency. 

The post outlines key functions, such as `weather_prompt` for defining the inquiry, `completion_tokens` for managing prompts, and `parse_completion` for validating actions. It emphasizes maintaining conversation history while preparing each prompt and suggests running offline tests to verify functionality. Finally, it highlights precautions against treating timeouts or token limits as completed actions.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/fc420a98b6ebef6d7b64a17206ca3317d021fb46/examples/gpt_live_guardrails/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of guardrails for a GPT-Live cooking assistant, focusing on managing user interactions seamlessly. Key features include intervention mechanisms that redirect users back to cooking topics when off-topic requests arise. The post provides a comprehensive walkthrough for testing these functionalities using Python, detailing commands to check recorded examples against expected security and quality metrics. Users can create synthetic call scenarios that test various aspects, such as scope, safety, and audio quality, without incurring API charges during live calls. Additionally, it emphasizes the need for appropriate permissions when utilizing speech inputs and outlines how to customize the assistant's responses through prompt editing. The guide concludes with instructions for running offline tests and ensuring system compatibility.

---

### [gpt_live_guardrails.md](https://github.com/openai/openai-cookbook/blob/fc420a98b6ebef6d7b64a17206ca3317d021fb46/examples/gpt_live_guardrails/gpt_live_guardrails.md)
**Source:** openai/openai-cookbook

The blog post discusses the development and implementation of guardrails for GPT-Live voice agents to ensure appropriate responses during live interactions. Key features include methods for real-time intervention while the agent is speaking, including input checks that prevent inappropriate replies and output checks that hold speech until verified. The post provides Python scripts for testing these functionalities, alongside various strategies for evaluating and managing audio quality, detecting abusive language, and maintaining the conversation's topic. Notable techniques involve measuring intervention timings, responding to noise and overlapping speech, and adjusting policies for handling different types of requests. Overall, the outlined system aims to enhance user experience and safety in voice interactions with AI assistants.

---

### [audio_understanding_voice_tuning.md](https://github.com/openai/openai-cookbook/blob/afccf8d7ac38f19a5037ff782f968588b9461b87/examples/audio/audio_understanding_voice_tuning.md)
**Source:** openai/openai-cookbook

The blog post discusses the evaluation and tuning of GPT-Live voices for improved audio comprehension, emphasizing pronunciation accuracy across different languages, including Hindi, Spanish, and Arabic. It highlights specific methods for testing voice adjustments through recorded examples and live trials, such as tracking pronunciation changes in the name "Lakshmi" and assessing regional fits in Spanish dialects. Key findings are documented using a five-point evaluation scale, revealing significant improvements in naturalness and clarity with adjusted pronunciations. The post also provides technical guidance on using Python for local comparisons, running live pronunciation changes, and interpreting results through structured assessments. It concludes with best practices for systematic voice and prompt comparisons to enhance conversation quality in multi-turn interactions. For more detailed procedures, referenced links to the GitHub repository are provided for practical implementation.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/afccf8d7ac38f19a5037ff782f968588b9461b87/examples/audio/audio_understanding_voice_tuning/README.md)
**Source:** openai/openai-cookbook

The blog post provides a detailed overview of the tools and methodologies for evaluating and tuning GPT-Live voices, emphasizing the process involved in checking pronunciation, regional delivery, and ensuring language consistency as selected by users. Key features include a walkthrough for conducting listening tests, the requirement for Python 3.11 or later, and specific commands for setting up the environment and running evaluations without needing an API key. The post outlines the process for running live trials, planning conversation comparisons, and grading audio splits, introducing procedures for testing prompt and voice changes. Additional technical settings and recommendations for operating the tuning scripts are provided, as well as guidance on testing and local checks. The work builds upon contributions from Marlene Spangenberg, Duygu Ider-Schuetz, and Anchit Nishant.

---

### [audio_understanding_voice_tuning_guide.md](https://github.com/openai/openai-cookbook/blob/afccf8d7ac38f19a5037ff782f968588b9461b87/examples/audio/audio_understanding_voice_tuning_guide.md)
**Source:** openai/openai-cookbook

The blog post outlines a guide for evaluating and tuning GPT-Live conversations using audio understanding. Key features of this process include the ability to assess recordings for pronunciation, pacing, voice consistency, and audio artifacts by sending live or recorded audio to OpenAI’s models. It describes a structured audio evaluation loop that involves recording, evaluating, revising, and comparing audio outputs to identify and address specific issues.

Developers can create custom voices from recordings or descriptions, allowing flexibility in voice selection and application customization. The integration of audio understanding with prompt-to-voice functionality facilitates targeted improvements in voice delivery. Practical examples, such as a shopping assistant, demonstrate the framework for refining voice characteristics and pronunciation across different languages. This methodology empowers developers to optimize their voice assistants effectively through a systematic audio evaluation process.

---

### [Realtime_eval_guide.md](https://github.com/openai/openai-cookbook/blob/772cb7a9678bfcdcb279946c27752083c8a49150/examples/Realtime_eval_guide.md)
**Source:** openai/openai-cookbook

The blog post introduces a guide for conducting real-time evaluations of voice agents utilizing a Python framework. Key features include the ability to replay calls with specific order IDs, inspect tool arguments, and listen to responses to identify failures in the conversation flow. The guide outlines three main testing methods: assessing a recording with modified caller inputs, analyzing conversations dependent on tool results, and utilizing synthetic recordings for controlled experiments.

Users are instructed to validate inputs without API keys and manage sensitive data responsibly. The blog emphasizes the importance of establishing benchmarks and categorizing caller requests to pinpoint failures effectively. Additionally, it discusses employing both automated and human review methods to grade responses. Overall, the guidance provides a comprehensive approach to optimizing voice agent performance through structured testing and evaluation techniques.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/772cb7a9678bfcdcb279946c27752083c8a49150/examples/evals/realtime_evals/crawl_harness/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a testing procedure for a scripted caller turn using the `gpt-realtime-2.1` model. Users can quickly modify caller phrases by utilizing a CSV file that provides dialogue input. Key steps include running validation scripts and setting the `OPENAI_API_KEY` for the paid test, which involves sending caller scripts and audio to the API. Results can be analyzed by comparing generated audio with original phrases, specifically checking for correct tool calls. The post also details how to customize tests by modifying data CSVs, changing models or system prompts, and managing audio uploads. Users are advised to maintain privacy by deleting run directories after review.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/772cb7a9678bfcdcb279946c27752083c8a49150/examples/evals/realtime_evals/results_viewer/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a Streamlit application designed for exploring saved realtime evaluation runs from various harnesses, including crawl, walk, and run harnesses, along with bootstrap-generated evaluation folders. Key features include a Comparison View for assessing metrics across multiple runs and a Run Viewer for inspecting individual runs, which presents detailed data such as results, audio artifacts, and event logs. The app also differentiates between crawls and walks, offering a Simulation Viewer for run harness inspections. Users can run the app locally after installing development dependencies. Required files for proper functionality include `summary.json` for aggregate metrics and `results.csv` for per-example results. The app supports recursive discovery of nested result directories, ensuring a flexible structure for stored runs.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/772cb7a9678bfcdcb279946c27752083c8a49150/examples/evals/realtime_evals/run_harness/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the procedure for testing conversations using mock tools in simulation scenarios. Key features include the use of a simulation index that links to JSON files for each scenario, with specific examples such as checking the order status for `ORD-1001`. It provides detailed instructions on running offline setups and validating input using provided commands.

The testing requires setting up an API key for authorized AI models, emphasizes keeping data private, and stresses reviewing outcomes through scorecards that measure success across turns. Instructions are given for adapting simulations by copying CSV and scenario files while ensuring unique identifiers. Overall, the post serves as a comprehensive guide for developers to evaluate conversation models using mock tools effectively while maintaining data integrity and privacy.

---

### [SKILL.md](https://github.com/openai/openai-cookbook/blob/772cb7a9678bfcdcb279946c27752083c8a49150/examples/evals/realtime_evals/skills/bootstrap-realtime-eval/SKILL.md)
**Source:** openai/openai-cookbook

The blog post outlines the process for bootstrapping a new real-time evaluation (eval) folder within a specified repository. Key elements include:

1. **Purpose**: The guide helps users create their evaluation framework by selecting appropriate harnesses from existing examples and scaffolding essential files.
  
2. **Input Requirements**: Users must provide key inputs such as the eval name, goal, harness choice, and any data or tools relevant to the project before file creation.

3. **Workflow Steps**: The process involves gathering inputs, selecting the harness type (crawl, walk, or run), normalizing data, authoring starter samples, running scaffold scripts, and validating them through smoke and full evaluations.

4. **Best Practices**: The post emphasizes avoiding generic placeholder data, ensuring accurate README documentation, and storing newly created folders within a specific directory.

5. **Completion Criteria**: A task is deemed complete when all necessary files and validations are successfully executed, ensuring a functional evaluation setup for users.

---

### [harness-selection.md](https://github.com/openai/openai-cookbook/blob/772cb7a9678bfcdcb279946c27752083c8a49150/examples/evals/realtime_evals/skills/bootstrap-realtime-eval/references/harness-selection.md)
**Source:** openai/openai-cookbook

The blog post provides guidance on selecting the appropriate realtime evaluation harness based on user needs. Three harnesses are delineated: 

1. **Crawl**: Ideal for users needing quick iterations with basic text input and synthetic audio generation. It requires text prompts and outputs CSV files with immediate commands.
2. **Walk**: For users prioritizing saved audio with realistic replay characteristics, such as telephony effects. It necessitates existing audio files or text content convertable to audio.
3. **Run**: Designed for evaluating multi-turn interactions and tool mocks with defined simulation criteria and outputs.

Additionally, the post outlines recommendation rules, detail requirements for data contracts for each harness type, and expectations for README documentation to facilitate user understanding without needing to delve into the source code.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/772cb7a9678bfcdcb279946c27752083c8a49150/examples/evals/realtime_evals/walk_harness/README.md)
**Source:** openai/openai-cookbook

The blog post introduces features for comparing AI-generated call responses and enhancing voice generation. Users can replay a saved call recording using a provided dataset of AI-generated calls in WAV format. It outlines steps for offline setup, including running specific commands to evaluate AI responses and manage results, with a focus on keeping generated results private. For users wishing to supply their recordings, instructions are provided on modifying the dataset's crawl columns and validating inputs. Additionally, an optional recording generation process utilizing FFmpeg is described, along with commands to test AI-generated speech and save outputs. Users are reminded to handle data responsibly, ensuring privacy and permission for recordings.

---

### [sop_to_voice_agent_builder.md](https://github.com/openai/openai-cookbook/blob/45feedb0b19d7a0e728c548870161846ddd5f679/articles/sop_to_voice_agent_builder.md)
**Source:** openai/openai-cookbook

The blog post introduces a new capability with GPT-Live for building voice agents that adhere to Standard Operating Procedures (SOPs) during conversations. It outlines the architecture that allows for low-latency, interactive dialogue while maintaining control over procedure adherence. Key features include recorded examples of calls, diagrams to illustrate workflow management, and runnable code examples for developers.

Two workflows are showcased: one for e-commerce customer service handling a return SOP and another for an availability interview process. The article details how the GPT-Live system can efficiently manage interruptions and policy negotiations during these interactions. Additionally, it provides specific setup instructions and examples of using the system in practice, highlighting its potential for creating user-friendly and procedural-compliant voice interactions.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/45feedb0b19d7a0e728c548870161846ddd5f679/examples/audio/sop_voice_workflows/README.md)
**Source:** openai/openai-cookbook

The blog post provides detailed guidance on utilizing voice agents in Standard Operating Procedures (SOPs) for tasks like handling damaged deliveries and recording interview shifts. Key features include offline running capabilities without the need for API keys or microphones, using Python 3.12. For live operations, dependencies must be installed, with specific OpenAI models allocated for tasks. Users can test both voice input and recorded commands, providing synthetic caller audio for particular scenarios. The post also emphasizes reviewing recorded calls and their outcomes to verify process efficiency. Finally, it outlines offline checks to ensure code quality and functionality through installation and testing commands, enhancing the setup experience and usability for developers.

---

### [REPORT.md](https://github.com/openai/openai-cookbook/blob/45feedb0b19d7a0e728c548870161846ddd5f679/examples/audio/sop_voice_workflows/delivery/REPORT.md)
**Source:** openai/openai-cookbook

The blog post presents a comparative analysis of the backend performance of two models, Terra and Luna, in handling customer queries for a store. The evaluation measured how effectively each model executed a series of tasks across 68 trials, with Terra successfully completing all procedures compared to Luna's 65 out of 68. Key findings included Terra's superior handling of credit and replacement requests, with median backend response times of 2.88 seconds for Terra versus 3.18 seconds for Luna. The analysis identified several issues, such as Luna misinterpreting consent for credit amounts and handling incorrect address requests. The tests were designed to uncover mistakes that could go unnoticed in usual routing processes. Overall, Terra demonstrated a clearer understanding and execution of the store procedures, highlighting the importance of design in automated customer service systems.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/d7aa78da9b2ca80bbef917b1f36b1018eb6371e6/examples/agents_sdk/sandboxed-code-migration/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the migration of two Python services from Chat Completions to the Responses API using a sandbox agent. It provides a detailed walkthrough on setting up the agent and reviewing migration patches. Users are advised to run tests using Python 3.10 or newer in a fresh virtual environment without needing Docker or an API key, followed by concise commands for testing and code checking. For a paid migration, users must set up Docker, use their OpenAI API key, and run specified commands to manage the migration process. The output includes directories for the migrated services and a batch summary that helps verify migration correctness. Additionally, the post highlights the importance of keeping logs private and managing output directories to avoid confusion during retries or interruptions. A full walkthrough is available for optional features and tracing methods.

---

### [AGENTS.md](https://github.com/openai/openai-cookbook/blob/d7aa78da9b2ca80bbef917b1f36b1018eb6371e6/examples/agents_sdk/sandboxed-code-migration/migration_agent/AGENTS.md)
**Source:** openai/openai-cookbook

The blog post outlines a structured process for migrating code within a specified repository. Key directives include adhering to the migration guidelines stated in `repo/MIGRATION.md`, ensuring that public function signatures and behaviors remain intact. The migration workflow consists of running a baseline test, making necessary code edits, and executing a check and final test command, all while documenting outcomes, changes, and generating a Markdown migration report. Specific editing rules emphasize the importance of narrow scope modifications, avoiding external installations, and utilizing fake clients in final tests. The instructions also detail the format for returning applied patches and changed files. Overall, the migration agent aims for meticulous documentation and structured output throughout the process.

---

### [sandboxed_code_migration_agent.md](https://github.com/openai/openai-cookbook/blob/d7aa78da9b2ca80bbef917b1f36b1018eb6371e6/examples/agents_sdk/sandboxed-code-migration/sandboxed_code_migration_agent.md)
**Source:** openai/openai-cookbook

The blog post details the process of migrating two Python services that utilize Chat Completions to the OpenAI Responses API, maintaining their functionality. Key features include using the OpenAI Agents SDK to create sandbox agents for code editing and testing in a secure environment. The migration involves establishing a baseline with specific Python versions, creating separate workspaces for each service, and conducting the migrations sequentially using Docker. After migration, proposed changes are reviewed and validated through an artifact checker, which ensures that all tests pass and changes are implemented correctly. Optional configurations are available for model selection and documentation access. This structured approach allows for efficient and safe migration of legacy systems to the new API.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/0d14ba3e3a9b90258f7264224fac8e3e8688ee53/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a comprehensive guide to building a private flight assistant using the OpenAI Agents SDK and Amazon Bedrock AgentCore. The tutorial features a fictional airline, Eliza Airlines, and teaches users how to connect ChatGPT to a workflow that supports read-only flight status queries via structured tools. Key components include the Model Context Protocol (MCP), which facilitates structured interaction, and the use of a Secure MCP Tunnel for secure connections.

The post specifies prerequisites such as an AWS account, OpenAI organization membership, and the installation of necessary software like Git and Node.js. It also provides configuration details for setting up the execution path, emphasizing the importance of permissions and observability. Ultimately, developers are instructed on how to adapt the example to their needs while ensuring adherence to security protocols.

---

### [aws-iam.md](https://github.com/openai/openai-cookbook/blob/0d14ba3e3a9b90258f7264224fac8e3e8688ee53/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/docs/aws-iam.md)
**Source:** openai/openai-cookbook

The blog post outlines key configurations and permissions for using the Amazon Bedrock AgentCore, emphasizing a streamlined approach for developers to access pre-deployed runtimes. Developers can be granted invoke-only access without needing to alter AWS infrastructure. 

Essential preconditions include installing specific local tools like Node.js and Python. Telemetry publishing is managed by roles set by AWS administrators to ensure proper logging and observability. Developers are instructed to set up their AWS CLI profiles for role assumption and runtime invocation.

Additionally, there are recommendations for separate permissions for those involved in the optional AgentCore Evaluations, aimed at minimizing access risks. The post stresses that Runtime configurations and permissions must be predefined by administrators to ensure a secure and efficient development environment.

---

### [chatgpt_agents_sdk_aws_agentcore_cookbook.ipynb](https://github.com/openai/openai-cookbook/blob/0d14ba3e3a9b90258f7264224fac8e3e8688ee53/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/notebooks/chatgpt_agents_sdk_aws_agentcore_cookbook.ipynb)
**Source:** openai/openai-cookbook

The blog post outlines a comprehensive guide on building a private flight assistant using ChatGPT, the OpenAI Agents SDK, and Amazon Bedrock. It specifically focuses on creating a fictional airline, **Eliza Airlines**, where users can interact with the assistant to access flight information.

Key features include:

- The ability to expose read-only tools to ChatGPT, ensuring validated inputs and outputs.
- Integration with OpenAI Secure MCP Tunnel for private tool server connections.
- Execution of an Agents SDK workflow utilizing a Bedrock model, along with local integration checks.
- A Model Context Protocol (MCP) that facilitates tool discovery and structured input/output exchanges, iterating through a structured request and response flow.
- Tools like **Promptfoo** for response evaluation and **AgentCore Observability** for tracing execution, ensuring proper function and performance validation.

The blog emphasizes prerequisites required for setup and offers options for local execution or utilizing AWS-hosted runtime environments.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/17ace9c7dbc7e26379fd22e6851609635c618ec4/examples/decisions/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API, emphasizing its capability to route customer support messages and review product images. A key feature allows users to categorize support queries into specific queues, such as `card_payment_fees` or `account_access`, through a Python example. It outlines various commands for previewing requests and running live demos, highlighting the ability to process messages without requiring an API key for initial testing. The API's responses, including a confidence score for routing decisions, facilitate effective message handling. Additionally, the post provides instructions for adapting routing options, maintaining examples, and running tests. It notes that the dataset for queries is derived from the BANKING77 dataset, ensuring transparency in source attribution. Overall, the post serves as a practical guide for implementing the Decisions API in customer support applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/35beea71eb6b2d408a59c77d9f31f4cd08079ce7/examples/parallel_requests/README.md)
**Source:** openai/openai-cookbook

The blog post announces a new Python processor designed to manage parallel requests to the OpenAI API while adhering to rate limits. Users can execute both dry runs and live requests, sending multiple requests from a JSONL file where each object specifies API parameters and optional metadata. Key features include support for different OpenAI endpoints, configurable concurrency, and request budgets, which help manage costs and API usage. Users are advised to ensure their input data is well-formatted and to utilize the dry run feature to prevent issues. Also highlighted are guidelines for handling errors and request limits, with the processor set to create new result files rather than appending to existing ones. Overall, this utility, currently in development, aims to streamline OpenAI API interactions while maintaining compliance with usage quotas.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/7152f726489041ea23abb82378412b721a514636/examples/agents_api/apps/data_analyst/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Agents API for building a data analyst tool using Python. It provides a practical example demonstrating how to query a database and manage sessions while allowing users to ask questions and refine queries interactively. Key features include the ability to run SQL queries, manage conversation history, and save personal corrections for improved accuracy over time.

Readers are guided to check an example offline by installing necessary packages and running scripts to test features like signup counts and session cleanup. A live demo can be accessed using an application key, with an emphasis on security measures for database connections.

The post also highlights necessary steps for connecting to a PostgreSQL database, ensuring restricted access, and maintaining shared knowledge within the analyst tool. Overall, it serves as a resource for developers looking to integrate the Agents API in their applications.

---

### [prompt-optimization-cookbook.ipynb](https://github.com/openai/openai-cookbook/blob/65b4276f7a64c419634758b52bb249ac0f471a29/examples/gpt-5/prompt-optimization-cookbook.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses the migration of prompts for GPT-5 using the Prompt Optimizer, emphasizing an experiment comparing baseline and optimized prompts for tasks related to coding efficiency and financial question answering. The experiment revealed that the optimized coding prompt improved execution performance, reducing average runtime from 7.906 to 6.977 seconds and peak memory usage from 3,626.3 KiB to 577.5 KiB. In financial question answering, a revised prompt prompted the model to strictly use provided evidence, leading to improved accuracy in responses, addressing issues like context reliance and query noise. The findings highlight the effectiveness of prompt optimization in enhancing model performance and reliability across different tasks.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f0e30e80c1e40731b0893e74f652870ae710f3dd/examples/voice_solutions/realtime_translation_guide/browser-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a new feature allowing real-time audio translation in Chrome using OpenAI's Realtime API. Users can play an English audio recording in one tab while hearing Spanish translation with live captions in another tab. The setup involves running a local server with Node.js and configuring environment variables for API keys. Key functionalities include sharing the selected tab’s audio and controlling playback with specific commands. The demo supports initial testing without an API key and includes verification steps for system checks. Users can also conduct paid WebSocket translation sessions, and customize translation models for different languages. The post emphasizes ensuring permissions for shared audio and outlines the setup process for running the demo locally. For further details, it references a realtime translation guide and additional documentation.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6d5791601bd8b6348848cd9248ab8a90e75a216/examples/partners/schemaflow_design_guide/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the use of the OpenAI Agents SDK for reviewing loyalty-tier changes via a PostgreSQL cluster in the SchemaFlow framework. Key highlights include detailed instructions for running offline checks using Python 3.14 and associated Bash scripts, which validate field checks and PostgreSQL interactions. Users are instructed to perform a paid comparison with API calls to `gpt-6-luna`, emphasizing the need for a valid OpenAI API key and cautioning against using rehearsal SQL on real databases. Maintenance recommendations include the importance of regular checks following SDK or contract updates. It concludes that the candidate solution requires a designated maintainer and emphasizes the necessity of validating potential discrepancies in contracts during the review process.

---

### [schemaflow_cookbook.md](https://github.com/openai/openai-cookbook/blob/c6d5791601bd8b6348848cd9248ab8a90e75a216/examples/partners/schemaflow_design_guide/schemaflow_cookbook.md)
**Source:** openai/openai-cookbook

The blog post introduces the use of the OpenAI Agents SDK for rehearsing a database change, specifically a loyalty tier migration. The example involves verifying whether to copy the correct 'current' row from a data warehouse during a migration process. SchemaFlow checks requests against proposed plans and resulting rows to ensure accuracy. The procedure includes defining changes in SQL, checking dependencies, and using a rehearsal on a local PostgreSQL instance to validate scripts without impacting production data.

Additionally, the Agents SDK automates parsing requests, checking impacts, and sequencing operations like column creation, backfill, and indexing. The process aims to prevent errors and ensure robust contract alignment between changes proposed and executable SQL, ultimately streamlining database migrations. Key contributors from OpenAI and Altimetrik collaborated on developing this solution, detailing methodologies in a shared repository.

---

### [moving-from-openai-evals-to-promptfoo.md](https://github.com/openai/openai-cookbook/blob/86c9517de2b2c0bf14eb8efd5726ea9fc37ffe13/examples/evaluation/moving-from-openai-evals-to-promptfoo.md)
**Source:** openai/openai-cookbook

The blog post provides a guide for verifying the migration from OpenAI Evals to Promptfoo. It emphasizes the importance of conducting two checks: replaying saved evaluations to reproduce grades and running these cases through the live model. Key details include the upcoming shutdown of the OpenAI Evals API on November 30, 2026, and the necessity to establish a new baseline for application requirements.

The process involves coding with Python and Node.js to verify saved and live evaluations, ensuring that migrations do not falsely upsurge passing grades. The article outlines steps for mapping previous evaluations to Promptfoo, maintaining both passing and failing controls in continuous integration, and translating grading rules into Promptfoo assertions. It highlights the significance of careful comparison of results to accurately assess model improvements post-migration.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/86c9517de2b2c0bf14eb8efd5726ea9fc37ffe13/examples/evaluation/promptfoo_migration/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the procedure for checking a Promptfoo migration using fictional shipping requests in `verify.py`. Users are instructed to utilize Python 3.14 and Node.js version 24.15 or later. The process begins with setting up the environment, running unit tests, and verifying saved evaluations without incurring costs. Users can also compare results with a live model by setting the `OPENAI_API_KEY`, allowing the evaluation of requests with `gpt-6-luna`, albeit at a potential monetary cost.

The post emphasizes maintaining data integrity by avoiding private evaluation information and suggests verifying configurations and outputs during testing. It mentions that support for transitioning from OpenAI Evals is provided, but confirmations on maintainer and review dates are pending. Users are advised to retest comparisons after any changes and carefully update expected grades only after careful verification of saved answers.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/0bc03c6be42b97eae413269d631ed543bad094b7/examples/agents_sdk/agent_improvement/README.md)
**Source:** openai/openai-cookbook

The blog post outlines key updates on how to replay agent evaluations using Promptfoo reports and enhance agent performance. Users can inspect saved reports with Python 3.11 or later, utilizing a replay script from the OpenAI Cookbook. It details the process of identifying failed checks and comparing agent performance after modifications. The article emphasizes inspecting results in a new output directory and maintaining privacy of reports. 

Moreover, it introduces a comparison of two prompts with the Agents SDK, requiring an `OPENAI_API_KEY` for accessing `gpt-6.3-astra`. Instructions for running local tests without external dependencies are provided, along with maintenance recommendations for ongoing evaluations. Overall, the post serves as a technical guide for improving agent responses and ensuring continuous development.

---

### [agent_improvement_loop.md](https://github.com/openai/openai-cookbook/blob/0bc03c6be42b97eae413269d631ed543bad094b7/examples/agents_sdk/agent_improvement_loop.md)
**Source:** openai/openai-cookbook

The blog post discusses a method to convert agent feedback into regression tests for enhancing Codex, specifically in handling sales-related queries. It illustrates a process where corrections to prompts can be transformed into tests to prevent inaccurate or broader claims by agents. The example provided involves validating responses based on fictional company records, ensuring that agents correctly cite sources and differentiate between completed audits and ongoing work.

Key steps include setting up a local environment to reproduce failures, creating comparison prompts, and validating responses through a grading system using Python and Node.js tools. The post emphasizes meticulously documenting results and using evidence from failed assertions to refine agent prompts. Lastly, it highlights giving Codex a specific task based on validated discrepancies to improve performance, ensuring thorough testing before application.

---

### [document_and_multimodal_understanding_tips.md](https://github.com/openai/openai-cookbook/blob/c02665e3c7b1c4b3e7e3b902c2d307305e84d6b3/examples/multimodal/document_and_multimodal_understanding_tips.md)
**Source:** openai/openai-cookbook

The blog post introduces enhancements in the Responses API, enabling improved document reading and error checking through specific functionalities. It highlights the importance of accurately reading form fields and checking visual evidence, allowing users to specify settings for various errors encountered, such as misread handwriting or incorrectly associated values. The post provides runnable Python examples to process multiple documents, alongside local testing instructions. Key features include the ability to read handwriting, transcribe headings, verify relationships in images, and perform localized crops for accurate data retrieval. The blog also emphasizes structured outputs and detailed error-checking methods to ensure the fidelity of transcriptions and data accuracy, encouraging users to apply these techniques in document understanding tasks.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c02665e3c7b1c4b3e7e3b902c2d307305e84d6b3/examples/multimodal/document_understanding/README.md)
**Source:** openai/openai-cookbook

The blog post details a vision walkthrough process utilizing the OpenAI Responses API, focusing on checking visual evidence across five documents, including reading values from charts and transcribing headings. It outlines local testing using Python 3.14, guiding users to run unit tests that mock API calls and verify image inputs without needing an API key. For live examples, users must set an environment variable for their API key and access specific capabilities of the `gpt-6.3-astra` model. The script can handle multiple requests and manage temporary resources effectively, with error checks for cleanup failures. Successful runs yield JSON outputs for specified fields, while users are encouraged to inspect source images if checks fail. The sample awaits future maintenance and review.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a0bd6f2c5132420aaa609535cac19bc356091174/examples/audio/speaker_aware_meeting_intelligence/sample/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of audio understanding to generate meeting briefs that accurately capture commitments made during discussions, even when multiple speakers are present. Key features include the ability to run offline using Python 3.14 and utilizing tools like FFmpeg for audio processing. The process involves saving transcripts, generating local brief copies without external updates, and verifying speaker actions through fixed notes and tests. Users can conduct extractions with known promises and create briefs from audio by complying with data privacy regulations. The detailed steps for setting up, running experiments, and reviewing output files are provided, emphasizing the importance of manual review of sensitive data. Lastly, the post notes that the sample script is still in development and subject to further maintenance and testing.

---

### [speaker_aware_meeting_intelligence.md](https://github.com/openai/openai-cookbook/blob/a0bd6f2c5132420aaa609535cac19bc356091174/examples/audio/speaker_aware_meeting_intelligence/speaker_aware_meeting_intelligence.md)
**Source:** openai/openai-cookbook

The blog post discusses a new feature that improves the accuracy of meeting notes by attributing promises to the correct speakers. It employs audio understanding technology to create speaker-labeled transcripts and utilizes structured outputs to generate concise meeting briefs that reference specific conversation turns. This approach helps avoid incorrect action item assignments. The post provides a step-by-step guide, including examples and code snippets for setting up the necessary environment and using the OpenAI Cookbook for Python. Key functionalities include checking the validity of action items against the transcript, ensuring that topics are accurately cited, and emphasizing the importance of validating claims against the audio evidence. The process also includes guidelines for handling sensitive information and retrying brief generation if necessary. Overall, the feature aims to enhance clarity and reliability in meeting documentation.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f1a9224500070304e6a5bd2f3386d6146650701c/examples/partners/temporal_agents_with_knowledge_graphs/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a method for retrieving historical financial data from a knowledge graph, specifically focusing on the company AMD and its EPYC launch. It provides a walkthrough on querying the long-term debt balances reported on two different dates, illustrating why results differ between queries. Users can run the process locally using Python 3.14 and 'uv', first with a local SQLite graph and later via live extraction, which incurs API charges. The post emphasizes the necessity of managing API keys securely and the importance of verifying data consistency between sources and extracted results. Additionally, it includes details on testing and maintaining the codebase, recommending regular checks and reviews after modifications. Key files include excerpts from earnings call transcripts and structured outputs guiding the query process.

---

### [temporal_agents.md](https://github.com/openai/openai-cookbook/blob/f1a9224500070304e6a5bd2f3386d6146650701c/examples/partners/temporal_agents_with_knowledge_graphs/temporal_agents.md)
**Source:** openai/openai-cookbook

The blog post discusses the construction and utilization of a time-aware knowledge graph to answer financial queries regarding corporate earnings. It presents a practical example where users can analyze changes in a company's long-term debt between two quarters, illustrating how data retrieved from earnings calls can vary based on the date of report retrieval. The post outlines the technical requirements, including the use of Python and specific libraries, providing step-by-step commands to implement the example. Key features include the preservation of historical data, management of source citations, and iterative updates to balances as new data becomes available. The authors emphasize the importance of temporal context in data analysis while detailing the process of using an AI model to extract and verify financial information. They also invite collaboration and input from contributors involved in developing the project's framework.

---

### [building_reliable_agents_memory_compaction.md](https://github.com/openai/openai-cookbook/blob/4209f41d57b3521d711f32635d24b47079cc756b/examples/agents_sdk/building_reliable_agents_memory_compaction.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of the OpenAI Agents SDK for reviewing evidence across multiple agent runs, emphasizing memory management and compaction to enhance the efficiency of the review process. Key features include creating reusable review preferences, compacting active sessions using in-memory SQLite, and ensuring that all relevant findings are checked against original documents. The article details procedures for running evidence reviews locally without an API key using Python, managing outputs, and maintaining privacy. Additionally, it outlines the steps for saving preferences and compacting active cases, allowing reviewers to navigate and analyze evidence effectively. Finally, the post emphasizes the importance of verifying changes in documentation and assessing the evidence against initial claims, guiding users on maintaining thorough audit trails throughout the review process.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/4209f41d57b3521d711f32635d24b47079cc756b/examples/agents_sdk/evidence_review/README.md)
**Source:** openai/openai-cookbook

The blog post details the usage of the Agents SDK for reviewing evidence across a compaction checkpoint. It describes two modes of operation: offline and live. In the offline mode, users are guided to set up their environment using Python 3.14 and install required packages to execute commands that process evidence reviews and store results. The live mode requires setting the `OPENAI_API_KEY`, allowing users to interact with the OpenAI API to classify reviewer feedback and review batches of evidence, generating session outputs. The post highlights the need for careful file management and checkpoints to ensure data integrity, as well as troubleshooting instructions for API-related issues. Finally, it mentions that continuous integration is in place for maintaining the system, with the need for further review by a maintainer.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b4309416ac0df30463c945426199eee41fd93703/examples/partners/harness_aware_plugin_evals/README.md)
**Source:** openai/openai-cookbook

The blog post provides a comprehensive guide for evaluating a local employment data plugin. Users can compare five fictional employment and price questions via a resolver, Responses API loop, and Codex plugin, all run locally without querying the Bureau of Labor Statistics. The evaluation process includes installing dependencies with Python 3.14, running tests, and assessing performance through various scenarios.

Key elements include setting up a project key for OpenAI's GPT-6-Luna, executing commands for live evaluations, and maintaining the integrity of original recordings. Users are encouraged to customize the experiment by editing case files and adapting the grading and fixture scripts. Additionally, routine maintenance and CI checks are essential to ensure ongoing functionality. The post serves as both a technical walkthrough and a reference for diagnosing issues in tool calls.

---

### [harness_aware_plugin_evals.md](https://github.com/openai/openai-cookbook/blob/b4309416ac0df30463c945426199eee41fd93703/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals.md)
**Source:** openai/openai-cookbook

The blog post provides detailed guidance on evaluating a plugin across different model harnesses using Bureau of Labor Statistics (BLS) data. Key points include the exploration of two measurement approaches for U.S. employment and the impact of harness software on model requests. It outlines a methodology for testing the model's decision-making sequences against established metrics, employing Python 3.14 and the OpenAI Cookbook. Specific features are tested, such as resolver accuracy, recording tool paths, and plugin configurations, underlining the importance of aligning fetched data with anticipated outcomes. The post emphasizes the significance of proper guidance rules for ambiguous queries and reporting discrepancies in model responses. Contributors include members from OpenAI and deepsense.ai, who developed the BLS data connector. This work aims to refine plugin functionality and establish effective evaluation methods.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b4309416ac0df30463c945426199eee41fd93703/examples/partners/harness_aware_plugin_evals/marketplace/plugins/bls/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the introduction of the BLS evaluation plugin, which sets up a local fixture within a temporary Codex home. This plugin provides a private standard input/output configuration for two read-only tools, ensuring that all observations generated are fictional. For further details on usage, the post references specific evaluation instructions.

---

### [Build_iterative_repair_loops_with_Codex.md](https://github.com/openai/openai-cookbook/blob/2831bbb3e074d60c0fa9d10d0c49d7ce0982f1e5/examples/codex/Build_iterative_repair_loops_with_Codex.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of iterative repair loops using Codex, highlighting how a model can be updated effectively by addressing existing errors in documentation examples. 

Key features include:

1. **Iterative Edits**: Codex inspects Python code examples and suggests specific edits for corrections, such as updating model names and request bodies, while tracking changes through multiple passes until all issues are resolved.
   
2. **Testing Framework**: Users can run offline tests with fixed review decisions using provided scripts, validating outputs against expected results.

3. **Error Handling**: Each run examines one issue at a time, allowing for clear identification and rejection of repeated edits, maintained within a three-pass limit.

4. **Documentation and Tracking**: The process is documented, and outputs are recorded for each pass, facilitating future reviews and reproducing potential failures.

Overall, these features enhance the precision of coding practices by ensuring outdated examples are reliably updated.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/2831bbb3e074d60c0fa9d10d0c49d7ce0982f1e5/examples/codex/iterative_repair/README.md)
**Source:** openai/openai-cookbook

The blog post discusses using Codex to repair outdated Python examples in a non-interactive mode. It outlines the testing procedure using Python 3.14 without requiring an API key or Jupyter installation, emphasizing the importance of maintaining existing input fixtures. Users are instructed to run a command with the Codex CLI to send public example code and local check results to Codex, noting that this incurs API charges. Progress is tracked through multiple passes until all examples are corrected. The article also highlights steps to resolve issues such as missing answers or fixture changes, as well as best practices for managing output directories. It concludes with a call for a maintainer and the necessity to repeat tests with any modifications to the CLI, model, or examples.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/ca04f812ce06b4eb9cd852ee5118169b7ee90850/examples/agents_sdk/migrate-from-claude-agent-sdk/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the migration process from the Claude Agent SDK to the OpenAI Agents SDK, using a travel assistant example that evaluates flight recommendations. Key announcements include verification of tool calls and decisions without requiring real airline data. Users can run policy checks locally and utilize Python 3.14 for testing, ensuring decisions align with predefined criteria. The migration entails porting business logic and making adjustments for agent functionality, including approval mechanisms for actions requiring human intervention. Testing the migration is critical; it includes automated checks and validation of the recommendational integrity. The post emphasizes that any new SDK deployment should meticulously manage credentials and operational parameters to maintain security and efficiency during the transition. Overall, it provides a comprehensive framework for developers transitioning their applications between these SDKs, underscoring the importance of thorough testing and policy adherence.

---

### [code_modernization.md](https://github.com/openai/openai-cookbook/blob/d20daad4a5749f2f6e1da8666d21707997da5616/examples/codex/code_modernization.md)
**Source:** openai/openai-cookbook

The blog post discusses using Codex to modernize codebases, specifically for diagnosing discrepancies in reporting jobs and migrating COBOL repositories. It introduces a method where a "parity check" is employed to compare the results of legacy and new implementations. The walkthrough includes executable Python code that simulates discrepancies, prompts Codex to identify rounding rules, and teaches how to verify results independently. Additionally, a structured approach for pilot projects is proposed, covering five phases: selecting a flow, tracing current behavior, defining contracts and tests, implementing and comparing results, and reusing proven methods. Essential tools and examples related to COBOL migration are provided, emphasizing careful planning and testing to ensure accuracy in modernization without risks to production systems.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/d20daad4a5749f2f6e1da8666d21707997da5616/examples/codex/reporting_parity/README.md)
**Source:** openai/openai-cookbook

The blog post details a runnable exercise for modernizing codebases using Codex, specifically focusing on reporting migration. It introduces a Python script, `report.py`, that facilitates offline checks without requiring external dependencies. Users can execute the script and observe it intentionally fail by highlighting differences in report formats for account amounts.

Key features include:

- Comparison of identifiers and formatted decimal strings with rounding policies.
- Diagnostic options with a live prompt via the Codex CLI.
- Instructions for running tests, linting, and maintaining the example, emphasizing the importance of adhering to legacy reporting conventions.

The post encourages users to diagnose mismatches in reports while ensuring consistent references across tests and updates.

---

### [audio_understanding_diarization.md](https://github.com/openai/openai-cookbook/blob/76cb7ff9cddcacdec9ddc2c3745cdd4d68245eb2/examples/audio/diarization/audio_understanding_diarization.md)
**Source:** openai/openai-cookbook

The blog post discusses improvements in speaker diarization using the OpenAI Responses API for audio understanding. Key features include the ability to draft transcripts, replay uncertain passages, and evaluate words and speaker assignments separately. Users can analyze results offline using Python 3.14 and auxiliary tools. It emphasizes the importance of consistent speaker labeling and provides a detailed process for submitting audio for review, evaluating drafts against human references, and computing word error rates (WER) and diarization error rates (DER). The post presents sample recordings and transcripts to illustrate the model's performance, noting specific scores and improvements to the transcripts upon review. Both the initial and final transcripts are compared to highlight changes and accuracy in speaker attribution and dialogue. Overall, the enhancements in the diarization model contribute to improved transcription quality in complex audio scenarios.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/76cb7ff9cddcacdec9ddc2c3745cdd4d68245eb2/examples/audio/diarization/sample/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a new audio understanding diarization sample, enabling users to analyze recordings via a model that generates transcripts and speaker labels with timestamps. Key features include handling audio through a small Python application, using a review loop defined in `diarize.py`, and allowing optional acoustic tools for improving the accuracy of the transcription process. It discusses the evaluation of generated transcripts against reference data for metrics such as Word Error Rate (WER) and Diarization Error Rate (DER).

Users can start with an offline evaluator without API credentials, run local demonstrations, and implement various command-line instructions for different tasks, including handling longer audio recordings efficiently. The post emphasizes maintaining privacy for audio data and provides details for setup, including necessary tools like FFmpeg and dependencies. Finally, it highlights adjustments for leveraging the diarization application in custom implementations.

---

### [VALIDATION.md](https://github.com/openai/openai-cookbook/blob/76cb7ff9cddcacdec9ddc2c3745cdd4d68245eb2/examples/audio/diarization/sample/VALIDATION.md)
**Source:** openai/openai-cookbook

The blog post outlines the results of a validation run for an application on macOS ARM64 with Python 3.12.13, focusing on previous harness and dependency versions. Key findings include the successful execution of seven offline integration tests and a fresh API run on a 16-second AMI IS1009a audio clip, which processed several model calls and produced accurate audio delivery. Notable features such as Silero VAD, ECAPA speaker comparison, and bounded wav2vec2 CTC alignment were validated, alongside source checks and evaluator checks that demonstrated strong performance across various metrics. The post highlighted that tests for Python 3.11, Linux, and Windows were not conducted in this session. It concluded with a note that while improvements were made in word error rate (WER) and distinction error rate (DER), these runs should not be regarded as general accuracy benchmarks for the package.

---

### [per_run_spending_controller_responses_api.md](https://github.com/openai/openai-cookbook/blob/cfdac40b45fd1525137066580368be8ab92ad65c/articles/per_run_spending_controller_responses_api.md)
**Source:** openai/openai-cookbook

The blog post introduces a per-run spending controller using the Responses API, designed to manage budget limits for generating replies in customer support scenarios. It emphasizes reserving the maximum estimated cost before each request, illustrated with a fictional example where an agent has a budget of $0.02. The controller blocks further requests if they exceed the budget, helping to prevent unexpected costs. Additionally, it explains how to estimate the cost of API requests based on input and output tokens, using specific token pricing. The post outlines the importance of checking budgets before each request and tracking spending using a `RunBudget` class. While highlighting the need for a durable shared store for concurrent processes, it also notes limitations like the impact of model changes and non-default pricing tiers. For broader budget control, it encourages the use of project spending limits and reviewing daily spending with the Costs API.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/cfdac40b45fd1525137066580368be8ab92ad65c/examples/responses/run_budget/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of a support ticket system using a budget for model tokens, which is facilitated through a script (controller.py). It allows users to draft a support response for a fictional order, estimating costs and blocking additional attempts once a budget is reached. The process can be run locally with Python 3.14, utilizing specific commands for both offline and live requests. 

Key features include the ability to reserve a budget, check API pricing, and handle token charges based on usage. The blog outlines how to test and lint the code, suggesting ongoing maintenance for the sample. Additionally, it notes the importance of confirming rates and adjusting script parameters according to pricing changes.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/7e0d584eceabc4e5de4835aea0ed5615faddb15f/examples/agent_optimization/README.md)
**Source:** openai/openai-cookbook

The blog post outlines methods for optimizing customer support agents through a comparative analysis of different agent models. Key features include:

1. **Replay of Measurements**: Utilizing Python 3.14 and the OpenAI Python SDK, the post details commands to replay previous measurements without requiring an API key, analyzing ticket data and generating cost estimates.

2. **Live Experiment**: Instructions are provided for running a live experiment using 'gpt-6.3-astra' and 'gpt-6-luna' models. This phase involves sending simulated requests and reviewing outputs, with a focus on cost management and the importance of keeping generated files secure.

3. **Maintenance Reminder**: The candidates for the models require ongoing maintenance and review, emphasizing the need for updates to align with changes in models, policies, or pricing.

This post serves as a guide for leveraging AI models in customer support optimization while ensuring cost-effectiveness and accuracy.

---

### [optimizing_agents_for_cost_and_quality.md](https://github.com/openai/openai-cookbook/blob/7e0d584eceabc4e5de4835aea0ed5615faddb15f/examples/agent_optimization/optimizing_agents_for_cost_and_quality.md)
**Source:** openai/openai-cookbook

The blog post discusses a method for evaluating agent optimization on support tickets by measuring cost and quality with various configurations. It outlines a systematic approach using Python 3.14 and the `uv` tool to compare three configurations: Full, Compact, and Routed models. The Routed model showed significant cost reduction, about half that of the Full model while maintaining acceptable performance.

Key steps involve running a measured experiment using pre-defined tickets, keeping the answer key separate to validate actions without revealing sensitive information, and ensuring one input change at a time. Additionally, caching strategies and real-time model comparisons are emphasized to enhance accuracy and efficiency. The blog provides practical coding instructions for setup and execution, promoting iterative testing before deploying changes to production systems.

---

### [session_memory.md](https://github.com/openai/openai-cookbook/blob/25d00ba3a6fe28d2c0fb255c0f27bed236a109e5/examples/agents_sdk/session_memory.md)
**Source:** openai/openai-cookbook

The blog post introduces new functionalities in the Agents SDK for managing short-term memory in customer interactions. It highlights two strategies—**Trimming** and **Summarizing**—for preparing model requests based on session history. Trimming sends recent exchanges, while Summarizing creates a concise record of past interactions to improve the agent's recall capabilities. The guide includes instructions for setting up a test environment using Git, uv, and Python, followed by examples of how to implement each strategy in practice.

Key findings reveal that Summarizing retains essential details, allowing the agent to answer queries more accurately, while Trimming may result in lost context. The post emphasizes choosing the appropriate method based on specific workload needs and suggests methods for error handling and session management. Overall, it provides a comprehensive look at enhancing customer support operations with improved contextual awareness.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/25d00ba3a6fe28d2c0fb255c0f27bed236a109e5/examples/agents_sdk/session_memory/README.md)
**Source:** openai/openai-cookbook

The blog post discusses two methods for managing session memory using the Python Agents SDK: trimming and summarizing. Trimming removes an older error code, while summarizing retains the code but allows a new message to correct a light color. It provides a guide on running without an API key and includes commands for setting up the environment and testing. The demo compares responses from the `gpt-6.1-terra` model, highlighting the differences in output between the two memory management strategies. Additionally, users are advised to perform offline tests and checks using the `ruff` tool for code quality. Currently, the example supports only Python, with no TypeScript support available. Future review of the SDK is planned for January 22, 2027, or sooner if changes arise.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/cc950763d40ac497f02cfb602edfcc4a802caf23/examples/partners/macro_evals_for_agentic_systems/README.md)
**Source:** openai/openai-cookbook

The blog post discusses a macro evaluation framework for synthetic order traces involving agent performance. Key announcements include the ability to identify repeated handoffs across 992 traces, with 539 orders failing at least one check, and the categorization of 273 distinct handoff signatures. Users can run evaluations locally using Python 3.14, execute tests, and compare live embeddings by making API requests—though this incurs costs for any failed batches. The post emphasizes the need for maintenance, requiring an agreed maintainer and review date before implementation. Additionally, there are instructions to ensure the integrity of the data used, along with links to further resources like the evaluation guide and original notebook for historic visualizations. Overall, the post provides comprehensive guidelines for evaluating synthetic agent systems while highlighting the importance of quality control and systematic review.

---

### [macro_evals_for_agentic_systems.md](https://github.com/openai/openai-cookbook/blob/cc950763d40ac497f02cfb602edfcc4a802caf23/examples/partners/macro_evals_for_agentic_systems/macro_evals_for_agentic_systems.md)
**Source:** openai/openai-cookbook

The blog post discusses a methodology for identifying recurring handoff patterns in agent traces of electric vehicle order processing. Notably, a specific handoff from a buildability agent to an escalation agent was present in both failed and successful orders, prompting an analysis of decision-making around these handoffs. The evaluation involves grouping simulation runs, analyzing handoff patterns, and comparing induced errors using tools from the OpenAI Cookbook. The post provides steps to reproduce the analysis, including data preparation, clustering methodology, and evaluating patterns based on failure rates. Additional advanced techniques, such as leveraging OpenAI’s text embeddings for enhanced analysis, are also outlined. The project, a collaboration between OpenAI and Slalom, emphasizes the importance of careful examination of handoff decisions to improve operational efficacy in agent-based systems.

---

### [transparent-image-assets-for-campaigns-and-presentations.md](https://github.com/openai/openai-cookbook/blob/d1dd87edf55425141b24e1c8ab5150a7a87d97c3/examples/multimodal/transparent-image-assets-for-campaigns-and-presentations.md)
**Source:** openai/openai-cookbook

The blog post discusses the generation and validation of transparent PNG assets for various applications, emphasizing the importance of background checks to avoid visual discrepancies. It highlights the use of the GPT Image 2.6 Flare API to create assets, requiring Python 3.14 and specific commands to set up a local review page. Key features include generating examples for product campaigns, verifying chart data integrity, inspecting design templates, and placing prints on garments. Users are guided on how to execute commands for asset generation and encouraged to check fine details, such as pixel transparency and visual elements against different backgrounds. The article stresses that careful validation is crucial prior to utilizing graphics in marketing and presentation contexts, ensuring optimal visual quality across platforms.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/d1dd87edf55425141b24e1c8ab5150a7a87d97c3/examples/multimodal/transparent_assets/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a process for comparing transparent PNG images on light and dark backgrounds, utilizing a local review page setup for twelve transparent assets. Key features include the integration of Python 3.14 and the uv framework to facilitate image rendering and analysis of PNG structures. Users are guided to generate images using an Image API, providing instructions on setting up an API key and executing commands to create and verify new PNG files. The process emphasizes testing and maintaining the sample with commands for running tests on the bundled CLI, handling corrupt images, and ensuring proper maintenance for future reviews. The post underscores the importance of validating outputs and image placements before sharing results.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/008d78a24554eb8249d21ce6236ef232de4f77c7/examples/decisions/product_content_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API for reviewing listings and campaigns, providing a guide for comparing submitted images with a fictional retailer's catalog. Users can execute nine offline test cases using Python 3.14, with specific commands to set up and run a local instance. The API facilitates various actions, such as editor reviews and mismatch inspections, guiding users on the next steps based on case outcomes.

For live calls against the API, users must set their OpenAI credentials and ensure correct file integrity before executing requests, which results in paid API interactions without creating remote files. Users are encouraged to compare results from offline tests with live interactions. Additionally, the post highlights the importance of testing and linting features to maintain code quality. Overall, the Decisions API aims to streamline image content review processes while ensuring clarity in operational steps.

---

### [product_content_review.md](https://github.com/openai/openai-cookbook/blob/008d78a24554eb8249d21ce6236ef232de4f77c7/examples/decisions/product_content_review/product_content_review.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API, designed to help retailers identify and correct product listing and campaign asset discrepancies through targeted questioning. By employing a two-question approach for each image—focusing on aspects like color and details—retailers can better assess submissions against established criteria. The API separates the approved reference images from submissions to enhance evaluation accuracy. A walkthrough demonstrates how to prepare and execute checks on product images and campaign requirements with practical coding instructions. It highlights the importance of assessing both visual accuracy and required disclosures to minimize errors. The script also facilitates offline testing and suggests necessary actions based on submission evaluations, emphasizing preventive measures against publication mistakes. Users can access live data and compare outcomes with offline results to refine their review processes.

---

### [iterating-development-workflows-with-codex.md](https://github.com/openai/openai-cookbook/blob/a4c3c4697537f1640e84d48a6394825df6cb6577/examples/codex/iterating-development-workflows-with-codex.md)
**Source:** openai/openai-cookbook

The blog post discusses optimizing development workflows using Codex for building a to-do list application. It emphasizes the importance of structured project phases, each represented by dedicated files that outline plans and logs. Key features include the ability to check Codex proposals against project requirements before generating files, ensuring that only approved plans are executed. The workflow encourages iterative planning, separating standing instructions from specific phase plans, and maintaining clarity in project outcomes, constraints, and reusable prompts. The post also introduces templates for organizing project goals and prompts, guidelines for phase-specific context documentation, and strategies for decision tracking and implementation verification. Overall, it highlights a systematic approach to using Codex for robust application development while minimizing errors and enhancing collaboration.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a4c3c4697537f1640e84d48a6394825df6cb6577/examples/codex/workflow_review/README.md)
**Source:** openai/openai-cookbook

The blog post details the workflow for reviewing a Codex development plan before writing files. It introduces a four-phase to-do list app model for testing purposes, emphasizing the need to check the planning example prior to execution. Users are guided to start offline by running a specific Python command, which identifies omissions in proposals. A live correction process using the Codex CLI is also outlined, requiring a signed-in account and proper setup for model execution. After testing the proposed changes, users must verify their modifications through unit tests and linting commands to ensure code quality. The post concludes by highlighting the ongoing need for maintenance and review of the Python candidate.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/cb1a62f97b037bd2a4e2047aa975060595c70e46/examples/multimodal/floorplan/README.md)
**Source:** openai/openai-cookbook

The blog post details instructions for checking desk placements against a floor plan using OpenAI's vision guide and structured outputs. Users can run a local analysis of desk arrangements with Python 3.14 and the `uv` tool, executing specific commands to confirm compliance with specified coordinates and layout rules. The post emphasizes the distinction between reading and placement errors, highlighting the significance of coordinates and expected output codes indicating the success or failure of checks. Additionally, offline checks are provided to ensure scoring rule compliance and verify image integrity. Overall, this exercise serves as a practical application of spatial reasoning in design layouts, although it does not cover all building regulations.

---

### [grounded_spatial_reasoning_layouts.md](https://github.com/openai/openai-cookbook/blob/cb1a62f97b037bd2a4e2047aa975060595c70e46/examples/multimodal/grounded_spatial_reasoning_layouts.md)
**Source:** openai/openai-cookbook

The blog post discusses applying vision inputs for evaluating floor plans, specifically using an office layout example. Key features include defining rules for desk placement within a room labeled "Study" and using Structured Outputs to assess model performance. The post outlines a Python script that checks for compliance with physical layout requirements, revealing potential errors such as overlaps or incorrect dimensions. 

Updates from an earlier GPT-5.5 experiment illustrate improvements in checking room assignments, geometry, and grounding in layout proposals by separating tasks for better accuracy. Further explorations expanded the model's capability in planning with various configurations, enhancing its ability to follow a set brief while troubleshooting assignment issues. Ultimately, it emphasizes the importance of thorough evaluation through separate tracking of reading errors and layout collisions for optimal results.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/5dab56c4ba70f1a9d4bd487bd2fdd5e6e7dcb635/examples/agents_sdk/security_scanners/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a comprehensive guide for comparing security scanner findings, specifically Bandit and Ruff, on Python files from the OWASP crAPI project. Users are instructed to run various commands in macOS or Linux with Python 3.14, including installing dependencies and executing tests to identify security alerts. The process begins by scanning the files to assess results based on defined expectations. A paid review option is also detailed, which utilizes OpenAI’s GPT-6 Luna and requires an API key. Users are advised to inspect observed discrepancies and maintain the example by regularly updating and reviewing findings, including confirming maintainers and adjusting hashes or rules as necessary. The overall goal is to ensure accurate analysis and adherence to security standards when using external code.

---

### [security_scanners_with_agents_sdk.md](https://github.com/openai/openai-cookbook/blob/5dab56c4ba70f1a9d4bd487bd2fdd5e6e7dcb635/examples/agents_sdk/security_scanners_with_agents_sdk.md)
**Source:** openai/openai-cookbook

The blog post discusses utilizing the OpenAI Agents SDK to analyze security findings from two scanners, Bandit and Ruff, which flagged 12 alerts across three Python files. It illustrates how to effectively review code by leveraging the SDK to compare scanner results with generated readings. The recommended workflow includes running both scanners offline, checking the source files, and using the SDK to have agents analyze specific expressions, ensuring all alerts are tracked and properly categorized. The post also emphasizes the importance of distinguishing between different alert statuses, such as "scanner_only" and "corroborated," to determine which findings require human review. The accompanying GitHub repository links provide additional resources for implementing the processes discussed. Overall, the article serves as a practical guide for developers looking to integrate automated security reviews into their coding practices.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/8d06a87b1c4c47d11d58e2d11691938d39f6a261/examples/codex/goals/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a procedure for assessing a Codex goal against a checkout benchmark, emphasizing the use of Goal mode to determine the optimal worker count that maintains checkout latency while passing correctness tests. Users can prepare the exercise offline with Python 3.14 and run tests without a running checkout service. The post provides step-by-step instructions for executing the goal in Codex, including starting the Codex CLI and submitting commands to obtain performance metrics based on different worker counts. Additionally, it details how to verify results against expected outcomes using a checker script. The blog concludes by mentioning that this Python-only exercise is in review and highlights the importance of maintenance and updates linked to Codex's Goal mode and model behavior.

---

### [using_goals_in_codex.md](https://github.com/openai/openai-cookbook/blob/8d06a87b1c4c47d11d58e2d11691938d39f6a261/examples/codex/using_goals_in_codex.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of "Goals" in Codex, demonstrating how to efficiently optimize a checkout process by setting specific benchmarks for performance and correctness. The process starts by defining a goal to reduce p95 latency below 120 ms while passing correctness tests, using Codex to choose configurations and verify results. A step-by-step walkthrough is provided, which includes using the Codex CLI to define goals, generating synthetic benchmarks, and verifying outcomes with a Python script. It emphasizes the interactive nature of Codex, allowing users to refine their goals and constraints throughout the process. Additionally, the post introduces strategies for applying this method to research tasks, ensuring clear documentation of results even when some evidence is missing, enhancing reproducibility in exploratory work. The examples include links for further exploration in practical applications.

---

### [completions_usage_api.md](https://github.com/openai/openai-cookbook/blob/d0fefec669ceb6a63d65515e9887f65193f009bd/examples/completions_usage_api.md)
**Source:** openai/openai-cookbook

The blog post details the use of the Admin API for monitoring project usage and costs, highlighting key commands to analyze changes in token usage and expenses over two complete UTC days. It provides a Python example script that retrieves and reports on completions usage and costs, separating the data for clear dashboard integration. Users can inspect daily totals and analyze requests grouped by model. The guide emphasizes the importance of reading all pages of data, verifying live requests with an Admin API key, and building a dashboard that updates only after successful queries to avoid inaccurate reporting. Additionally, it advises on aggregating costs and displaying request shares to reflect model performance.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/d0fefec669ceb6a63d65515e9887f65193f009bd/examples/completions_usage_api/README.md)
**Source:** openai/openai-cookbook

The blog post details the usage of the completions API and project cost reporting over the past two complete UTC days using the OpenAI Admin API. Key highlights include:

1. **Offline Reporting**: Users can run a local script to generate a report without credentials by utilizing the `uv` tool with Python 3.14, which runs sample commands to showcase usage and costs.

2. **API Pagination Check**: A method is provided for validating pagination in API responses using a local environment, emphasizing the importance of safeguarding sensitive keys.

3. **Reading Project Data**: Users can replace synthetic filters with a specific `PROJECT_ID` to view actual project usage and cost details securely.

4. **Testing and Maintenance**: Suggestions for running offline tests and code linting are provided, indicating the need for ongoing maintenance of the sample reporting script.

Overall, the post reinforces best practices for securely handling API data and costs while providing technical guidance for users.

---

### [harness_aware_plugin_evals.ipynb](https://github.com/openai/openai-cookbook/blob/224faa1313cfcb5da7e824607428790419af6921/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses the importance of harness-aware evaluation for plugins used in machine learning models. It highlights that a plugin may perform well in isolation but fail within a product due to the surrounding harness impacting its performance. The article outlines three evaluation approaches with varying fidelity and cost: direct tool tests (lowest cost and fidelity), a standalone function-calling loop (moderate cost and fidelity), and product harness tests (highest fidelity). Each method has specific requirements and strengths, emphasizing the necessity of comprehensive evaluation methods that account for real-world interactions. A practical example utilizing the Bureau of Labor Statistics (BLS) data illustrates how plugins can facilitate complex queries, alongside an examination of evaluation failures. The setup requires certain technical dependencies and provides a structured dataset to assess plugin performance. Overall, the piece underscores the importance of testing plugins in realistic conditions to ensure effective deployments.

---

### [sandboxed_code_migration_agent.ipynb](https://github.com/openai/openai-cookbook/blob/4ff97a1fabd7cf0e7400646bfc2421ce3106b0d5/examples/agents_sdk/sandboxed-code-migration/sandboxed_code_migration_agent.ipynb)
**Source:** openai/openai-cookbook

The blog post outlines a systematic approach to modernizing legacy codebases using Sandbox Agents, leveraging the Agents SDK. It emphasizes the need for incremental migration to avoid complex and risky merges by dividing the process into manageable tasks. Key features include:

- The agent harness operates outside the sandbox, ensuring a secure execution environment that handles commands and file edits.
- Each modernization task is segmented into smaller repo shards, allowing for individual testing, auditing, and validation.
- The migration focuses on converting OpenAI client usage from Chat Completions to the Responses API, with Docker employed for local sandbox execution.
- The architecture ensures that sensitive operations and tools remain contained within the host process, safeguarding credentials and policy management.

By the end of the guide, users will understand how to set up and execute migration campaigns, validate outputs, and easily switch between different sandbox providers.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f2793a7d07ed3c49f151bf748e7f002396788cd9/examples/voice_solutions/realtime_translation_guide/twilio-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post presents a server-side demo for real-time translation of two-person phone calls using Twilio Media Streams and `gpt-realtime-translate`. Callers dial a Twilio number and specify their desired language, with the server facilitating a translation session in both directions. The process involves converting audio formats for translation and managing live calls without needing hardware or public telephone numbers for testing.

Key setup steps include installing Node.js dependencies, configuring environment variables for API keys, and establishing a public HTTPS/WSS URL for Twilio interaction. The demo emphasizes the need for Twilio to reach the server for specific endpoints, and it outlines potential limitations regarding audio playback. Overall, it provides a comprehensive walkthrough for implementing and testing real-time translation for voice calls.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/76c7c73ad32feca59bc715c042535ef1f8f40632/examples/voice_solutions/realtime_translation_guide/livekit-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post announces a demo for a LiveKit video room featuring OpenAI's realtime translation capabilities using Next.js 16. The setup requires Node.js 24 and utilizes pnpm for package management. Users must create a `.env` file with required credentials for LiveKit and OpenAI integration. The demo allows users to connect via a local URL, where one participant speaks in English and the other receives live Spanish translations in captions and audio. Troubleshooting steps are provided if there are connection issues. Additionally, a validation step is included to run tests and build the application. Key features consist of browser-to-browser media handling, OpenAI translation integration, and options for noise reduction and transcription.

---

### [SECURITY.md](https://github.com/openai/openai-cookbook/blob/91660c2ea99949e903d4d350c833fad204bd389b/SECURITY.md)
**Source:** openai/openai-cookbook

The blog post outlines guidelines for reporting vulnerabilities in the OpenAI Cookbook. Users are encouraged to report issues privately on GitHub, providing detailed information including file paths, URLs, reproduction steps, and an assessment of potential impacts. The post emphasizes the importance of excluding sensitive data from reports and referencing the original source for archived recipes.

Key points include what types of security problems to report, such as exposure of API keys or unauthorized access through documents, and best practices for writing secure examples. Recommendations include treating user inputs as untrusted, avoiding credential exposure, and limiting permissions for workflows that process user contributions. For issues related to OpenAI products or services, users are directed to follow OpenAI’s coordinated vulnerability disclosure policy.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/3f823d0233453e2f0e9189c140c62a262ee4faad/examples/csv_insights_skill/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a procedure for testing a CSV skill using a hosted shell environment. Users can run a bundled script on three synthetic orders to validate results in a hosted container. The process begins locally in the `examples/csv_insights_skill` directory, installing necessary packages and executing commands to generate outputs such as a report and a histogram from an example CSV file.

For hosted testing, users must configure the `OPENAI_API_KEY` and run a live check command, which incurs charges but verifies the output and ensures cleanup of resources. The blog also details offline testing commands to simulate API interactions and includes tasks for code validation with the `ruff` tool.

To explore further, the post references relevant documentation for skills and API usage.

---

### [SKILL.md](https://github.com/openai/openai-cookbook/blob/3f823d0233453e2f0e9189c140c62a262ee4faad/examples/csv_insights_skill/SKILL.md)
**Source:** openai/openai-cookbook

The blog post introduces the "csv-insights" skill, designed to summarize CSV files by calculating basic statistics and generating reports. Users are instructed to run the script within the relevant directory, with a requirement for the Pandas library, which will prompt for installation if missing. To analyze data, users can execute a command with specified input and output directories. After running the script, the generated report, located in `output/report.md`, will include row and column counts, counts of missing values, and a numeric summary. A histogram will be produced as `output/histogram.txt` if there is at least one numeric column with observations.

---

### [skills_in_api.md](https://github.com/openai/openai-cookbook/blob/3f823d0233453e2f0e9189c140c62a262ee4faad/examples/skills_in_api.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of a CSV analysis skill utilizing a hosted shell to automate tasks such as counting missing values and summarizing numeric columns. It emphasizes the structure of a skill, which includes a directory of necessary instructions and files, specifically highlighting the use of `SKILL.md` for documentation. The example provided features three essential files organized under a main folder, which facilitate running a Python script to process data from a CSV file.

Key features include establishing expected results, applying version control during skill creation, and ensuring containerization for script execution. Best practices are also outlined, suggesting a design that dictates clear input and output paths, along with robust error handling. The operational flow includes verifying outputs, with guidelines for project cleanup to ensure resource management.

---

### [context_personalization.md](https://github.com/openai/openai-cookbook/blob/563ea1c76a0f63c46ff63273b948eef8904bfba7/examples/agents_sdk/context_personalization.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of the OpenAI Agents SDK for personalized travel planning, allowing agents to remember traveler preferences like meal choices and seating. Users can follow a workflow where they install dependencies, test functionalities, and run a live agent using Python. The system emphasizes the importance of distinguishing between trip-specific choices and permanent user preferences, allowing for flexibility in managing these selections. Key features include allowing updates to preferences, confirming choices to remember, and providing a mechanism for users to clear or modify their saved data. Additionally, the post underlines the necessity of user consent for saving preferences and ensuring data privacy. The demo code provided illustrates these functionalities, while testing ensures the accuracy and reliability of the system's outputs.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/563ea1c76a0f63c46ff63273b948eef8904bfba7/examples/agents_sdk/context_personalization/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of the OpenAI Agents SDK for creating a travel concierge service. It outlines the ability to manage travel preferences, such as meal choices and seat selections across three trips, while also providing options to override and clear these preferences. Instructions are given for running the service locally using Python 3.14, along with specific commands to test and demo the application. The local demo interacts with the `gpt-6.1-terra` model, generating responses based on synthetic travel requests but incurs API charges with live execution. Additionally, it mentions upcoming maintenance and future review plans for the SDK, highlighting a lack of TypeScript support and the need for an owner assignment. The next potential review date is set for January 22, 2027.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/3fb77847e1f00d8522515e61fa9f1ffc40c7bfd8/examples/gpt-5/personalities/README.md)
**Source:** openai/openai-cookbook

The blog post outlines how to compare four distinct prompt personalities using OpenAI's API. It emphasizes using a prompt engineering guide for style instruction design and running a script (`compare.py`) with a fictional travel question to observe different responses. Users can preview results offline without API access by executing specific Python commands, which download necessary packages and print input and results without making API requests. For live testing, users need to set up their API key and can send requests to compare responses across personalities labeled as professional, efficient, fact-based, and exploratory. The post also provides instructions for maintaining sample code integrity through tests and lint checks, emphasizing caution regarding potential charges from live runs.

---

### [prompt_personalities.md](https://github.com/openai/openai-cookbook/blob/3fb77847e1f00d8522515e61fa9f1ffc40c7bfd8/examples/gpt-5/prompt_personalities.md)
**Source:** openai/openai-cookbook

The blog post discusses a practical exercise using OpenAI's Responses API to explore how varying instructions can shape an agent's personality in delivering the same factual answer. Using a fictional reimbursement scenario, the exercise compares four distinct response styles: Professional, Efficient, Fact-based, and Exploratory. Each style emphasizes different elements of communication, such as formality, brevity, or clarity in separating known facts from uncertainties. The post includes a Python script for testing variations and highlights the importance of tracking factual correctness alongside stylistic preferences. Users are encouraged to tailor responses based on the intended audience and the context of inquiries.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/eea5a575e53ae737cb02f856fd74b718427be906/examples/codex/prompting/README.md)
**Source:** openai/openai-cookbook

The blog post contrasts two methods for editing code using the Responses API: `apply_patch` and `insert_button`. With `apply_patch`, the model selects the file and proposes a diff, while `insert_button` allows the application to determine where to insert a JSX line. The post provides command line instructions for previewing, testing, and conducting a live comparison of the two tools using Python 3.14 and the `openai` library. It emphasizes that no project files need to be modified, and the script compares outputs with expected results to ensure correctness. Additionally, the post notes that this Python-only example is pending review and highlights the importance of validating edits after any changes to the model or SDK. For further guidance, links to a walkthrough and the Apply Patch guide are provided.

---

### [codex_prompting_guide.md](https://github.com/openai/openai-cookbook/blob/eea5a575e53ae737cb02f856fd74b718427be906/examples/gpt-5/codex_prompting_guide.md)
**Source:** openai/openai-cookbook

The blog post presents a comprehensive "Codex Prompting Guide" aimed at developers using the Responses API to build coding agents. Key announcements include a recommended starter prompt for tasks, emphasizing structured instructions that clearly outline expected behavior. The guide offers a detailed example of implementing a "Cancel" button, delineating how to leverage Codex for precise edits while running necessary checks through the API.

The document also discusses features such as using the `apply_patch` tool for file operations and the importance of specifying conventions in an `AGENTS.md` file. Additionally, it highlights troubleshooting strategies for common issues, including how to manage tool responses and improving prompt effectiveness by methodically testing agents through adaptive learning procedures. The overall focus is on enhancing agent accuracy and efficiency in coding scenarios.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/36873e6873d887cd393c6916cc3d3519cbb21850/examples/audio/transcription_migration/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a comparison of four transcription workflows using OpenAI's APIs for audio processing. It provides a comprehensive guide for running both public and paid tests, allowing users to evaluate the transcription capabilities of the Audio and Realtime APIs. 

Key features include simulated API interactions without actual calls and the ability to detect languages, check partial updates, and analyze text output. Users are instructed to utilize Python 3.14 and the `openai[realtime]==3.75.0` package, and it notes the importance of maintaining secure WebSocket connections and handling API keys responsibly. 

The post emphasizes the need for careful monitoring of outputs, including spelling and punctuation differences, and mentions that the project is currently seeking a maintainer for ongoing support.

---

### [migrating_from_whisper_to_gpt_transcribe.md](https://github.com/openai/openai-cookbook/blob/36873e6873d887cd393c6916cc3d3519cbb21850/examples/migrating_from_whisper_to_gpt_transcribe.md)
**Source:** openai/openai-cookbook

The blog post details the migration from OpenAI's Whisper model to the new models, GPT-Transcribe and GPT-Live-Transcribe, effective by February 26, 2027. It outlines four primary pathways for migration based on application needs, including options for handling finished recordings and real-time audio transcriptions.

Key features include:
- **gpt-transcribe** for recorded audio with options for both uploaded files and incremental processing.
- **gpt-live-transcribe** for live captioning applications, requiring a specific configuration for audio input.
Furthermore, it advises developers to check for critical dependencies like word timestamps and provides a Python example for implementation. Finally, users are encouraged to verify results against human transcripts prior to full production integration to ensure accuracy and reliability.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/39d386432bd553cc15673e5229b8192f9608f05d/examples/evals/imagegen_evals/README.md)
**Source:** openai/openai-cookbook

The blog post details the process for evaluating generated images and edits using the OpenAI API. It introduces an image generation guide and outlines methods for local testing using Python 3.14 without requiring an API key. Key features include running live evaluations that incur API charges, where commands request images and grades while adhering to permissions. The results are stored in specific folders, and summaries highlight image evaluations with metrics like total examples and verdict counts. Users can customize runs by selecting cases, adjusting model parameters, and defining output directories. The post notes that this Python sample relies on the current evaluation harness, with plans for future maintenance and review.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/39d386432bd553cc15673e5229b8192f9608f05d/examples/evals/imagegen_evals/editing_harness/README.md)
**Source:** openai/openai-cookbook

The blog post outlines instructions for evaluating image edits using a specific command setup. To test precise text changes, users should incorporate `--cases logo_year_edit` in their editing command, allowing for comparisons to previous results. 

Key cases highlighted include:
1. **`vto_jacket_tryon`**: Requires original images of a woman and a jacket, aiming for at least a 3 out of 5 score on facial similarity, garment fidelity, and body shape preservation.
2. **`logo_year_edit`**: Focused on editing the logo, necessitating a score of at least 4 out of 5 on the FIELD to BUTTER edit, as well as preservation and style consistency.

Judges are advised to review original images alongside edited candidates before assigning grades. Users can customize evaluation criteria and instructions to fit their workflows.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/39d386432bd553cc15673e5229b8192f9608f05d/examples/evals/imagegen_evals/generation_harness/README.md)
**Source:** openai/openai-cookbook

The blog post outlines instructions for evaluating generated images in two specific cases: `ui_checkout_mockup` and `coffee_flyer_generation`. Users are guided on how to run these cases using specific commands, and the evaluation criteria are detailed for each. For the checkout mockup, inspectors need to focus on label requirements and the prominence of the primary action button. In the flyer generation case, attention should be paid to the text against required templates, layout, style, and visual quality. The post emphasizes that passing grades require all Boolean checks and at least three out of five in numeric metrics. Additionally, the `--run-ocr` option necessitates matching transcriptions for grading. Users are encouraged to review prompts and schemas if they make adjustments to the case setups.

---

### [image_evals.md](https://github.com/openai/openai-cookbook/blob/39d386432bd553cc15673e5229b8192f9608f05d/examples/multimodal/image_evals.md)
**Source:** openai/openai-cookbook

The blog post discusses the evaluation framework for image generation and editing, emphasizing the importance of structured checks to ensure quality in output images. It outlines a systematic approach to defining criteria for usability, with four specific cases—mobile checkout, coffee flyer, jacket try-on, and bakery logo—each requiring distinct metrics for evaluation. A Python-based implementation is provided through OpenAI's Images API, which allows users to run live tests and generate graded output while adhering to predefined standards. Key features include thorough checks for edit accuracy and preservation of original elements, with a strong emphasis on analyzing any failures in results. Additionally, the post highlights the necessity of maintaining consistent judging criteria and encourages comparative testing across multiple image models to assess performance.

---

### [sample-catalog.md](https://github.com/openai/openai-cookbook/blob/5c77c7f651af51a26ed07eb867a2a7f0e3490140/.github/sample-catalog.md)
**Source:** openai/openai-cookbook

The blog post outlines the maintenance catalog for tracking maintenance evidence of examples in a repository. Key features include using unique entries for each example, specifying primary runnable files, and cataloging models and dependencies accurately. The initial stage should be set to "candidate," with ownership needing confirmation before progression to "maintained" status after proper testing and review. The workflow includes automated summaries published weekly and commands to generate reports on individual records or overall changes. Evidence of dependencies and sources assists reviewers, though it does not guarantee sample functionality. Manual reviews are necessary for safety, simplicity, and language coverage, with reporting designed to identify gaps without hindering contributions. Overall, the post emphasizes organization, accountability, and thorough review processes within the maintenance catalog framework.