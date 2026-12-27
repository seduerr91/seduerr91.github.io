---
title: AI Trends Unveiled - Agents, Integration, and Enterprise Ready
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-27"
---
Here is a concise meta-summary highlighting the most important trends and announcements across these blog posts:

---

**Meta-Summary of Recent Trends and Announcements:**

**1. Expanding AI Integration and Agent Workflows**
OpenAI’s ecosystem is increasingly defined by extensible agent architectures (Agents SDK, Agents API) for workflow automation, support ticket handling, financial operations, voice agents, and more. Integration points now widely support both OpenAI’s in-house infrastructure and other platforms like Amazon Bedrock, Oracle AI Database, and Hugging Face. Notable advances include seamless local deployment, sandboxed execution, managed runtimes (e.g., DigitalOcean MARS), and deep integration with enterprise tools (Slack, Microsoft Graph, workflow triggers via API).

**2. Richer Multimodal and Multilingual Capabilities**
Major enhancements in multimodal processing—combining text, vision, and audio—are now accessible via new APIs and agent frameworks. Voice agent capabilities, speaker diarization, audio evaluation, and image/document understanding are more sophisticated and easier to evaluate with improved rubrics and harnesses. Additionally, fine-tuning for multilingual reasoning models (notably gpt-oss-20b) expands AI accessibility and effectiveness in non-English contexts.

**3. Robust Evaluation, Monitoring, and Guardrails**
Comprehensive evaluation frameworks (Promptfoo, RUN/CRAWL/WALK voice harnesses, cost/quality optimization scripts) and explicit guardrails have been introduced for both code and agent outputs. Cost management tools (Admin API, usage budgeting, and spend controllers) enable close tracking and control of resource usage. Guardrails for content safety, data privacy, session memory, model accuracy, and process compliance are increasingly first-class features, extending into voice interactions and real-time applications.

**4. Migration Guidance and Maintenance Focus**
Migration pathways are continuously updated in anticipation of infrastructure changes—e.g., migrating from Whisper to gpt-transcribe, Claude to OpenAI Agents APIs, and evolving plugin and API support. An increased focus on documentation integrity, maintenance catalogs, and editorial standards underlines the community’s commitment to high code quality, reproducibility, and ongoing support as models and APIs evolve.

**5. Enhanced Document, Knowledge, and Memory Systems**
New workflows enable robust semantic search, document understanding, and structured memory (including long-term memory across sessions with Oracle AI and Knowledge Graphs). These are leveraged for tasks like content fact-checking, prior authorization in healthcare, RAG applications, and advanced financial and compliance scenarios (AML, payment flows).

**6. Sophisticated Collaboration and Community Tools**
The Cookbook and associated resources have adopted clearer guidelines for contributions, testing, and reviewing (editor rubrics, contribution templates, reproducible examples). Collaboration is further supported by advanced deployment managers, trace viewers, and evaluation dashboards, making it easier to build and refine complex applications in a distributed environment.

**7. Cross-Platform and Secure Enterprise Readiness**
OpenAI’s offerings are now tightly integrated with enterprise identity, security, and cloud workflows—with explicit support for IAM, secure approval boundaries, and managed data handling (e.g., SRE agents, incident response bots, private tool servers and widgets, payment approval controls). There is an evident emphasis on building enterprise-grade, audit-ready AI integrations.

---

**In summary:**  
The OpenAI platform and community have rapidly advanced toward holistic, agent-powered, multimodal, and multilingual workflows supported by strong evaluation, maintenance practices, and secure enterprise integrations. Migration support, rich documentation, and sophisticated developer tooling ensure extensibility and reliability as the platform evolves.

## New Cookbook Recipes

### [CONTRIBUTING.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/CONTRIBUTING.md)
**Source:** openai/openai-cookbook

The blog post outlines guidelines for contributing to the OpenAI Cookbook, a community resource featuring practical examples and guides for OpenAI technologies. Contributors can address issues, submit new examples, or request features through designated channels. Key steps for submission include proposing new content in the maintainers' review channel, ensuring proper author credits, and maintaining runnable examples with clear documentation on dependencies and testing.

The post emphasizes the importance of clarity, relevance, and correctness in contributions, with a rubric for evaluation. Contributors must validate their changes and adhere to guidelines for posting and formatting content, including keeping sensitive information secure. The post provides a comprehensive overview of the process to enhance collaboration and quality within the Cookbook community.

---

### [fine-tune-transfomers.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/articles/gpt-oss/fine-tune-transfomers.md)
**Source:** openai/openai-cookbook

The blog post by Edward Beeching, Quentin Gallouédec, and Lewis Tunstall discusses fine-tuning OpenAI's multilingual reasoning model, gpt-oss-20b, using Hugging Face tools. The authors highlight the addition of a "reasoning language" option in the model's system prompt, allowing it to handle queries in various languages more effectively. A supervised fine-tuning approach is described, utilizing the Multilingual Thinking dataset. The post provides detailed technical instructions for preparing a GPU environment, loading and preparing the dataset, adapting the model, and training it. Finally, it emphasizes evaluating the model's performance by assessing responses in different languages and ensuring both correctness and adherence to the source language. The entire process facilitates the development of more capable multilingual reasoning models.

---

### [openai-harmony.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/articles/openai-harmony.md)
**Source:** openai/openai-cookbook

The blog post introduces the OpenAI Harmony response format for managing interactions with the gpt-oss model. It emphasizes the use of structured messages that define roles (system, developer, user, assistant, tool) and channels (final, analysis, commentary) to control message flow and processing. Key features include a Harmony renderer library, which offers examples for integrating structured messages and managing tool calls effectively. The post details various message formats, special tokens, and the importance of defining application-specific functions and reasoning effort. Additionally, it provides practical coding examples and usage instructions within a structured response framework, fostering clearer and more efficient interactions with the model.

---

### [sop_to_voice_agent_builder.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/articles/sop_to_voice_agent_builder.md)
**Source:** openai/openai-cookbook

The blog post discusses the capabilities of the GPT-Live platform for building voice agents that adhere to Standard Operating Procedures (SOPs). Key announcements include the introduction of chained voice architecture, enabling continuous conversation with low latency and the ability to handle interruptions. The post features various resources, including nine short call recordings with a synthetic caller and diagrams illustrating the architecture.

Two example workflows are highlighted: one for an e-commerce customer service scenario handling return SOPs and another for a scheduling assistant conducting interviews. The implementation of these workflows requires collaboration between the GPT-Live model and backend systems to ensure the conversation flows naturally and correctly adheres to procedural guidelines.

Additionally, the post provides setup instructions, runnable code examples, and a detailed examination of a customer call that involved both tracking and negotiating a replacement for a damaged item, showcasing the practical application of the discussed features.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agent_optimization/README.md)
**Source:** openai/openai-cookbook

The blog post discusses a method to compare customer support agents using a cost optimization guide tailored for a read-only support tool. It outlines procedures for both replaying measurements and conducting live experiments using Python 3.14. Key features include the ability to assess different agent models (full, compact, and routed) without requiring an API key during replay. The replay checks costs and actions based on historical measurement data, while live experiments require an OpenAI API key and generate paid responses for evaluation. Users are advised to keep generated files private and ensure thorough inspection of any failures in the output. Finally, the post notes the necessity for ongoing maintenance and updates to ensure accuracy and relevance in future experiments.

---

### [optimizing_agents_for_cost_and_quality.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agent_optimization/optimizing_agents_for_cost_and_quality.md)
**Source:** openai/openai-cookbook

The blog post discusses optimizing agent response systems by measuring cost and quality on support tickets. It introduces a method for running experiments using Python and OpenAI’s tools, emphasizing the importance of comparing different configurations for processing support requests. Key configurations include "Full," "Compact," and "Routed," with the latter showing a significant cost reduction while maintaining efficiency. The process involves keeping the answer key hidden, changing one input at a time, and accounting for cache writes to avoid overestimating costs. It highlights the need for live model testing and provides coding commands to set up experiments and capture results. Overall, it demonstrates a systematic approach to improve support ticket handling while balancing performance and expenses.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_api/migrate-from-claude-managed-agents/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the migration process from Claude Managed Agents to the OpenAI Agents API, detailing essential steps and checks to ensure smooth transition and functionality. Key features include a Python example script for validating order queries, as well as guidelines for establishing baseline interactions with a sample conversation. The migration guide emphasizes mapping functions from Claude to OpenAI's API structure, including configurations for assistants, tool registration, and handling session interactions. Essential checks ensure that sessions retain context, manage tool use properly, and preserve authorization during lookups. Additionally, the article addresses advanced scenarios such as managing multi-agent workflows and moving existing conversations from Claude to OpenAI. It concludes with recommendations for testing and verification throughout the migration process to ensure service continuity and accuracy.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/agent_improvement/README.md)
**Source:** openai/openai-cookbook

The blog post introduces enhancements for evaluating agent performance using Promptfoo reports, requiring Python 3.11 or later. Users can replay evaluations of agents to understand failures in checks by running a specific script from the OpenAI Cookbook. It details the process of analyzing failed checks, encouraging users to track changes after modifications. Guidelines for inspecting new runs, comparing prompts with the Agents SDK, and maintaining reports are provided, emphasizing the importance of privacy in the evaluation outputs. Additionally, users are instructed on local testing procedures without API calls. A live comparison feature is noted as a future candidate pending further development. Overall, the article serves as a comprehensive guide for developers utilizing Promptfoo for agent assessment and improvements.

---

### [agent_improvement_loop.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/agent_improvement_loop.md)
**Source:** openai/openai-cookbook

The blog post outlines a methodology for transforming agent feedback into regression tests for OpenAI's Codex, enhancing the accuracy of its responses. It details the process of running evaluations on fictional company records to test the effectiveness of prompt corrections. The article highlights the importance of writing tests before modifying prompts and provides step-by-step instructions for executing these tests using specified software versions. 

Key features include:
1. The ability to reproduce failures and track citation accuracy across different model runs.
2. A guideline for setting up the environment and executing scripts to compare agent responses.
3. A focus on continuous improvement by evaluating changes and their impacts through systematic testing.

The post emphasizes the balance between improving prompt accuracy and ensuring factual consistency in agent responses.

---

### [building_reliable_agents_memory_compaction.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/building_reliable_agents_memory_compaction.md)
**Source:** openai/openai-cookbook

The blog post discusses using the OpenAI Agents SDK to streamline the review of evidence across agent runs. It outlines a method for processing synthetic documents, allowing users to maintain a reusable layout preference and compact active sessions for efficient evidence review. Key features include initializing a review without an API key using specific Python commands, setting preferences for layout, and compacting session data in an in-memory SQLite database.

The post also emphasizes the importance of verifying changes in the reviewed documents, including tracking approvals and pending statuses. Users can utilize sandbox agents for improved workflow management. The tutorial provided encourages cautious handling of sensitive data and includes code snippets for effective implementation, along with tips for inspecting generated files and measuring token usage.

---

### [computer_use_with_daytona.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/computer_use_with_daytona/computer_use_with_daytona.md)
**Source:** openai/openai-cookbook

The blog post discusses the integration of the Agents SDK’s Computer Use tool within Daytona sandboxes, allowing agents to interact with desktop environments lacking public APIs. Utilizing simple primitives like screenshot, click, and type, the Daytona sandbox wraps a Linux desktop accessible via a Python SDK. The post includes a demonstration where an agent fills out a multi-section web form hosted on a local server within the sandbox. Key features include the setup of the sandbox with specific configurations and the use of an adapter to connect the Agents SDK to Daytona's desktop functionality. Furthermore, it outlines the process for running the example and the recording of the session for later verification. Future applications could extend beyond form filling to include various tasks across different environments using the adaptable `AsyncComputer` interface.

---

### [context_personalization.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/context_personalization.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of context engineering for personalizing travel arrangements using the OpenAI Agents SDK. It presents a scenario where a traveler prefers specific seating and meal options, focusing on the ability to remember user preferences for future trips. The article provides a step-by-step guide on how to run an example application that manages these preferences, including setting default values, applying temporary changes for specific trips, and handling user requests efficiently.

Key features include maintaining a structured profile for users, allowing the agent to remember confirmed preferences while disregarding others, and emphasizing the importance of user consent in maintaining and modifying preferences. Additionally, the demo illustrates creating a clear distinction between temporary trip choices and saved user settings, ensuring user privacy by segregating data across different traveler profiles. The post encourages testing and covers handling edge cases in user input and preferences management.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/context_personalization/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the OpenAI Agents SDK's capabilities for managing travel preferences through a travel concierge model. Key features include running three trips with personalized meal preferences and seat selection, as well as the ability to clear user profiles. Users can operate the SDK locally using Python 3.14 and run tests without needing an API key. The demo allows live interaction with the model, which can simulate travel requests but does not facilitate real bookings. Results indicate that the system accurately retains preferences across multiple trips. Additionally, there are guidelines for performing code checks and formatting. Notably, a TypeScript companion for the SDK is not yet available, and future reviews are planned for 2027.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/evidence_review/README.md)
**Source:** openai/openai-cookbook

The blog post details the use of the Agents SDK for evidence review through both offline and live runs. Key features include:

1. **Compaction Checkpoint**: The application retains layout preferences across sessions, utilizing an in-memory SQLite database.
2. **Offline Execution**: Users can run evidence review examples using Python 3.14, installing necessary packages, and generating outputs that record preferences and review results.
3. **Live Execution**: By setting an API key, users can classify reviewer feedback live and review batches using synthetic data, which incurs some costs with the OpenAI API.
4. **File Management**: Outputs are created locally, with specific guidance on how to handle errors and structure the review process. Each run is conducted with a focus on maintaining data privacy and session integrity.
5. **Maintenance**: The project is seeking a maintainer and emphasizes the importance of running tests after any updates.

Overall, the post serves as a technical guide for implementing and maintaining the evidence review system.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/migrate-from-claude-agent-sdk/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the process of migrating from the Claude Agent SDK to the OpenAI Agents SDK, focusing on a travel assistant application. Key highlights include a Python migration example that verifies decision-making against a predefined travel policy, new structure for tool and function registration, and the importance of maintaining specific outcomes during migration. The migration process is further illustrated through a locally run policy checker, which verifies flight recommendations based on a set budget. Additionally, the OpenAI environment allows for the testing of agent-side effects and human review of decisions, emphasizing the need for robust authorization and approval flows. The post concludes with a guide on sandboxing applications, managing session history, and a thorough testing strategy to ensure compliance with the original application's functionality.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/sandboxed-code-migration/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the migration process for two Python services from Chat Completions to the Responses API utilizing a sandbox agent. It details how to configure a migration agent and review code patches, emphasizing the use of uv with Python 3.10 or newer for offline testing. 

Key features include running a paid migration using Docker, setting the `OPENAI_API_KEY`, and handling logs securely, as the original service files remain untouched during the process. After migration, users can expect output directories containing service directories and batch summaries. The migration checker evaluates the patches made without executing the code, ensuring safety before implementation. Users are also advised to choose unique output directories for each run and check copied services carefully. Further guidance on optional providers and tracing is available in the linked walkthrough.

---

### [sandboxed_code_migration_agent.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/sandboxed-code-migration/sandboxed_code_migration_agent.md)
**Source:** openai/openai-cookbook

The blog post outlines a process for migrating two Python services to the OpenAI Responses API using sandbox agents. The services, which draft support replies and summarize cases, are transitioned while maintaining their original functionalities. A key tool in this migration is the OpenAI Agents SDK, allowing for code edits and tests in a disposable environment.

The migration steps include establishing a baseline, creating separate workspaces for each task, executing the migrations sequentially, and reviewing proposed changes through a structured evaluation process. Key outputs from the migration include detailed migration results, proposed changes, and reports on test outcomes. Optional configurations allow customization of model selection, access to OpenAI documentation, and the use of Cloudflare Workers for sandbox execution. This thorough approach ensures the integrity and functionality of the migrated codebase.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/security_scanners/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a detailed process for using security scanners Bandit and Ruff to analyze Python files from OWASP crAPI. It highlights the necessity of treating all source code as untrusted input and provides a walkthrough for initiating scans, both offline and live, using macOS or Linux with Python 3.14.

Key commands for setup include installing dependencies and running various security checks. The offline scan identifies expected alerts and observations, while the live review integrates OpenAI capabilities, allowing for deeper analysis. Users are instructed to maintain rigorous checks on findings and discrepancies through continuous monitoring of hash values and output during updates and revisions. It emphasizes the importance of a thorough review process to ensure software security and reliability.

---

### [security_scanners_with_agents_sdk.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/security_scanners_with_agents_sdk.md)
**Source:** openai/openai-cookbook

The blog post discusses the integration of the OpenAI Agents SDK with security scanners Bandit and Ruff to analyze Python code for vulnerabilities. It highlights how both tools identified overlapping security alerts across three Python files, pinpointing issues such as missing timeouts and disabled certificate verification in HTTP requests. The process involves running both scanners offline and checking source code, specifically using a sample application, OWASP crAPI. 

Key features include routing vulnerabilities to appropriate reviewers and leveraging GPT-6-Luna for further analysis of flagged lines. The procedure culminates with human reviewers assessing corroborated observations while the SDK ensures no unauthorized modifications are suggested. The post concludes by emphasizing the need for careful review and permissions before sharing findings for further human assessment. For more details, links to relevant tools and resources are provided.

---

### [session_memory.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/session_memory.md)
**Source:** openai/openai-cookbook

The blog post discusses managing short-term memory in customer support scenarios using the Agents SDK. It compares two strategies—**trimming** and **summarizing**—to prepare model requests based on session history. The **trimming** approach utilizes only recent conversation turns, while **summarizing** incorporates a compact record of earlier customer messages into the agent's memory. The post includes code examples for setting up and testing both methods, highlighting their effectiveness in answering customer queries without redundant information.

Key findings reveal that summarizing provides greater accuracy, retaining critical details like error codes, while trimming can lead to ambiguity. The article emphasizes the importance of choosing the appropriate strategy based on conversation length and context, advises on handling potential failures or data retention, and provides guidance for implementing these techniques in real-world applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/agents_sdk/session_memory/README.md)
**Source:** openai/openai-cookbook

The blog post compares two methods of managing session memory using the Python Agents SDK: trimming and summarizing. Trimming discards an older error code, while summarizing retains the code, allowing newer messages to correct outputs. It provides a walkthrough and a Python example for implementation. Users can run simulations without an API key, utilizing `uv` with Python 3.14 to execute tests. For live responses, an API key is needed to send synthetic messages to the GPT model, highlighting that trimming calls the model once and summarizing calls it twice. The demo evaluates outcomes and reports discrepancies. Additionally, the post instructs users on running offline tests and checking code quality with `ruff`. Notably, the example is limited to Python, with no TypeScript version available yet, and the next review is scheduled for January 22, 2027.

---

### [audio_understanding_voice_tuning.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/audio_understanding_voice_tuning.md)
**Source:** openai/openai-cookbook

The blog post discusses the evaluation and tuning process for GPT-Live voices through audio understanding. Key features include methods for testing pronunciation, such as comparing recorded samples and utilizing Python scripts to assess audio quality. The article emphasizes the importance of accurate pronunciation across different languages, providing specific examples for Hindi, Spanish, and Arabic dialects.

The evaluation framework incorporates listener feedback, using a five-point grading system for various criteria like naturalness and regional fit. The post details a step-by-step approach for conducting live pronunciation changes, comparing voices, and analyzing conversational performance. Additionally, it highlights the significance of maintaining audio privacy and outlines technical requirements for implementation. Overall, it presents a comprehensive guide for enhancing voice performance in language models.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/audio_understanding_voice_tuning/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the evaluation and tuning process for GPT-Live voices, emphasizing pronunciation assessment, regional delivery comparisons, and language consistency in interactions. Key features include a walkthrough and companion guide that help design a listening test. Users can start with Python 3.11 or later to conduct evaluations using standard libraries, with specific commands provided for testing various languages, including Hindi, Spanish, and Arabic.

The post describes running live trials, using virtual environments, and managing API keys for accessing models. It details the process for planning conversation comparisons and grading recordings, alongside commands for evaluating prompts and voice changes. The article highlights a special focus on Spanish voice design. Users can also run local tests to ensure functionality. Overall, the content serves to guide developers on effectively testing and refining voice interactions using GPT models.

---

### [audio_understanding_diarization.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/diarization/audio_understanding_diarization.md)
**Source:** openai/openai-cookbook

The blog post discusses advancements in speaker diarization and audio understanding using the OpenAI Responses API. Key features include the ability to draft transcripts, playback uncertain audio segments, and evaluate speaker assignments. The post highlights a specific implementation involving short recordings from the AMI Meeting Corpus, which allows for detailed offline score inspection through Python code. Users can assess word error rates (WER) and diarization error rates (DER), essential metrics for evaluating transcript quality. The model aims to maintain speaker consistency across audio windows, addressing overlapping speech effectively. It encourages users to review drafts against human references, utilizing various audio tools for improved accuracy. Furthermore, the post provides guidelines for processing audio clips, ensuring results remain private, and emphasizes the importance of reviewing outputs for precision in transcription.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/diarization/sample/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the features and usage of a sample application for audio understanding and diarization. Key features include the ability to send audio recordings to a model, receiving transcripts with speaker labels and timestamps, and tools for handling uncertain audio passages. The application is built using Python and allows for offline evaluation with pre-defined examples. Notably, it includes options for running audio recordings in windows, using acoustic tools for speech detection, speaker comparison, and text alignment, and generating evaluation reports comparing draft transcripts against references. To get started, users are advised to install necessary dependencies and utilize example commands provided for processing audio files and running local evaluations. Overall, the sample application aims to facilitate audio diarization and evaluation tasks effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/sop_voice_workflows/README.md)
**Source:** openai/openai-cookbook

The blog post outlines key functionalities of new voice agent workflows that adhere to standard operating procedures (SOPs). It highlights two practical applications: managing a damaged delivery at Blossom Store and recording candidate information for an interview. Users can execute these workflows offline without needing an API key or microphone. 

Key features include the ability to facilitate replacements for damaged items, while leveraging various GPT models for different tasks, such as decision-making and interpreting responses. Users can conduct live runs and offline tests, utilizing synthetic recordings or microphones. The post emphasizes the importance of reviewing output directories for sensitive information and provides commands for testing voice interactions. Finally, it encourages inspection of recorded calls to analyze performance and outcomes, thereby establishing a comprehensive framework for leveraging voice technology in business processes.

---

### [REPORT.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/sop_voice_workflows/delivery/REPORT.md)
**Source:** openai/openai-cookbook

The blog post conducts a benchmark comparison between two AI models, Terra and Luna, analyzing their performance in handling customer service workflows in a store setting. Terra successfully completed all trial procedures in 68 attempts, while Luna managed 65. The comparison involved standardized caller scripts, tool definitions, and five repetitions of various scenarios, revealing that both models excelled in new phrasing tests.

Key findings include Terra’s superior handling of credit and replacement offers, with fewer errors (one vs. seven for Luna). Both models demonstrated efficient backend response times, with Terra generally performing faster. The study also highlighted distinct case discrepancies, showing Luna's misunderstanding in tracking requests and credit amounts. Additionally, a revised grading methodology was applied to improve accuracy in assessing model responses. Overall, Terra outperformed Luna across multiple metrics, emphasizing its reliability for backend store operations.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/speaker_aware_meeting_intelligence/sample/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the capabilities and processes for utilizing audio understanding in generating meeting briefs. Key features include checking speaker commitments using the **brief.py** script that processes transcripts locally without external updates. Users can run the application offline using Python 3.14 and manage output through specified commands. The post highlights the importance of precision and recall in evaluating promise extraction from discussions, detailing steps for testing against known promises. Integrating FFmpeg enables users to convert audio into manageable transcripts, which can be further analyzed for summaries. Additionally, a guide ensures secure handling of sensitive data while reviewing and masking the original content. Finally, it notes the need for ongoing maintenance and testing of the application to refine its functionality.

---

### [speaker_aware_meeting_intelligence.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/speaker_aware_meeting_intelligence/speaker_aware_meeting_intelligence.md)
**Source:** openai/openai-cookbook

The blog post details a new feature that enhances meeting note accuracy by tracking promises made during discussions. It employs audio understanding to create speaker-labeled transcripts, ensuring that action items are accurately assigned to the correct speakers. By using structured outputs, the system can generate brief notes that reference specific turns in the recorded audio, allowing for efficient verification of statements before actions are assigned.

Key steps include setting up the environment to process audio files, installing necessary dependencies, and executing scripts to generate summaries and transcripts. Emphasis is placed on verifying claims against the recorded evidence, requiring speakers’ commitments to be accurately represented. The post also outlines the process for retrying brief summaries if they initially fail, reinforcing the importance of reviewing each note for accuracy.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/audio/transcription_migration/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a detailed comparison of four transcription workflows using OpenAI's Audio and Realtime APIs. Key announcements include a migration walkthrough for integrating existing Whisper setups into the new transcription guide. Users are instructed to execute transcription tests using Python 3.14 and the `openai[realtime]==3.75.0` package without making API calls, simulating various scenarios like interrupted streams.

For the paid comparison, after setting up the required access and credentials, users can send a predefined audio clip to examine its transcription results across different modes—file, streamed_file, live, and committed_turn. The process includes handling spelling and punctuation variations and outlines troubleshooting steps for potential request failures. The post also mentions ongoing maintenance considerations for the Python candidate version of the SDK.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/codex/prompting/README.md)
**Source:** openai/openai-cookbook

The blog post provides a comparative analysis of two code editing methods utilizing the Responses API: `apply_patch` and `insert_button`. The `apply_patch` method allows the model to select the file and propose a diff, while `insert_button` requires the application to specify the insertion point, with the model supplying a JSX line. A walkthrough and guides for both methods are linked for further reference.

To test these features, users should initiate a Python environment with specific configurations and run provided commands to observe output from both methods without needing a Codex installation or project files. The results validate edits based on expected outputs, addressing the need for rigorous checks against model outputs in case of discrepancies. The blog highlights ongoing maintenance of this sample code and encourages users to refer to guides if issues arise.

---

### [completions_usage_api.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/completions_usage_api.md)
**Source:** openai/openai-cookbook

The blog post outlines how to monitor project usage and costs using the Admin API. It emphasizes two crucial questions when costs change: the number of tokens and the contribution of line items to total costs. A Python script example demonstrates reading completions usage and costs over two days via the respective endpoints, providing clear metrics for input/output tokens and associated costs. The report groups requests by model and illustrates a method for pagination when retrieving data. Additionally, it provides instructions for utilizing an Admin API key securely and highlights the importance of verifying live requests. Finally, it suggests best practices for building a dashboard that accurately reflects project metrics without inflating statistics due to repeated queries.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/completions_usage_api/README.md)
**Source:** openai/openai-cookbook

The blog post provides a guide for using the OpenAI Admin API to analyze completions usage and project costs over the last two UTC days. Key features include an offline method to run reports without credentials, using Python 3.14 and the `uv` tool. Users can execute commands to obtain financial summaries based on fictitious token usage, with clear instructions on validation against the API. The post emphasizes the importance of using a secure environment for operational keys and provides commands for checking project-specific data. It also outlines steps for running offline tests and lint checks, highlighting the need for future maintenance of the reporting example. The overall focus is on enabling efficient usage tracking and cost management in a secure manner.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/csv_insights_skill/README.md)
**Source:** openai/openai-cookbook

The blog post details a guide for testing a CSV skill using a hosted shell and local execution. Users are directed to utilize the bundled script on three synthetic orders, checking results both locally and in a hosted container. To initiate local tests, commands are provided using Python 3.14 to generate reports and histograms from a sample CSV file. It emphasizes the importance of working in separate directories and outlines the process for validating the hosted run, including setting the necessary API credentials and monitoring for successful skill and container creation. Additionally, it offers commands for offline testing and cleanup, ensuring users can validate CSV analyses and simulate API calls effectively. The document serves as an essential resource for developers looking to implement and test skills efficiently within the OpenAI framework.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/decisions/product_content_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API for reviewing product content listings and campaigns. Users can compare submitted images against a fictional retailer's catalog using a Python script designed for offline and live scenarios. The API facilitates nine predefined cases, providing recommended next steps based on actions such as editor reviews and mismatch inspections. 

To run the tool, users must set their `OPENAI_API_KEY` for API access. The script generates requests, checks image provenance, and is designed to maintain no remote files. Additionally, users can test and lint their code using specified commands. The sample is under continuous maintenance, with further testing required after updates to SDKs or models.

---

### [product_content_review.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/decisions/product_content_review/product_content_review.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of the Decisions API for identifying product and campaign errors through focused evaluations of images. Retailers can submit photos of products alongside specific criteria regarding color and design features. By posing two distinct questions per image, such as checking for color accuracy or detailing visibility, the API helps determine whether items match predefined catalog specifications. 

It outlines a comprehensive workflow that includes catalog record setup, offline model testing, and how to assess real-time results against examples. The script suggests routing options based on evaluation outcomes, guiding editors on which submissions require further inspection or routine review. The post emphasizes that this approach minimizes errors in product listings and campaign materials by ensuring compliance with established standards.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/evals/imagegen_evals/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the features and instructions for evaluating generated images and edits using OpenAI's image generation API. It includes a guide for creating images and checking outputs against specific prompts, detailing the evaluation process through four rubrics. Local testing can be performed using the OpenAI SDK without the need for API keys. For live evaluations, users must set their API key and execute commands to generate images and receive vision grades, noting that these actions incur API charges. The post emphasizes choosing smaller runs to manage variable settings effectively and mentions the need for maintenance of the Python evaluation harness as it currently lacks equivalent tools in other SDKs. Users are encouraged to rerun tests with updates in models, inputs, or grading rules to ensure accuracy.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/gpt_live_guardrails/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the implementation and testing of guardrails for a GPT-Live cooking assistant. It compares responses to flight change requests, demonstrating how to redirect calls back to cooking inquiries using a scoped example. A walkthrough is provided for timing interventions and using various synthetic speech players. Users can explore recorded examples via provided Python commands to check audio quality and intervention types, such as "Unsafe detected" or "Off-topic detected." The assistant is designed to handle real-time queries while ensuring safety and topic relevance. Instructions for setting up the environment and testing calls are included, emphasizing the importance of using specific audio devices and configurations. The post also highlights methods for modifying rules and testing functionalities in offline and live modes, ensuring responsiveness and a user-friendly interface.

---

### [gpt_live_guardrails.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/gpt_live_guardrails/gpt_live_guardrails.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of guardrails for GPT-Live voice agents to ensure accurate and appropriate responses during real-time conversations. Key features include:

1. **Intervention Strategies**: The post explores three methods for preemptively managing conversations, allowing the assistant to redirect calls based on user inputs before unsuitable replies are heard.

2. **Speech Inspection**: It introduces techniques to analyze audio quality, detect overlapping speech, and evaluate the output using transcript fragments to minimize harmful or off-topic responses.

3. **Safety Measures**: The content emphasizes mechanisms to halt or redirect conversations based on abusive inputs or off-topic requests, employing a smart decision-making system that prioritizes safety.

4. **Real-Time Evaluation**: Users can run Python scripts to test the effectiveness of these guardrails in live scenarios, including comparisons and recordings to analyze response timing and appropriateness.

The strategies aim to enhance user experience while ensuring conversational integrity.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/harmony_response_format/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of a weather query tool using the Harmony framework in Python. It details a script, `weather.py`, which demonstrates rendering and parsing a tool call without requiring model execution or external services. Users can install the necessary environment and run the example, which fetches the o200k vocabulary for processing. Key components include defining a weather prompt, rendering tokens, parsing the completion, and managing tool exchanges efficiently. The script delivers a final user-friendly response: "The temperature in Tokyo is 20 degrees Celsius." Additionally, it emphasizes the importance of maintaining conversation history while ensuring private messages are omitted. The blog also provides guidance for running unit tests to validate the implementation and ensures a robust local environment for offline testing.

---

### [migrating_from_whisper_to_gpt_transcribe.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/migrating_from_whisper_to_gpt_transcribe.md)
**Source:** openai/openai-cookbook

The blog post outlines the migration process from the deprecated Whisper model to the new `gpt-transcribe` and `gpt-live-transcribe` models. Users must consider whether their application requires transcriptions from uploaded recordings or real-time captions while speaking. Four migration paths are detailed based on different app needs, including how to receive transcripts and handle audio. 

Notably, OpenAI plans to shut down Whisper by February 26, 2027, prompting users to check their application dependencies. The article provides technical guidance for migrating file uploads and live audio, emphasizing key configuration changes needed for implementation. It also advises users to validate the new models' outputs against human transcripts for accuracy assessment before full deployment in production environments.

---

### [document_and_multimodal_understanding_tips.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/multimodal/document_and_multimodal_understanding_tips.md)
**Source:** openai/openai-cookbook

The blog post introduces new capabilities of the Responses API for reading documents and verifying visual information. It provides a runnable Python example for analyzing five documents that allows for precise error handling in reading fields, such as distinguishing handwriting or preventing the mixing of data. Key features include the option to improve detail in readings, specify sections for accuracy, and raise reasoning effort for complex layouts. The guidance also covers how to check relationships across images, such as calculating dimensions in floor plans and analyzing chart data. Additionally, it outlines step-by-step instructions for local testing and cropping images for specific data checks. Overall, these enhancements aim to improve document understanding and data extraction accuracy.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/multimodal/document_understanding/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a guide for utilizing the Responses API to verify visual evidence across various document types. Users can execute a vision walkthrough to analyze data from forms, charts, floor plans, and handwritten text. For testing, it recommends using Python 3.14 without the need for a key during mock API tests.

To run a live example, users must configure their environment with the `OPENAI_API_KEY` for accessing advanced features. The execution incurs costs for API requests, and resources are managed automatically to prevent leftover data from failed operations. The script provides output in JSON format, which includes verification of specific values. Users are advised to maintain the integrity of reference checks and review inputs for sensitive information before code adaptation. The sample is awaiting future maintenance and review.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/multimodal/floorplan/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a guide for using OpenAI's vision model to analyze desk placements in a floor plan. It details two primary functionalities: running the code locally and using the model for real-time checks. Users can execute a Python script to evaluate desk placements against a provided floor plan, ensuring accurate readings and identifying potential errors. To utilize the API, users must set their OpenAI API key and can access specific commands to validate desk positioning and layout. The post also explains how to conduct offline checks and tests for scoring rules and API responses, emphasizing the need for careful measurement within the limits of building codes. Overall, the guide provides a structured approach for integrating OpenAI's capabilities into spatial reasoning tasks.

---

### [grounded_spatial_reasoning_layouts.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/multimodal/grounded_spatial_reasoning_layouts.md)
**Source:** openai/openai-cookbook

The blog post discusses the evaluation of floor plans using a model that integrates vision inputs and structured outputs. It emphasizes the importance of verifying room dimensions and desk placements against a theoretical drawing to avoid errors, such as overlapping desks or misidentified rooms. Users are instructed to test a given plan with Python scripts, following specific placement rules for desks within a study room.

The post also outlines improvements from an office layout experiment, identifying key evaluation signals: physical validity, grounding, and reference similarity. It details several runs that exposed issues, such as scoring problems and room assignment errors, illustrating how adjustments and explicit briefs lead to more accurate layouts. The article concludes by recommending further experimentation with varied reference drawings to refine the model's accuracy in spatial reasoning and layout generation.

---

### [image_evals.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/multimodal/image_evals.md)
**Source:** openai/openai-cookbook

The blog post outlines a structured approach to evaluating image generation and editing through the use of OpenAI's Images API. Key points include establishing clear criteria for what constitutes an unusable image before evaluation begins, using specific cases such as mobile checkouts and brand logos to measure performance against defined metrics. A Python sample code is provided for implementing these evaluations, allowing users to inspect and grade generated images systematically.

The post emphasizes the importance of separate assessments for requested changes and unchanged elements, encouraging users to compare intended edits against original assets. Additionally, the evaluation process involves running scripts to grade images, investigate failures, and adjust thresholds based on past examples. Overall, this guide aims to enhance the reliability and accuracy of output assessments in image generation and editing projects.

---

### [transparent-image-assets-for-campaigns-and-presentations.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/multimodal/transparent-image-assets-for-campaigns-and-presentations.md)
**Source:** openai/openai-cookbook

The blog post discusses the generation and checking of transparent PNG assets, specifically for product images used across various backgrounds. It emphasizes the importance of verifying how images appear on different color schemes, using a set of twelve PNGs for demonstration. Key features include the use of GPT-Image 2 to generate images and a Python-based workflow for local review. Users can run a script to compare images on light and dark backgrounds and generate additional assets through an API. The post outlines four specific use-cases for image checking: reusing product images for campaigns, verifying chart data before presentations, inspecting design details of stickers, and placing designs on garments. For developers, detailed instructions on running the provided code and managing assets are included, along with links to additional resources and documentation.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/multimodal/transparent_assets/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a process for comparing transparent PNG assets on light and dark backgrounds using a specific setup with Python 3.14 and the uv tool. Users can create a local review page featuring twelve transparent assets by following a provided walkthrough. The setup involves running commands to install dependencies and generate HTML files that showcase the images. 

Additionally, users can utilize the Image API for high-quality PNG requests, ensuring to set the OPENAI_API_KEY properly. Each image generation request creates a new directory to store reviews without overwriting existing assets. The post also emphasizes the importance of testing and maintaining sample quality through automated tests and guidelines for reviewing changes in the underlying models.

---

### [evidence_grounded_aml_agent_with_bedrock.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/AWS/evidence_grounded_aml_agent_with_bedrock.md)
**Source:** openai/openai-cookbook

The blog post discusses a synthetic anti-money laundering (AML) analysis utilizing the OpenAI Agents SDK with GPT-5.6 Sol on Amazon Bedrock. Key features include a two-path assessment process—deterministic offline and an explicit opt-in for read-only execution—without the need for model calls. The analysis begins with an alert, leading to a structured review by a qualified human, ensuring all actions remain within defined workflow boundaries. Users can run the example locally using Python 3.12, or utilize AWS credentials for deeper analysis, which incurs inference charges. The workflow emphasizes maintaining distinct boundaries between evidence validation, model proposals, application controls, and human authority. Additionally, it outlines various checks to validate claims and supports an approval system that prevents unauthorized drafting. Importantly, the example serves as a foundational learning asset, not a production AML system, emphasizing the need for thorough compliance and security measures in real deployments.

---

### [openai_models_with_amazon_bedrock.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/AWS/openai_models_with_amazon_bedrock.md)
**Source:** openai/openai-cookbook

The blog post introduces OpenAI models on Amazon Bedrock, emphasizing the capabilities of the Responses API for text generation and various production workflows, exemplified through a fictional retailer, BrightCart. It outlines step-by-step instructions for setting up and managing workflows, including configuring models, verifying API endpoints, sending requests, and managing responses. Key features highlighted are structured JSON outputs, file inputs, state management, prompt caching, background processing, and operational checks. The tutorial includes using the OpenAI Python SDK for API interactions and provides best practices for integrating application-managed tools and handling conversation state. Additionally, it focuses on techniques for efficient data processing, including structured output validation, direct file inputs, and the use of prompt caching to optimize performance. Cleanup procedures for stored responses are recommended to ensure efficient system operation.

---

### [policy_to_review_prior_authorization_agents_sdk_agentcore.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/AWS/policy_to_review_prior_authorization_agents_sdk_agentcore.md)
**Source:** openai/openai-cookbook

The blog post details the creation of a prior authorization review assistant using the OpenAI Agents SDK and Amazon Bedrock. This application processes prior authorization submissions by evaluating policy criteria from public CMS documents, facilitating human payer review without making coverage decisions. 

Key features include utilizing the OpenAI Agents SDK models GPT-5.6 within a deployable Python application on the Amazon Bedrock AgentCore Runtime, retrieving and validating policy texts, and ensuring the correct assessment of evidence provided. The functionality encompasses a systematic approach of text extraction, policy mapping, and citation verification, all structured for a controlled local and managed runtime deployment. 

Final results focus on ensuring proper review output and adherence to expected protocols, while providing an example workflow tailored for specific prior authorization scenarios, highlighting the potential for adaptation in real-world applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/harness_aware_plugin_evals/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the evaluation of a local employment data plugin through practical testing and analysis. It outlines a step-by-step walkthrough using tools like the Responses API and Codex while emphasizing the local execution environment, which does not require external queries. Key findings indicate the resolver achieved scores of 5/5 across different tests, while Codex performed variably, with 3/5 on standard tests but improved with server guidance.

Users can run evaluations live through specific scripts that incur API charges, and customization of the experiment is encouraged by modifying input cases and server configurations. The blog further stresses the importance of maintaining original recordings and running diagnostics to ensure proper functionality after updates to any related tools or models. Lastly, it notes ongoing maintenance responsibilities and the need for regular evaluation updates.

---

### [harness_aware_plugin_evals.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals.md)
**Source:** openai/openai-cookbook

The blog post discusses the evaluation of a plugin utilizing model harnesses to assess U.S. employment data through two measures: employed individuals and payroll jobs. It emphasizes the importance of properly managing model interactions with tools, showcasing a fictional Bureau of Labor Statistics (BLS) catalog. Key findings include discrepancies in the effectiveness of different model configurations, particularly in the Codex plugin's responses, which occasionally produced incorrect data fetches. The post outlines a method for defining correct fetch conditions and highlights the necessity for precise communication of selection policies within the model's framework. The example emphasizes running evaluations to ensure data accuracy and reliability before releasing the plugin. The collaboration between OpenAI and deepsense.ai on this evaluation project is also noted.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/macro_evals_for_agentic_systems/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the macro evaluations of agent traces from 992 synthetic order traces. Key features include identifying repeated handoffs, counting orders that failed checks, and providing a walkthrough and evaluation guide for users. It outlines steps to run evaluations locally using Python 3.14, emphasizing commands to print JSON reports detailing runner errors, graded traces, and failed checks. Additionally, it describes the process for comparing live embeddings using the OpenAI API, including setting environment variables and executing commands to analyze packaged data. The post highlights the need for a designated maintainer and review process for future updates and includes maintenance recommendations for changing models or datasets. It also references an original notebook for earlier visualizations.

---

### [macro_evals_for_agentic_systems.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/macro_evals_for_agentic_systems/macro_evals_for_agentic_systems.md)
**Source:** openai/openai-cookbook

The blog post discusses methodologies for analyzing recurring handoff patterns in agent traces within simulated electric vehicle order processing. Key highlights include the discovery that a common handoff pattern from a buildability agent to an escalation agent appeared in both failed and passing orders, suggesting that such handoffs alone do not indicate decision quality. The evaluation procedure involves grouping agent run data, analyzing handoff patterns using saved grades, and leveraging a clustering algorithm (HDBSCAN) to identify failure trends. The post provides a practical guide for users to reproduce the analysis with specific tools, commands, and example datasets, allowing for comparisons of clusters based on failure rates. Additionally, it details ways to visualize and examine handoff patterns further. The analysis aims to enhance decision-making quality by identifying systematic issues in the handoff process.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/schemaflow_design_guide/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of the OpenAI Agents SDK for reviewing loyalty-tier changes through a structured process using a PostgreSQL test environment. Key features include a synthetic mapping guide, a specified SQL template, and instructions for running offline checks utilizing Python 3.14 and Node.js 26. The post outlines the steps to perform field checks and PostgreSQL tests, which include verifying the integrity of data and managing temporary clusters. A paid comparison section details how to conduct a live check with `gpt-6-luna`, emphasizing the importance of API management and storage costs. Maintenance guidelines are provided, stressing the need for regular checks and updates following any changes in the SDK or related components. Overall, the post serves as a comprehensive guide for implementing and validating loyalty-tier changes through automated checks.

---

### [schemaflow_cookbook.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/schemaflow_design_guide/schemaflow_cookbook.md)
**Source:** openai/openai-cookbook

The blog post introduces the OpenAI Agents SDK's capabilities to rehearse database changes, specifically focusing on a loyalty tier migration scenario. It highlights the importance of validating SQL statements against defined conditions, ensuring the correct row is copied. The SchemaFlow tool checks the migration request against a mapping specification and rehearses the changes on a PostgreSQL instance. Key announcements include a step-by-step guide on running the process using Python, verifying SQL against a disposable database while ensuring data integrity through robust pre-checks and rollbacks. Users can also engage the Agents SDK to analyze and execute requests dynamically. The collaboration between OpenAI and Altimetrik is acknowledged, emphasizing the collective effort in developing SchemaFlow. For further practical guidance, links to relevant resources and scripts are provided throughout the article.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/temporal_agents_with_knowledge_graphs/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the retrieval of historical financial data using a knowledge graph, specifically focusing on AMD’s EPYC launch. It provides a detailed walkthrough demonstrating how queries on different dates yield varying results. The article outlines instructions for local execution using Python 3.14 and the `uv` framework, indicating that the initial run installs necessary dependencies without requiring database access. Additionally, it describes a live extraction command that triggers API calls and highlights the potential for incurred charges. The post also emphasizes the importance of inspecting evidence, maintaining source integrity, and running tests, including CI checks for code quality and functionality. Overall, this guide serves as a resource for implementing temporal agents that leverage knowledge graphs for historical data analysis.

---

### [temporal_agents.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/partners/temporal_agents_with_knowledge_graphs/temporal_agents.md)
**Source:** openai/openai-cookbook

The blog post introduces a time-aware knowledge graph system for analyzing financial data, specifically focusing on a company's long-term debt changes over two quarters. It highlights the importance of temporal context when querying data, demonstrating how reports can change overnight and affect results based on the timing of data retrieval. The post includes a practical example using Python to build a graph from earnings call excerpts while describing methodologies for fact extraction and source citation. It emphasizes the need to separate events from reporting timelines and preserve historical data integrity. The potential for regression testing to validate the graph's accuracy is also discussed, alongside contributions from OpenAI and collaborators. Overall, the post illustrates advancements in accurately handling time-sensitive financial information within knowledge graphs.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/prompting/personalities/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a guide for comparing four different prompt personalities using the OpenAI Python SDK. Users can run tests with a fictional travel question by executing a Python script (`compare.py`) in a specified environment without needing API access initially. The script allows for both a preview of the prompt outputs and a live run that sends requests to the Responses API, comparing the results of the personalities labeled as "professional," "efficient," "fact-based," and "exploratory." The live run incurs charges for each request, and users are advised to handle their API keys securely. The post emphasizes maintaining the sample with necessary tests and checks, suggesting ongoing monitoring of changes to the model or instructions as well.

---

### [prompt_personalities.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/prompting/prompt_personalities.md)
**Source:** openai/openai-cookbook

The blog post discusses utilizing the OpenAI Responses API to shape an agent's responses according to different personality styles while maintaining factual integrity. It presents a practical exercise where users compare how four distinct response styles handle a reimbursement inquiry regarding a fictional travel policy. The styles explored include Professional, Efficient, Fact-based, and Exploratory, each with specific instructions on delivering the necessary information effectively. The post emphasizes the importance of separating factual content from stylistic choices and provides technical guidance on implementing the comparison using Python. Users are encouraged to evaluate which style best suits their application by testing typical questions and tracking both factual accuracy and style preferences.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/responses/run_budget/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of a spending controller for support ticket responses using a Python script. The controller generates a draft response for a fictional order, calculates the estimated cost, and blocks additional attempts after the initial draft. Key features include running the script offline using Python 3.14, checking API pricing, and executing live requests with a predefined budget for token usage. The post highlights specific token costs as of December 23, 2026, and details the command structure required to run the script. It also emphasizes the importance of ensuring environmental variables like `OPENAI_API_KEY` are correctly set and provides instructions for testing and linting the code. The sample is positioned for ongoing maintenance, with a pending review date and maintainer.

---

### [skills_in_api.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/skills_in_api.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of a CSV analysis skill using a hosted shell, specifically designed for executing repeatable tasks on CSV files, such as counting missing values and summarizing numeric columns. A skill is defined as a structured directory containing necessary instructions and files to automate these tasks. The example provided outlines the setup process, including the creation of a ZIP package comprising a script (`run.py`), an assets directory, and a documentation file (`SKILL.md`). 

Additionally, it emphasizes establishing expected results, mounting specific skill versions for consistency, and verifying outputs efficiently. The operational best practices encourage designing the script as a robust command-line program with explicit inputs and outputs. These enhancements aim to facilitate seamless integration and ensure reliable data analysis workflows.

---

### [deep_research_openai_agents.md](https://github.com/openai/openai-cookbook/blob/6e7499e32bd0be2b7b37d9f884ad5c7f081853e1/examples/vector_databases/oracle_db/deep_research_openai_agents.md)
**Source:** openai/openai-cookbook

The blog post introduces the integration of Oracle AI Agent Memory with the OpenAI Agents SDK, facilitating long-term memory in AI agents. It highlights the necessity for AI systems to retain durable findings and context across sessions, allowing for continuity in workflows, particularly in deep research applications. The post illustrates a practical implementation using a genomics research agent that utilizes Tavily for live web searches while storing session history and durable findings in the Oracle AI Database. Key features include the distinction between short-term session memory and long-term memory, emphasizing the curated, reusable nature of durable findings. The framework permits seamless memory continuity by allowing agents to recall past research even after new sessions. Important insights include the necessity of structured instructions for the agent’s memory usage, safe schema management options, and the operational modes of AI applications. This integration supports efficient, memory-aware interactions in agent-based tasks.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/7c2d82f82b9c8927f59cd88ce2ca96165e374bfb/examples/chatgpt/daily_usage_limits/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the new feature for managing usage budgets in ChatGPT Enterprise and Edu, allowing updates on a more flexible schedule—hourly, daily, or weekly—through the ChatGPT Admin API. Previously, usage limits reset monthly, which could lead to premature exhaustion of credits. By implementing a planned release of credits or monetary amounts, users can better manage their consumption throughout the month. The post also offers a runnable Node.js program and an interactive calculator to assist admins in testing and configuring these new options. Configuration examples demonstrate how to allocate budget across different user roles while supporting both credits and US dollar units. The implementation can be conducted locally or in managed environments, promoting effective usage tracking and adjustments based on user activity. The article emphasizes preparing a reviewed enrollment and managing ongoing budgets effectively.

---

### [get-started.md](https://github.com/openai/openai-cookbook/blob/7c2d82f82b9c8927f59cd88ce2ca96165e374bfb/examples/chatgpt/daily_usage_limits/docs/get-started.md)
**Source:** openai/openai-cookbook

The blog post outlines the setup of a ChatGPT usage-budget pilot utilizing a starter kit that facilitates weekly release plans based on fictional examples. It provides detailed instructions for downloading a ZIP file, exploring budgets in various operating systems, and running examples using Node.js. Users can choose between credits or US dollars, with predefined monthly limits and schedules.

Key functionalities include simulating budget adjustments and handling interruptions during updates. The post encourages using the Codex app for assistance in configuring the environment and provides guidance for using managed environments. To establish a pilot, users should confirm their workspace’s billing unit and select a small group for initial testing. Ongoing management can utilize cloud services with monitoring features, ensuring smooth transitions into subsequent budget periods.

---

### [verification.md](https://github.com/openai/openai-cookbook/blob/7c2d82f82b9c8927f59cd88ce2ca96165e374bfb/examples/chatgpt/daily_usage_limits/docs/verification.md)
**Source:** openai/openai-cookbook

The blog post outlines the testing framework for the Validate usage-budget example, emphasizing compatibility across Windows, macOS, and Linux with Node.js versions 24 and 26. It details 32 testing combinations involving policy, interval, cohort, and unit, utilizing simulated data to validate functionality without direct interaction with external services.

Key features include:
- Execution of controller tests, credit and dollar demonstrations, AWS runtime, and credential runner tests through specified Node.js commands.
- Verification of a browser calculator’s functionality through TypeScript checks and Vite build comparisons.
- A starter ZIP file containing essential source and test data, minus sensitive information.
- Clear instructions for rebuilding the starter ZIP and conducting live acceptance tests in AWS, including verifying workspace connections and behavior limits.

The focus is on ensuring comprehensive testing and validation processes to prepare for reliable deployment.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/7c2d82f82b9c8927f59cd88ce2ca96165e374bfb/examples/chatgpt/daily_usage_limits/scripts/README.md)
**Source:** openai/openai-cookbook

The blog post provides instructions for verifying usage budgets and running local simulations using Node.js. It outlines the steps to execute the `verify` command, which type-checks TypeScript code, conducts packaging tests, and validates existing ZIP files without modifications. Users are advised to rebuild and verify the offline HTML if any changes are made to the calculator. Additionally, it describes how to run local simulations using fictional accounts with Node.js 24 or later, requiring no Admin API key or npm installation. Successful execution of the demos will conclude with a confirmation message indicating that all simulated states remained in memory. For thorough release validation, users should verify the extracted starter files.

---

### [AGENTS.md](https://github.com/openai/openai-cookbook/blob/54c4de30b7f7a71d5da1c1d9760b7d8c04319615/AGENTS.md)
**Source:** openai/openai-cookbook

The blog post outlines the repository guidelines for organizing OpenAI API cookbooks. Key announcements include project structure specifications, emphasizing the separation of notebooks, Python scripts, and articles into designated folders. Contributors are urged to keep examples independent and adhere to PEP 8 coding standards, ensuring proper documentation and environment management.

The post highlights the importance of testing and validation protocols, such as using `uv` for environment management and `Ruff` for linting. Additionally, guidelines for committing changes and pull requests are provided, stressing the need to maintain metadata consistency and ensure proper documentation of environment variables.

Recent findings emphasize best practices for handling virtual environments, resolving module import issues, and ensuring data integrity in evaluation processes. Overall, the guidelines aim to enhance code quality and streamline collaboration within the OpenAI API community.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/54c4de30b7f7a71d5da1c1d9760b7d8c04319615/examples/audio/duplex_voice_agent_evaluation/README.md)
**Source:** openai/openai-cookbook

The blog post introduces three evaluation harnesses designed for the GPT Live voice assistant, each focusing on different interaction styles: 

1. **CRAWL** - Evaluates synthetic single-turn requests.
2. **WALK** - Assesses recorded single-turn requests.
3. **RUN** - Simulates multi-turn conversations.

Each harness independently measures task completion, tool usage, and interaction quality. The RUN module features a continuous dialogue with a simulated caller, enhancing realism in conversation dynamics. The post outlines the setup process, evaluation criteria, dataset requirements for different modules, and allows users to choose configurations and implementation modes for customized assessments. The common evaluation strategy supports various audio sources and complexities, contributing to comprehensive analyses of voice agent performance. Furthermore, guidelines for running evaluations and specific scenarios are provided to ensure effective application of the harnesses.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/54c4de30b7f7a71d5da1c1d9760b7d8c04319615/examples/audio/duplex_voice_agent_evaluation/run_harness/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the RUN harness, a tool designed for evaluating GPT Live voice agents through simulated full-duplex conversations. It allows for testing the assistant's ability to manage interactive dialogues, handle tasks, ask for clarifications, remember user preferences, and effectively manage interruptions. The evaluation can be customized with different scenarios and assistant implementations. The RUN package offers various features, including a detailed evaluation output comprising conversation audio, transcripts, and diagnostics. It supports interactive visualization of conversations, providing insights into audio synchronization and response timings. Additionally, the harness supports offline verification and customizable audio realism conditions to simulate various environments. Users can initiate evaluations with specific commands, enabling flexibility in scenarios and assistant configurations. Overall, RUN enhances the assessment of voice AI interactions, ensuring they meet user requirements effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/085525c3ee47f542996469ffe4f9df1ee07d2ca0/examples/agents_sdk/deployment_manager/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Agents SDK Deployment Manager, enabling users to run demo projects locally and inspect traces through a web interface. Key prerequisites include Python 3.12+, Node.js 26+, Docker, and necessary system tools. The manager is executed via straightforward commands, allowing users to deploy trusted applications while managing environmental credentials. Features include local app deployment, real-time logging, and a built-in trace capturing system for monitoring app runs. Users can explore various deployment components, view logs and traces, and check system metrics using an intuitive UI. The platform ensures safe operation with health checks and provides a clear contract for app preparation. Overall, the manager facilitates streamlined development, testing, and observability for Agents SDK applications.

---

### [voice_agent_evaluation.md](https://github.com/openai/openai-cookbook/blob/69070df1f175e70b402df43ce0de7c936c565351/examples/audio/voice_agent_evaluation.md)
**Source:** openai/openai-cookbook

The blog post presents a comprehensive evaluation guide for GPT-Live, a voice agent designed for continuous conversation and task execution. It highlights that evaluating the agent requires assessing not just final responses but the entire process from spoken intent to task completion. Three evaluation modes are introduced: **CRAWL** (controlled, single-turn requests using synthetic audio), **WALK** (real audio for single-turn tests), and **RUN** (simulated continuous multi-turn conversations). This systematic approach allows testers to isolate various complexities in audio quality and task execution. The guide emphasizes the importance of distinguishing between audio interaction quality and task reasoning quality, providing metrics to assess each component. Additionally, it includes a framework for reporting performance using both deterministic and subjective evaluations, ensuring a robust assessment of GPT-Live's conversational ability and task performance across various scenarios. For implementation details, readers are directed to an evaluation harness repository on GitHub.

---

### [Using_Azure_Functions_and_Microsoft_Graph_to_Query_SharePoint.md](https://github.com/openai/openai-cookbook/blob/3f42c0dd62aabcf23447b448a2bf02d2a838becc/examples/chatgpt/sharepoint_azure_function/Using_Azure_Functions_and_Microsoft_Graph_to_Query_SharePoint.md)
**Source:** openai/openai-cookbook

The blog post details a solution that integrates Azure Functions with the Microsoft Graph API to enable ChatGPT to search for and interact with files within Office 365 and SharePoint. Two primary solutions are provided:

1. **Solution 1**: This approach sends file contents as a base64 encoded string to ChatGPT, allowing the AI to handle the file as if it were uploaded directly. It supports a wider variety of file types, adhering to set limits for file size and count.

2. **Solution 2**: This option extracts text from files and sends relevant passages back to ChatGPT, which is useful for larger documents. 

Key features include user-specific file searches based on questions, automated token exchanges for Microsoft Graph authentication, and detailed instructions on local setup, deployment, and testing processes. The solutions are customizable to target specific file types or SharePoint sites as per user requirements.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2efbb4add694afd60d1aaa1f76ec50ca2db1168/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a detailed guide for building a private flight assistant using the OpenAI Agents SDK and Amazon Bedrock AgentCore. The example project, **Eliza Airlines**, showcases how developers can connect ChatGPT to a workflow that leverages Amazon Bedrock's capabilities to search flight statuses without booking or modifying any reservations.

Key features covered include the integration of the Model Context Protocol (MCP) for tool discovery, utilization of a widget for displaying validated results, and the tracing of operations for performance evaluation. The setup requires a range of preconditions, including valid AWS credentials, necessary permissions, and environment configurations.

Additionally, the post describes paths for deployment—either through a local agent or an existing AgentCore Runtime—and outlines required software installations and configurations. It emphasizes observability and telemetry aspects as essential for monitoring and evaluating agent performance.

---

### [aws-iam.md](https://github.com/openai/openai-cookbook/blob/a2efbb4add694afd60d1aaa1f76ec50ca2db1168/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/docs/aws-iam.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of AWS IAM roles and permissions for Amazon Bedrock AgentCore. It highlights the provision for developers to access an existing AgentCore Runtime with invoke-only capabilities, without needing to manage AWS infrastructure. Key features include specific IAM policies for telemetry publishing and observability diagnostics, emphasizing that these policies serve as guidance rather than production-ready templates. 

The document outlines the setup process for developers, administrator roles, and optional evaluation roles, detailing required configurations and the necessary AWS CLI settings. It also mentions that evaluation permissions should be limited to dedicated roles to uphold security protocols. The post concludes by advising that the deployment of Runtimes should adhere to established AWS best practices, ensuring limited permissions are assigned to specific identities within the AWS environment.

---

### [openai-agentkit-cookbook.md](https://github.com/openai/openai-cookbook/blob/a2efbb4add694afd60d1aaa1f76ec50ca2db1168/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/docs/openai-agentkit-cookbook.md)
**Source:** openai/openai-cookbook

The blog post outlines a comprehensive guide for building a ChatGPT plugin using the OpenAI Agents SDK in conjunction with Amazon Bedrock’s AgentCore. Key features include a locally hosted MCP adapter that communicates with OpenAI’s Secure MCP Tunnel, allowing for the implementation and invocation of a Python agent utilizing Amazon Bedrock's endpoints. The architecture supports two operational modes: a default local mode for development without requiring cloud deployment and an optional deployed mode using an existing AgentCore Runtime.

Further, the guide details how to install, configure, and run tools such as `search_flights`, `get_upcoming_status`, and `get_live_status`. It also explains tracing, evaluation paths, and the importance of maintaining strict action-specific schemas for enterprise applications. Lastly, it emphasizes that successful private testing does not equate to public release readiness.

---

### [chatgpt_agents_sdk_aws_agentcore_cookbook.md](https://github.com/openai/openai-cookbook/blob/a2efbb4add694afd60d1aaa1f76ec50ca2db1168/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/notebooks/chatgpt_agents_sdk_aws_agentcore_cookbook.md)
**Source:** openai/openai-cookbook

The blog post provides a detailed guide for building a ChatGPT plugin using the OpenAI Agents SDK and Amazon Bedrock, specifically through a fictional flight assistant for Eliza Airlines. Key features include:

- Exposing read-only tools to ChatGPT, validating inputs and outputs.
- Connecting a private tool server via OpenAI Secure MCP Tunnel.
- Running an Agents SDK workflow backed by an Amazon Bedrock model and displaying the results in a ChatGPT widget.
- Local checks that eliminate the need for cloud credentials and facilitate integration testing.
  
The post emphasizes the use of a structured Model Context Protocol for tool discovery and invocation, as well as the optional use of Amazon's managed AgentCore Runtime for more extensive deployments. Additionally, it addresses prerequisites, dependency management, and testing frameworks, along with a conclusion on adapting the example for real-world applications. Overall, the guide serves as a comprehensive resource for developers looking to leverage AI in flight management tools.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/342de6870a50cfb9a3a494e3bd88e015ee01df59/examples/voice_solutions/realtime_translation_guide/livekit-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a LiveKit Realtime Translation Demo utilizing Next.js 16, enabling video communication with per-listener OpenAI translations. It outlines the setup process, requiring Node.js 26 and specific LiveKit and OpenAI credentials, while emphasizing best practices for security.

To run the demo, users start a local URL in two browser windows, join a meeting with unique names, and select Spanish translation in the listener's window. A verification procedure is provided, which includes running React render tests, lint checks, and translating client secret requests.

Additionally, offline browser tests simulate errors and verify functionality without the need for physical devices. This demo showcases the integration of LiveKit and OpenAI for real-time audio translations, enhancing accessibility in multilingual communications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/2bb5d0cf91d21b17149f7930da7b34e849b2808e/examples/voice_solutions/realtime_translation_guide/browser-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post announces a new feature that enables real-time audio translation in browser tabs using a local server and OpenAI's Realtime API. Users can play an English audio recording in one Chrome tab while receiving Spanish audio translation and live captions in another tab. The process involves setting up a React app, configuring the OpenAI API key, and managing audio settings. The post details steps for local usage, including installation and commands to run the server. It describes the connection mechanism between client and server and includes setup for testing and verification procedures using Node.js. Additionally, it highlights how to monitor translation sessions and customize language settings for different audio inputs. The feature is aimed at enhancing accessibility and multilingual communication.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/48d5a4f2c714bbbf5955b51463b32ca71133e34b/examples/agents_api/apps/document_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a new feature for bulk invoice and contract review using a `gpt-6-luna` agent and the Agents API. This system allows coordination of multiple specialist subagents for efficient document processing, utilizing a shared accounts-payable policy. Key features include the ability to mount documents, delegate reviews, and generate individual reports alongside a consolidated summary, all while leaving approval decisions to a human.

The implementation requires Python 3.14+, a self-hosted Docker environment, and specific API keys. The process includes setting up a workspace, running a review session, and validating output reports. The post emphasizes the importance of human oversight in the final decision-making process, pointing out that while the agent can provide recommendations, it cannot autonomously approve payments or contracts. Overall, this feature streamlines the review process and enhances workflow efficiency in financial operations.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/48d5a4f2c714bbbf5955b51463b32ca71133e34b/examples/agents_api/apps/sev_bot/README.md)
**Source:** openai/openai-cookbook

The blog post details the development of an SRE (Site Reliability Engineering) agent designed to facilitate incident response. Key features include initiating an investigation upon receiving an incident alert via a Slack thread, analyzing production telemetry, GitHub activity, and AWS infrastructure, and requesting rollback approvals from team responders using the Agents API. 

To implement this system, a development environment with Python 3.14+, Docker, and integrated tools like Slack, PagerDuty, and GitHub are required. The agent manages alert deduplication, responder permissions, and historical records, while conducting investigations in a persistent session. Key instructions for configuring the Slack bot and managing webhook connections are provided. The post concludes with guidance on implementing the agent and connecting it with AWS and GitHub, enabling streamlined incident management.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/48d5a4f2c714bbbf5955b51463b32ca71133e34b/examples/agents_api/apps/slack_bot/README.md)
**Source:** openai/openai-cookbook

The blog post outlines how to build a Slack bot utilizing the Agents API to facilitate various tasks, including searching conversations and preparing GitHub pull requests. Key features include creating isolated sessions for each Slack thread, enabling the bot to continue investigations seamlessly. 

To set up, developers need Python 3.14+, a self-hosted Docker or third-party sandbox, and an OpenAI API key. The bot needs to be integrated into a Slack workspace with proper OAuth tokens. Once set up, users can tag the bot in Slack to perform tasks, with replies managed within the same session. 

The post also details how to connect shared workplace tools like Notion, Google Drive, and GitHub, managing access tokens securely. Overall, it provides a comprehensive guide for implementing a functional bot that can enhance productivity within Slack environments.

---

### [Philosophical_Quotes_AstraPy.ipynb](https://github.com/openai/openai-cookbook/blob/4f43e62e4991493e79aac2c5d764a357664253f5/examples/vector_databases/cassandra_astradb/Philosophical_Quotes_AstraPy.ipynb)
**Source:** openai/openai-cookbook

The blog post provides a detailed quickstart guide for building a "philosophy quote finder & generator" using OpenAI’s vector embeddings and DataStax’s Astra DB. Key components include setting up the Astra database, creating a vector collection for quotes, and integrating OpenAI's API to generate and search for quotes. 

The process involves indexing quotes as embedding vectors, allowing for semantic search based on content similarity. Users can search for quotes similar to a given input or generate new quotes based on existing examples. Functions for both searching and generating quotes are included, and a demonstration of the functionality highlights the practical applications of vector embeddings and language models in extracting and creating philosophical content. The guide concludes with instructions for cleaning up resources used during the demo.

---

### [whisper.ipynb](https://github.com/openai/openai-cookbook/blob/ec6d92b13e7ce2c8499ec3689e4eb20c745bf793/examples/azure/whisper.ipynb)
**Source:** openai/openai-cookbook

The blog post provides a detailed guide on using the Azure OpenAI Whisper model for transcribing audio files. Key highlights include:

1. **Setup Requirements**: Users need to install the `uv` package and required dependencies, including `openai` and `python-dotenv`.

2. **Authentication Options**: The Azure OpenAI service supports two authentication methods: API keys and Azure Active Directory (AAD) tokens. The post outlines how to configure both, recommending the use of AAD for better token management.

3. **Model Deployment**: Users are instructed to deploy the `whisper-1` model via the Azure portal, specifying the deployment name for coding purposes.

4. **Audio Transcription Process**: The guide details how to retrieve sample audio files and utilize the `client.audio.transcriptions.create` method to process these files.

The content concludes with a code snippet demonstrating the transcription of a sample audio file.

---

### [secure_quality_gitlab.md](https://github.com/openai/openai-cookbook/blob/5d8da6093df8547cddc89c7a1fa7106d6570078b/examples/codex/secure_quality_gitlab.md)
**Source:** openai/openai-cookbook

The blog post discusses the integration of OpenAI's Codex CLI into GitLab pipelines to enhance code quality and security checks. Key announcements include the deprecation of the `--full-auto` flag and recommendations for using Codex in a non-interactive mode. The Codex CLI, an open-source tool, enables automatic generation of GitLab-compliant CodeClimate JSON reports for code quality and actionable remediation for security vulnerabilities by consolidating and ranking existing SAST results.

The article provides examples of how to implement Codex CLI into CI/CD jobs, outlining the prerequisites and detailing the configuration required. It emphasizes how this approach allows for context-aware analysis and prioritization of findings, empowering developers with immediate, actionable insights, thereby improving the robustness and maintainability of production code.

---

### [SKILL.md](https://github.com/openai/openai-cookbook/blob/22836d0c6c54c25241103da482cc075fd63647f7/.codex/skills/docs-editor/SKILL.md)
**Source:** openai/openai-cookbook

The blog post outlines the workflow for using the OpenAI Cookbook docs editor to review and edit documentation for technical accuracy and clarity. Key points include the importance of maintaining the author's intent while reviewing only specified content, and protecting the integrity of notebook code cells during editorial reviews. The process emphasizes a structured review approach categorized by priority levels (P0 to P3), with a focus on correcting factual issues, misleading instructions, and improving readability. Editors are advised to make minimal and reversible changes and validate results using repository scripts. Finally, reviewers are instructed to document their findings and validation processes systematically.

---

### [sample-catalog.md](https://github.com/openai/openai-cookbook/blob/22836d0c6c54c25241103da482cc075fd63647f7/.github/sample-catalog.md)
**Source:** openai/openai-cookbook

The blog post outlines the maintenance catalog for tracking maintenance evidence of code samples. Key announcements include the introduction of a structured format requiring unique entries per example and the specification of primary runnable files. Developers are instructed to document dependencies, model IDs, and test files while maintaining the catalog's initial stage as "candidate" until all requirements are met and a review is conducted. The post emphasizes a triage process for weekly reports, highlighting the importance of monitoring overdue reviews and model shutdown dates. Additionally, there is guidance on adding offline coverage for Python samples, ensuring proper documentation, and specifying runtime details. Overall, the post provides a comprehensive framework for maintaining and reviewing code samples effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/22836d0c6c54c25241103da482cc075fd63647f7/examples/codex/reporting_parity/README.md)
**Source:** openai/openai-cookbook

The blog post details the use of Codex for reporting migration, focusing on a runnable exercise titled "Modernizing your codebase with Codex." It provides a step-by-step guide to run offline checks using a Python script (`report.py`) that requires only the standard library and no external dependencies. The exercise involves comparing various decimal rounding methods across accounts, demonstrating potential discrepancies in output formats. 

Users can execute a live diagnosis via the Codex CLI with specific commands, which assesses account matching while adhering to legacy formatting rules. It emphasizes error handling based on exit statuses. Additionally, the post outlines maintenance procedures, including running tests and code linting with Ruff, to ensure code quality throughout development. Regular updates and re-evaluations of the model or data are recommended for ongoing accuracy and performance.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/22836d0c6c54c25241103da482cc075fd63647f7/examples/codex/workflow_review/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a procedural guide for reviewing a Codex plan prior to file writing, specifically focusing on a four-phase to-do list application model. Key steps include starting offline with a Python 3.14 environment to check a proposal, which demonstrates error conditions if essential files are missing. The live correction process involves executing commands via a signed Codex CLI that operates in a sandbox environment. The output is validated against expected paths, ensuring that necessary paths are present without duplications, though it does not verify file contents. Additionally, it emphasizes the importance of running unit tests and linter checks to maintain code quality in CI processes. The procedure highlights the need for a maintainer and review date for the Python candidate.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/9bfdebad6b7ddd07493c8e141ba7169837046c46/README.md)
**Source:** openai/openai-cookbook

The OpenAI Cookbook has been updated to offer a comprehensive set of runnable examples and guides for using the OpenAI API, primarily in Python but applicable in other languages as well. Users can easily run a customer support routing example without an API key using the command line tool, `uv`. The Cookbook includes documentation for each example, detailing dependencies and operational steps. Additionally, an archive of historical recipes is available, featuring outdated content. Contributors are encouraged to utilize the provided guides for setup, linting, and type checking. For further exploration, related resources and a registry of recipes are accessible. The Cookbook is licensed under the MIT License.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/241681f7be018ab4f0a05cd645de3325c7bc33ee/examples/evals/realtime_evals/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the evaluation process for a Realtime voice agent using a fictional support call scenario. Key features include the ability to replay recordings, assess the accuracy of the assistant's order requests, and utilize the Realtime Eval Guide for selecting datasets and interpreting results. It details methods for offline data validation with Python 3.12+, installation instructions, and running evaluation commands without an API key.

Different test runners are highlighted—Crawl, Walk, and Run—each focusing on unique aspects of the voice agent’s performance. The article emphasizes utilizing specific parameters for validation and inspection of runs, including score interpretation, failure analysis, and the importance of trusted local results. Additionally, it offers guidance on local testing and visualization tools to analyze collected data efficiently.

---

### [run-locally-ollama.md](https://github.com/openai/openai-cookbook/blob/d1a307ee0ac6fbd328a3b17ff76724a9bde800a1/articles/gpt-oss/run-locally-ollama.md)
**Source:** openai/openai-cookbook

The blog post provides a detailed guide on how to run OpenAI's gpt-oss models locally using the Ollama platform. Key features include the ability to interact with models via terminal or Python, with hardware requirements specified for two models: `gpt-oss:20b` requiring 16 GB of memory and `gpt-oss:120b` necessitating a GPU with 80 GB of VRAM. Instructions for setup involve installing Ollama, pulling the desired model, and initiating chat sessions. The post also explains using the OpenAI-compatible API for chat completions and integrating responses with the Python Agents SDK. Finally, it includes examples for tool requests and responses, showcasing how to handle conversation contexts and asynchronous operations with an agent model.

---

### [build-your-own-fact-checker-cerebras.md](https://github.com/openai/openai-cookbook/blob/9032623df14e698091bb60a21d71b6c6a4680a3a/articles/gpt-oss/build-your-own-fact-checker-cerebras.md)
**Source:** openai/openai-cookbook

The blog post outlines a guide for building a fact-checker using gpt-oss-120b in conjunction with Cerebras and Parallel for evidence sourcing and article extraction. It begins with instructions for running an example locally using Python, providing a command to execute a fact-checking script. The example demonstrates processing claims against a NASA source, showcasing the importance of context in determining verdicts.

Users can check public texts or URLs by setting relevant API keys and running commands that limit the number of claims processed. The process involves extracting claims, conducting independent searches, and reviewing sources to validate verdicts, emphasizing caution with untrusted inputs. The post concludes with acknowledgments to contributors from OpenAI and partner organizations. For further details, readers can access the complete guide through the provided link.

---

### [workspace-agents-api-trigger.md](https://github.com/openai/openai-cookbook/blob/9032623df14e698091bb60a21d71b6c6a4680a3a/examples/chatgpt/workspace_agents/workspace-agents-api-trigger.md)
**Source:** openai/openai-cookbook

The blog post announces the integration of Workspace Agents with API triggers in ChatGPT, allowing teams to initiate repeatable workflows directly from external systems. Users can send source events to trigger these workflows asynchronously, which are managed using the agent’s predefined instructions and app permissions. The integration is demonstrated with a Python example, illustrating how to configure and execute an API call to run a Workspace Agent.

Key prerequisites include enabled Workspace Agents, proper permissions, and a designated output destination. The post emphasizes error handling, with various HTTP response statuses indicating different states of execution. Additionally, it offers guidance on when to use this API trigger pattern, noting its suitability for scenarios where a non-technical owner devises workflows that begin from outside ChatGPT.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/9032623df14e698091bb60a21d71b6c6a4680a3a/examples/partners/AWS/controlled_agentic_commerce_with_agentcore_payments/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of an AI agent capable of making API payments using Amazon Bedrock AgentCore Payments. It details an application example utilizing the OpenAI Agents SDK to fetch supplier reports, manage payment limits, and secure approval processes. The integration involves a connected AWS testnet workflow, with specific emphasis on the x402 payment flow, which establishes payment requirements through a `402 Payment Required` response mechanism.

Key findings include the execution of a successful paid test run that confirmed proper handling of payment sessions, a synthetic payment proof creation, and compliance with specified control boundaries. The blog also highlights the importance of security measures and configuration requirements for running the application both locally and in a test environment. Overall, it serves as a guideline for developers aiming to leverage AI-driven payment capabilities within their applications.

---

### [controlled_agentic_commerce.md](https://github.com/openai/openai-cookbook/blob/9032623df14e698091bb60a21d71b6c6a4680a3a/examples/partners/AWS/controlled_agentic_commerce_with_agentcore_payments/controlled_agentic_commerce.md)
**Source:** openai/openai-cookbook

The blog post discusses the integration of AI agents with payment infrastructure through Amazon Bedrock AgentCore Payments. It highlights how AI agents can request paid resources securely, maintaining application control over financial transactions. Key features include the defined roles of AI agents, application oversight, AgentCore Payments, and external paid APIs.

The article outlines a local simulation where a procurement agent uses a synthetic payment to request supplier information, documenting approval processes and spending limits. The workflow, powered by the OpenAI Agents SDK, ensures transactions adhere to predefined criteria before proceeding with payments.

An example demonstrates how agents can manage purchases securely while a connected AWS testnet workflow illustrates broader application potential. The blog emphasizes the importance of structured payment workflows for various paid services, enabling efficient, controlled transactions without compromising security.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/9032623df14e698091bb60a21d71b6c6a4680a3a/examples/partners/AWS/prior_authorization_agentcore/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of the Prior Authorization AgentCore support code, highlighting its structural components. It emphasizes the utility of the `knowledge_base.py` module, which manages the Bedrock Managed Knowledge Base along with the S3 connector and service-managed embedding configurations. Additionally, it outlines the functionality of the `runtime_source` directory, which encompasses the entire Python application and package manifest used for validation, packaging, and deployment to the Amazon Bedrock AgentCore Runtime. The retrieval module is designed to incorporate policy metadata filters prior to conducting managed hybrid searches and managed reranking, enhancing the overall search efficiency.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/9032623df14e698091bb60a21d71b6c6a4680a3a/examples/vector_databases/oracle_db/README.md)
**Source:** openai/openai-cookbook

The blog post discusses examples of integrating OpenAI with Oracle AI Database for enhanced semantic search capabilities through vector search and durable memory. Key components outlined include a deep-research agent setup using the OpenAI Agents SDK, an Oracle-backed session persistence system, and a demonstration of semantic search with LangChain and OpenAI embeddings. The notebook facilitates practical workflows for developers by illustrating the integration of Oracle’s vector database with LangChain, emphasizing reduced infrastructure complexity and seamless access to vector operations through SQL. Readers will learn to connect to Oracle AI Database, configure embeddings, run vector similarity searches, and adapt these techniques for larger applications. The focus is on leveraging existing Oracle databases for streamlined retrieval processes within broader enterprise applications, providing a foundation for future enhancements in semantic retrieval systems.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/5db9963788c36ea0cbf7ce500a4a312b9ca8dd93/examples/agents_api/apps/github_issues/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a workflow for utilizing the Agents API to automate investigations of GitHub issues. When a new issue is created, an agent reproduces the problem in a secured sandbox environment and posts a comprehensive report back to GitHub. Key components for implementation include the requirement for Python 3.14+, a sandbox (self-hosted Docker or a third-party provider), and specific OpenAI and GitHub API keys. The process involves setting up the environment, executing a test investigation, and connecting to a real GitHub repository via webhooks. The agent inspects the code without making modifications, providing an investigation summary detailing the problem and proposed fixes. This automation aims to streamline issue resolution and enhance developer productivity by utilizing advanced AI capabilities.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/45f006a8e123cbf528200b77f5e317f83d3d4b28/examples/evals/realtime_evals/walk_harness/README.md)
**Source:** openai/openai-cookbook

The blog post details the process for replaying and comparing AI-generated call recordings to evaluate model changes. It introduces the bundled dataset in 8 kHz mono WAV format, which can be accessed without FFmpeg. Users are guided to complete an offline setup and run specific commands to send recordings to the `gpt-realtime-2.1` system, ensuring they keep results private and manage their directories appropriately. 

Additionally, it outlines how to supply custom recordings by modifying CSV columns, emphasizing compliance with permissions for storing files. The guide also includes instructions for generating a recording using FFmpeg, validating inputs, and managing outputs to maintain data integrity. Finally, users are advised on handling existing files and the option to overwrite them if necessary.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/1f175da7945bc495d278b329eb1cdd41fa24fa32/examples/voice_solutions/realtime_translation_guide/twilio-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a server-side demonstration for two-person phone translation using Twilio Media Streams and `gpt-realtime-translate`. Each participant dials a shared Twilio number and selects their preferred language, enabling real-time translation of conversations. 

Key features include:
- The server converts audio formats and manages translation sessions for each call.
- It supports offline testing via a Node.js setup without requiring Twilio accounts.
- Live translation tests can be conducted without actual phone lines.
- Twilio settings are configurable for public deployment, with detailed instructions on webhook configurations and session management.

A notable limitation is that the demo only delivers translated audio, which may result in silence if original language audio isn't processed. The call flow is meticulously detailed, ensuring clarity in setup and operation.

---

### [style-guide.md](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/.codex/skills/docs-editor/resources/style-guide.md)
**Source:** openai/openai-cookbook

The blog post outlines a detailed editorial checklist for contributors to the OpenAI Cookbook. It emphasizes writing for developers, requires clear identification of tasks, and expectations regarding technical accuracy. Key points include maintaining consistency in terminology and formatting, providing runnable examples along with prerequisites, and ensuring the integrity of notebook structures. Contributors are directed to use authoritative sources for verification and to keep prose concise, direct, and engaging. The post stresses the importance of descriptive links, appropriate metadata for publication, and a final review process to confirm that no essential content is altered inadvertently. This checklist serves as a comprehensive guide to enhance the quality and usability of the OpenAI Cookbook.

---

### [model-checks.md](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/.github/model-checks.md)
**Source:** openai/openai-cookbook

The blog post outlines a new feature for checking upcoming and past model and API shutdowns using a script (`check_models.py`). Users can run a specific command to identify models or APIs set to shut down within the next 30 days, with options to check for all upcoming shutdowns. The script analyzes various programming languages (Python, JavaScript, TypeScript) and file formats (Markdown, YAML, TOML, JSON) to detect references to deprecated models and APIs.

It details how to review matches against the API deprecations table for migration guidance. Additionally, it emphasizes the importance of documenting shutdowns by updating the model table and API shutdown records. The post concludes with instructions for testing the implemented rules using a unit test command.

---

### [build-your-own-fact-checker-cerebras.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/articles/gpt-oss/build-your-own-fact-checker-cerebras.ipynb)
**Source:** openai/openai-cookbook

The blog post outlines a comprehensive guide for building an automated content fact-checker using OpenAI's gpt-oss-120B model, integrated with Cerebras for low-latency inference and Parallel for web evidence retrieval. Key features include extracting claims from text or URLs, searching for evidence online, and evaluating the accuracy of these claims while providing structured verdicts (True, False, Uncertain) along with explanations and source citations. 

The guide details environment setup, API integrations, and code snippets for implementing each step of the fact-checking process, culminating in the ability to analyze entire articles or specific claims extracted from URLs. A live demo is also available for users to explore the functionality of this system.

---

### [fine-tune-transfomers.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/articles/gpt-oss/fine-tune-transfomers.ipynb)
**Source:** openai/openai-cookbook

This blog post highlights the fine-tuning of OpenAI's multilingual reasoning model, `openai/gpt-oss-20b`, using Hugging Face tools to enhance its reasoning capabilities across multiple languages. Key features include:

- The introduction of a new "reasoning language" system prompt that allows the model to generate responses in languages like English, Spanish, French, Italian, and German.
- The use of supervised fine-tuning with a multilingual reasoning dataset, `Multilingual-Thinking`, which expands the model's interpretability for users of under-represented languages.
- The implementation of Low-Rank Adaptation (LoRA) to efficiently fine-tune specific layers of the model, enabling it to generate coherent reasoning processes in the specified languages.
- Guidance on setup, dataset preparation, model configuration, and training process to achieve a functional multilingual reasoning AI capable of handling mixed-language queries.

The end goal is to improve the accessibility of AI reasoning capabilities across diverse linguistic landscapes.

---

### [run-transformers.md](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/articles/gpt-oss/run-transformers.md)
**Source:** openai/openai-cookbook

The blog post provides a comprehensive guide on using the Hugging Face Transformers library to run OpenAI's gpt-oss models (20 billion and 120 billion parameters). Key highlights include:

- **Model Selection**: The post outlines requirements for running **gpt-oss-20b** (approx. 16GB VRAM) suitable for consumer GPUs and **gpt-oss-120b** (≥60GB VRAM) ideal for high-performance setups.
- **Set-Up Instructions**: It details the installation of dependencies in a Python environment and guidance for enabling multi-GPU setups.
- **Serving Models**: Instructions are provided for creating an API endpoint using `transformers serve` and interacting with it via command line or HTTP requests.
- **Inference Methods**: The blog explains both high-level (`pipeline`) and low-level (`generate`) methods for model inference, including a chat template for structured messaging and advanced configurations for multi-GPU inference.

Additional insights on fine-tuning and integration with other libraries are included, making this a valuable resource for leveraging gpt-oss models effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/agents_api/sandboxes/digitalocean/webhook_managed/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the DigitalOcean Managed Agents Runtime Service (MARS) for managing webhooks in a sandbox environment, utilizing Firecracker microVMs. Key features include signature verification for session provisioning and automated pausing/resuming of idle sandboxes. Users must deploy a Python 3.11+ environment and configure an App Platform from a Git repository, ensuring proper dependencies and API token management. The integration with OpenAI requires specific environment variables and proper webhook registration to facilitate communication. The post provides detailed instructions on deployment, configuration, and cleanup, stressing the importance of keeping credentials secure and maintaining unique sandbox identifiers. Additionally, it highlights troubleshooting steps regarding potential errors during session controls and how to run the controller locally. Sandboxes persist state between uses but must be manually deleted alongside API sessions to fully clean up resources.

---

### [aws.md](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/chatgpt/daily_usage_limits/docs/aws.md)
**Source:** openai/openai-cookbook

The blog post outlines the deployment process for a serverless controller on AWS, utilizing services like EventBridge, Lambda, SQS, and DynamoDB for scheduled releases without relying on individual computers. Key components include a Lambda dispatcher, worker functions, and a messaging queue to manage task loads efficiently.

The process begins with setup requirements, including an AWS account and resources such as S3 and Secrets Manager. It covers installation via AWS CloudShell, testing the deployment kit, and preparing a disabled stack, ensuring that all actions are performed under strict security and logging controls.

Key configuration parameters manage processing capacity, with recommended settings outlined. The post emphasizes verifying connection access, recording receipts without accessing the Admin API, and preparing budget limits through rehearsal scripts before transitioning to a live environment, while maintaining strict access and deployment controls throughout the process.

---

### [workspace-agents-api-trigger.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/chatgpt/workspace_agents/workspace-agents-api-trigger.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses the integration of Workspace Agents with API triggers in ChatGPT, enabling teams to automate workflows from external systems. Users can save workflows that include tasks like instructions, context, and output handling within ChatGPT. Key features include asynchronous runs initiated via an API trigger, allowing for external events to activate saved workflows. 

To implement this, users must prepare by enabling Workspace Agents, setting app permissions, and creating an API channel with a specific trigger ID. The post outlines steps for configuring a Workspace Agent, connecting to an output destination, and sending source events to trigger actions. Key instructions are provided for writing agent responses, approval mechanisms, and handling potential API errors effectively. Overall, this facilitates efficient task management in diverse environments.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/evals/realtime_evals/results_viewer/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a Streamlit application designed for exploring saved realtime evaluation runs from various harnesses (crawl, walk, and run) and bootstrap-generated evaluation folders. The app automatically discovers relevant run directories and offers a Comparison View for summary metric comparison across multiple runs and a Run Viewer for detailed inspection of individual runs. Key features include viewing metrics in `results.csv`, audio artifacts, event logs, and simulation transcripts. To run the app locally, users need to install required dependencies and start the viewer via terminal commands. The application expects specific files, namely `summary.json` and `results.csv`, within the saved run directories, and it supports recursive discovery of nested result directories.

---

### [chatgpt_agents_sdk_aws_agentcore_cookbook.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/notebooks/chatgpt_agents_sdk_aws_agentcore_cookbook.ipynb)
**Source:** openai/openai-cookbook

The blog post details the process of building a private flight assistant using the OpenAI Agents SDK and Amazon Bedrock. The fictional airline, Eliza Airlines, serves as a case study to illustrate the capabilities of the integration. Key takeaways include:

- **Tool Integration**: Developers will learn to expose read-only tools to ChatGPT, connect a private server through OpenAI's Secure MCP Tunnel, and run workflows using Bedrock models, displaying results in a ChatGPT widget.
- **Local Testing**: The guide emphasizes local inspections and evaluations before engaging with cloud components, ensuring no cloud credentials are needed for initial tests.
- **MCP Utilization**: The Model Context Protocol (MCP) facilitates efficient interaction between ChatGPT and the exposed tools, ensuring structured inputs and outputs.
- **System Requirements**: Basic knowledge of Python, an appropriate development environment, and necessary software (like Node.js) are prerequisites for following the tutorial.
- **Evaluation and Tracing**: Users can assess agent responses and track system performance with tools like Promptfoo and AWS Distro for OpenTelemetry. 

This collaboration aims to enhance the use of AI tools in travel-related applications.

---

### [evidence_grounded_aml_agent_with_bedrock.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/partners/AWS/evidence_grounded_aml_agent_with_bedrock.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses a synthetic anti-money laundering (AML) analysis using the OpenAI Agents SDK and GPT-5.6 Sol on Amazon Bedrock. It demonstrates two pathways: a deterministic offline assessment that requires no model calls and an explicit opt-in for running an agent with read-only tools. The workflow separates deterministic evidence, model proposals, application controls, and human authority into distinct boundaries.

Key features include the setup instructions for using the notebook, which requires Python 3.10+, and configurations for accessing Amazon Bedrock. The analysis involves creating synthetic cases with various transactions and detecting typology signals that identify unusual cash activities. The analysis agent requests and processes data to assess risk without initiating production compliance policies, ensuring that all information is synthetic and illustrative rather than operational.

---

### [openai_models_with_amazon_bedrock.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/partners/AWS/openai_models_with_amazon_bedrock.ipynb)
**Source:** openai/openai-cookbook

The blog post details the integration of OpenAI models on Amazon Bedrock, providing a Responses API for text generation and structured outputs. It focuses on building a support-assistant workflow for a fictional retailer, BrightCart, addressing order replacement requests. The tutorial uses the OpenAI Python SDK and covers essential topics such as configuring Bedrock, verifying responses, sending requests via raw HTTPS and the SDK, and managing response states.

Key features include structured JSON generation, application tools, background processing, prompt caching, and state management. The guide outlines prerequisites, including a bearer token and Python version, and demonstrates how to set environment variables for model configuration, defaulting to `openai.gpt-5.4` in the `us-west-2` region. Overall, the post serves as a comprehensive introduction to utilizing OpenAI's capabilities within the Amazon Bedrock environment.

---

### [policy_to_review_prior_authorization_agents_sdk_agentcore.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/partners/AWS/policy_to_review_prior_authorization_agents_sdk_agentcore.ipynb)
**Source:** openai/openai-cookbook

The blog post introduces a notebook for developing a prior authorization review assistant using the OpenAI Agents SDK and Amazon Bedrock AgentCore. The application evaluates prior authorization submissions against public CMS policy documents, producing a cited assessment for human payers. Key components include leveraging the OpenAI models through Amazon Bedrock, managing policy text retrieval via a Managed Knowledge Base, and ensuring the application validates results in Python before deployment.

The application workflow involves extracting and validating evidence, mapping it to policy criteria, and generating a human review queue. It utilizes three OpenAI GPT-5.6 models sequentially (Luna, Terra, Sol) for various tasks. The setup requires specific AWS configurations and dependencies, including the use of python, Node.js, and AWS services relevant to the task. The approach aims to streamline healthcare authorization reviews while emphasizing the necessity of human oversight for final decisions.

---

### [deep_research_openai_agents.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/vector_databases/oracle_db/deep_research_openai_agents.ipynb)
**Source:** openai/openai-cookbook

The blog post introduces the integration of **Oracle AI Agent Memory** with the **OpenAI Agents SDK** to enhance the capacity for long-term memory in AI-driven workflows. It emphasizes the necessity for agents to maintain durable findings across sessions, which allows them to build upon past work instead of restarting each time. 

The post illustrates an **Oracle-backed session pattern**, showcasing its application in a **deep research agent** focused on human genome exploration. Key features include the differentiation between short-term and long-term memory, with session items stored for immediate conversation flow and durable findings saved for future use.

The piece also outlines prerequisites for implementation, operational modes for agent applications, and details how an agent can recall previous findings, demonstrating the practical applications of asynchronous task handling with Oracle AI Database alongside web search capabilities through Tavily. This enables improved session continuity and accessibility to past research outcomes within agent workflows.

---

### [oracle_vector_search_langchain.ipynb](https://github.com/openai/openai-cookbook/blob/51744d01247cd237c2ff79f0405b331ecc23913c/examples/vector_databases/oracle_db/oracle_vector_search_langchain.ipynb)
**Source:** openai/openai-cookbook

The blog post outlines the process of building a semantic search workflow combining OpenAI embeddings, LangChain, and Oracle AI Database. Key components include the use of OpenAI for generating vector representations of text, LangChain's integration for writing and querying these vectors, and Oracle AI Database's capability for storing embeddings and conducting similarity searches.

The workflow involves embedding text documents, storing them in an Oracle database, and executing natural language queries to retrieve similar stored documents. This setup enhances retrieval-augmented generation (RAG) and internal semantic search while leveraging existing Oracle data. The post includes practical steps for configuring the environment, establishing connections, and executing queries, highlighting the flexibility of this approach for various applications, including extensions into RAG workflows.