---
title: OpenAI's Latest Innovations in AI Agents and Development
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-30"
---
### Meta-summary: Key Trends and Announcements

Across the collected blog posts, several significant trends and announcements emerge related to OpenAI's ecosystem, showcasing ongoing innovation, practical integration, and a strong commitment to developer enablement and repository quality:

---

**1. Expansion of the OpenAI Agents Ecosystem**

- The **OpenAI Agents SDK** is repeatedly highlighted as a versatile tool for building advanced AI agents that integrate with external services (e.g., Amazon Bedrock, payment platforms, and relational databases), with use cases ranging from private flight assistants to preference management in personalized travel, secure payment workflows, and rigorous database migration rehearsals.
- **Personalization and Memory:** There is increased emphasis on personalized experiences, with agents capable of managing user preferences, confirming changes, and retaining session-specific or long-term context through robust memory and compaction strategies.

---

**2. Enhanced Evaluation, Testing, and Migration Practices**

- **Framework Adoption:** The Promptfoo and Agents SDK frameworks are promoted for agent evaluation, auditing failed cases, replaying test scenarios offline, and performance benchmarking.
- **Codex Integration:** Codex assists in iterative code improvement, legacy migration, error-checking, and workflow optimizations (e.g., in to-do list apps, reporting jobs, and coding repair loops).
- **Migration Guidance:** Several posts focus on safe migration between models (e.g., Whisper to gpt-transcribe, Chat Completions to Responses API, and OpenAI Evals to Promptfoo), with an emphasis on reproducibility, baseline establishment, and validation through artifacts or replay tools.
- **Human Evaluation:** New frameworks for evaluating multi-modal and audio agents stress both automated and human assessments, capturing nuances like conversational quality and naturalness.

---

**3. New and Improved Model Capabilities**

- **Multimodality:** Announcements include new models for **live speech-to-speech translation** (gpt-realtime-translate), document reading with error correction and crop functions, and transparent asset generation, enhancing both text and image processing.
- **Real-time and Voice:** The rollout of **GPT-Live** and **gpt-live-transcribe** highlights advances in low-latency, voice-driven interactions capable of performing complex tasks in natural conversation.

---

**4. Practical Security, Cost Control, and Compliance**

- **Security Integration:** The Agents SDK now supports coordinated use of code security scanners (e.g., Bandit, Ruff), facilitating effective vulnerability checks as part of the deployment pipeline.
- **Spending Management:** Tools for per-run spending limits, API usage monitoring (e.g., via the Admin API), and agentic commerce frameworks (integrated with Amazon Bedrock) empower developers to safely interact with paid APIs while enforcing budgetary and approval constraints.

---

**5. Repository Quality, Contributor Guidance, and Best Practices**

- **Updated Contribution Policies:** New editorial standards, stricter controls on notebook additions, and an expanded rubric for recipe proposals ensure quality, reproducibility, and maintainability in the Cookbook repo.
- **Comprehensive Documentation:** There is an emphasis on clear, runnable examples, structured validation checks, and modular project setups (e.g., separate workspaces and PLANS.md/build-log.md files).
- **Community Collaboration:** Many solutions highlight collaborations with external partners (e.g., Altimetrik, Tomoro, deepsense.ai), reflecting a growing ecosystem.

---

**6. Demonstrative, Reproducible Examples for Developers**

- Most posts offer **step-by-step guides** for setup, local/offline testing without API keys, mock demos, direct code snippets, and clear troubleshooting instructions—lowering the barrier to entry and enabling experimentation in controlled environments.

---

**Summary**

Overall, these blog posts collectively signal a maturing platform focused on safe, tested, and configurable AI agent deployment, richer multi-modal capabilities, improved evaluation and migration support, and an elevated standard for community contributions. Developers are empowered with practical tools, extensible frameworks, and best practices that foster reliability, security, and innovation in real-world AI applications.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/79e93a89fe82bcbd3273d01d562bfad3c8277394/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a step-by-step guide to creating a private flight assistant using ChatGPT, the OpenAI Agents SDK, and Amazon Bedrock. The fictional airline, Eliza Airlines, is used as a demonstration. Key features include:

1. **Integration**: Connecting ChatGPT to an OpenAI Agents SDK workflow backed by Amazon Bedrock without requiring cloud credentials for initial checks.
2. **Functionality**: Exposing read-only tools to ChatGPT and validating data, including functionalities to check flight statuses.
3. **Local Testing**: Instructions for running evaluations and tracing for agent responses on a workstation, including code snippets and setup requirements.
4. **Adapting to AWS**: Options to either run locally or through an existing Amazon Bedrock AgentCore Runtime for managing workflows.
5. **MCP Protocol**: Utilizing the Model Context Protocol (MCP) for tool discovery and structured data exchange between ChatGPT and the backend.

The post serves as a comprehensive cookbook for developers looking to integrate AI capabilities into applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/30c18f763b68861aa21432557b7ef75db61475dd/examples/agents_api/apps/data_analyst/README.md)
**Source:** openai/openai-cookbook

The blog post introduces an application built with OpenAI's Agents API, demonstrating how to create a data analyst using TypeScript. The application allows users to query a controlled database to analyze customer signups, offering insights like the count of paid signups and the segmentation by enterprise customers.

Key features include:

- **Single-session Interaction:** The Agents API maintains conversation continuity.
- **Database Queries:** Users can run SQL queries on synthetic data or connect to a PostgreSQL warehouse for real data analysis.
- **Mock Demonstrations:** The app includes an offline demo with preset queries and results, such as confirming that five out of eight signups were paid.
- **Memory Storage:** Users can save personal corrections for improved interaction.

The post provides setup instructions, usage examples, and guidance on connecting to a database, emphasizing the importance of security and access privileges.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/30c18f763b68861aa21432557b7ef75db61475dd/examples/agents_sdk/agent_improvement/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the evaluation of AI agents using the Promptfoo framework, detailing the process to analyze failed checks and audit edits. Key features include replaying evaluations to understand failures, auditing edits with a focus on payment processes, and deciding which changes to review based on specific rules. It explains how to run scripts to test agent performance offline without API keys, highlighting the importance of maintaining performance logs and ensuring customer confirmation for payments. The post also introduces a method to compare prompts and trace-driven improvements, emphasizing the necessity of using controlled environments for accurate evaluations. Additionally, it outlines running local tests to validate the functionalities of the improvements made to the agents. The guidance is robust and directed towards developers seeking to enhance the performance of their AI agents effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/30c18f763b68861aa21432557b7ef75db61475dd/examples/voice_solutions/realtime_translation_guide/README.md)
**Source:** openai/openai-cookbook

The blog post introduces `gpt-realtime-translate`, a live speech-to-speech translation model designed to enhance multilingual audio experiences in various contexts, such as broadcasts and conversations. Key features include optimization for interpretation—trained on professional interpreter audio—and the ability to process input audio while streaming translated output with minimal latency, addressing limitations of general-purpose AI voice models.

Developers can build applications to facilitate broadcast-style and conversational translation, utilizing three specific implementations: browser tab translation, phone-call translation via Twilio, and video-call translation with LiveKit. The post provides detailed examples and prerequisites to create these applications, underlining the model's dynamic voice adaptation and session lifecycle specifics. Overall, `gpt-realtime-translate` empowers real-time multilingual communication without the lag commonly found in AI-driven interactions.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f5186c06f02e88de90c5b20e61b95346d543a66d/examples/agents_sdk/context_personalization/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of the OpenAI Agents SDK for personalizing travel experiences, specifically for managing traveler preferences such as seating and meal choices. It illustrates a scenario where a traveler prefers a window seat for a trip to Paris and a vegetarian meal that should be remembered for future journeys. Key functionalities include:

1. **Preference Management**: The SDK allows applications to maintain a structured profile of user preferences, with options to update or clear saved values.
2. **Testing**: Offline tests can be conducted using Python, allowing developers to simulate travel requests without needing an API key.
3. **Adjustable Context**: The application can differentiate between permanent preferences and temporary overrides for each trip.
4. **Confirmation-Based Saving**: Preferences are saved only after express confirmation from the traveler, ensuring proper management of individual requests.

The blog emphasizes the importance of retaining user privacy and providing options for managing preferences.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f5186c06f02e88de90c5b20e61b95346d543a66d/examples/codex/goals/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of "goals" in Codex to optimize configurations, specifically for improving checkout latency while maintaining correctness. It provides a step-by-step guide to utilizing Goal mode in the Codex CLI to specify desired outcomes and constraints, alongside verification processes using a Python script. Key features include setting performance targets, generating synthetic benchmarks, and checking correctness against these benchmarks. Users can adjust goals dynamically and confirm results without directly executing model outputs as commands. This approach is applicable both for generic optimizations and research tasks, facilitating a structured way to document findings and identify potential gaps in evidence. The post features practical examples and links to relevant scripts for implementation.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f5186c06f02e88de90c5b20e61b95346d543a66d/examples/codex/reporting_parity/README.md)
**Source:** openai/openai-cookbook

The blog post discusses modernizing legacy codebases using OpenAI's Codex in a reporting job context. It presents a detailed walkthrough on diagnosing discrepancies in reporting results through a parity check, comparing outputs from both legacy COBOL implementations and a new Python rewrite. Key highlights include running Python scripts to reproduce errors, leveraging Codex for rule identification regarding rounding and tie-breaking adjustments, and verifying outputs through independent testing.

Furthermore, the post outlines methodologies for a migration pilot, emphasizing a structured approach involving planning, tracing current behaviors, defining contracts, and implementing code changes. It includes examples of documentation needed for effective implementation, testing, and verification. The overall emphasis is on ensuring accuracy and maintaining existing legacy behaviors while transitioning to modern programming practices.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f5186c06f02e88de90c5b20e61b95346d543a66d/examples/codex/workflow_review/README.md)
**Source:** openai/openai-cookbook

The blog post discusses optimizing development workflows using Codex, particularly when planning a to-do list app. Key features include creating a structured file system for each project phase, emphasizing the importance of having a `PLANS.md` and `build-log.md` to document agreed-upon processes and actual outcomes. It highlights a Python script used to check proposals before file creation, ensuring compliance with team regulations. The workflow allows for error checking and iterative refinement through direct commands with Codex, maintaining a checklist for necessary files and avoiding scope deviations. The post also emphasizes adaptable documentation practices, phase-specific context maintenance, and the establishment of success criteria. Suggested templates for ongoing phases and document separation enhance clarity and project oversight, promoting effective collaboration and project management.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f5186c06f02e88de90c5b20e61b95346d543a66d/examples/completions_usage_api/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the usage and cost monitoring capabilities of the Admin API for OpenAI projects. It highlights how to analyze changes in costs by examining token usage and costs separated by line items. A Python example demonstrates reading completions usage and costs over two UTC days, with guidance on building a dashboard to visualize the data. Key features discussed include inspecting daily reports, validating pagination, and verifying live requests using Admin API keys securely. Additionally, it provides instructions for offline plotting of usage data using Matplotlib, ensuring proper updates to reports. Finally, it suggests performing regular tests and linting for consistent API performance.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f5186c06f02e88de90c5b20e61b95346d543a66d/examples/prompting/personalities/README.md)
**Source:** openai/openai-cookbook

The blog post discusses an exercise using the OpenAI Responses API to explore how different writing styles can shape an agent's response while maintaining factual accuracy. It presents a practical example involving a fictional travel policy regarding reimbursement limits. The author outlines a script that tests four personality styles—Professional, Efficient, Fact-based, and Exploratory—by altering the instructions given to the model while keeping the underlying facts constant. Each style generates distinct responses to the same inquiry about meal reimbursement, allowing users to evaluate which style best suits their needs. The post provides instructions for running tests both with and without API access, and emphasizes the importance of factual clarity alongside stylistic choice.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f018b182bcea54902e7e926065810bebc41ae28d/examples/agents_sdk/security_scanners/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the OpenAI Agents SDK and reviews its integration with security scanners Bandit and Ruff for assessing Python code vulnerabilities. It highlights that, in a sample case where both scanners reported 12 alerts from three Python files, the review process can be optimized by comparing scanner findings with surrounding code and context. The post outlines how to run both scanners offline, ensuring they flag significant issues like missing timeouts and disabled SSL verification effectively. By utilizing the SDK, reviewers can assign specific scanners to relevant code sections, ensuring a thorough assessment before human review. It emphasizes the importance of corroboration between scanner alerts and model outputs. Additionally, it provides commands for setting up the environment, running tests, and maintaining code quality. The article serves as a practical guide for leveraging the Agents SDK in security reviews.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f018b182bcea54902e7e926065810bebc41ae28d/examples/audio/duplex_voice_agent_evaluation/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the evaluation framework for GPT-Live, a full-duplex voice agent designed to maintain natural conversations while executing user tasks. It emphasizes the importance of evaluating the entire workflow—user intent, conversation behavior, delegated tasks, tool execution, and final communication—rather than just the transcript or concluding responses.

Three evaluation modes are outlined: **CRAWL**, testing single-turn requests with synthetic audio; **WALK**, using real audio for controlled single-turn tests; and **RUN**, simulating continuous, multi-turn conversations. The framework allows for progressive complexity and emphasizes evaluating audio quality separately from task execution quality.

Key metrics for assessment include task completion, tool accuracy, response timing, and interaction quality. A thorough understanding of each mode and diligence in evaluating both backend reasoning and audio interaction are essential for ensuring optimal performance from GPT-Live. The blog also references the need for human assessments to gauge more subjective qualities like naturalness and conversational flow.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f018b182bcea54902e7e926065810bebc41ae28d/examples/codex/iterative_repair/README.md)
**Source:** openai/openai-cookbook

The blog post discusses building iterative repair loops using Codex, addressing how to effectively update broken examples in local scoring systems. Key features include constructing a loop that allows for automatic edits, checks on outputs, and identifies remaining issues in Python code. Users can run offline tests without needing additional dependencies, and a structured process for validation is outlined, ensuring that each case undergoes thorough checks. The post also describes how to implement live runs with Codex using CLI commands, which provides outcomes and detailed repair histories. It highlights methods for troubleshooting unfinished cases and emphasizes the importance of maintaining original inputs and edits for reproducibility. Overall, this approach aims to streamline the process of updating code examples efficiently while minimizing errors.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f018b182bcea54902e7e926065810bebc41ae28d/examples/harmony_response_format/README.md)
**Source:** openai/openai-cookbook

The blog post details the OpenAI Harmony response format, which is crucial for interacting directly with the gpt-oss model. It outlines the structured messaging approach, with roles including `system`, `developer`, `user`, `assistant`, and `tool`, clarifying the purpose of each. The document explains message channels like `final`, `analysis`, and `commentary` that dictate how the model responds. Furthermore, it introduces the Harmony renderer library, providing a Python example to demonstrate token management and message processing for weather inquiries. Lastly, it emphasizes the importance of using special tokens in messaging and proper handling of tool calls, including defining functions and managing responses effectively. This framework aims to ensure precise communication and interaction with the model during inference.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f018b182bcea54902e7e926065810bebc41ae28d/examples/multimodal/document_understanding/README.md)
**Source:** openai/openai-cookbook

The blog post details the new features of the Responses API that enhance document reading and cross-verification capabilities. Key highlights include:

1. **Error Handling Settings**: Users can troubleshoot specific issues such as misinterpretation of numbers, transcription accuracy, and incorrect associations through tailored commands and higher reasoning efforts.
   
2. **Document Processing**: Python scripts demonstrate processing images (e.g., property forms, charts, tournament brackets) by reading and verifying handwritten notes and structuring outputs accordingly.
   
3. **Crop and Read Functions**: The ability to crop images and read specific sections increases accuracy, especially when distinguishing between adjacent fields.

4. **Live Testing Instructions**: Clear guidelines are provided for setting up and running live examples using the API, which allows users to test features thoroughly.

Overall, these updates aim to improve the precision of information extraction from complex documents using the Responses API.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f018b182bcea54902e7e926065810bebc41ae28d/examples/responses/run_budget/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the development of a per-run spending controller utilizing the Responses API to manage budget constraints for AI model usage. Key features include setting maximum estimated costs for individual tickets, ensuring that subsequent model requests do not exceed available funds. The example demonstrates how to reserve funds, handle response costs, and maintain budget integrity with specific Python commands. It also emphasizes counting input tokens in advance to predict costs accurately and managing funds effectively before making API calls. Additionally, the article discusses handling timeouts and ensuring that funds are not double-spent. Finally, it encourages implementing a shared database for reservations in multi-worker environments and offers guidance on conducting tests and maintaining code quality. This controller aims to optimize spending and streamline interactions with the API while adhering to set financial limits.

---

### [style-guide.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/.codex/skills/docs-editor/resources/style-guide.md)
**Source:** openai/openai-cookbook

The blog post provides an editorial checklist for contributors to the OpenAI Cookbook, aimed at ensuring consistency and accuracy in articles and notebook Markdown cells. Key guidelines include targeting developers, explaining API examples clearly, and maintaining technical accuracy through precise language and formatting. Contributors are encouraged to use runnable examples with documented requirements, follow a structured approach to notebook integrity, and employ direct, concise prose. Proper terminology, formatting, and link practices are emphasized, along with necessary updates to publication metadata. A final review process is outlined to confirm no unintended changes occur during edits. This checklist serves to enhance the quality and usability of content for users engaged with OpenAI's API.

---

### [AGENTS.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/AGENTS.md)
**Source:** openai/openai-cookbook

The blog post outlines comprehensive guidelines for contributing to the OpenAI Cookbook repository. Key announcements include restrictions on adding new Jupyter notebooks and the preference for using Markdown for documentation. Contributors must report problems based on personal encounters and avoid filing issues from automated scans alone. The structure necessitates that examples, source files, and tests are grouped under specific directories, with separate guidelines for Python and Node.js dependency management. Coding style should adhere to PEP 8, and contributors are reminded to utilize proper testing, commit, and pull request practices. Additionally, the post shares recent learnings related to environment management, testing accuracy, and audio evaluations, emphasizing best practices for maintaining the repository's quality and coherence.

---

### [CONTRIBUTING.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/CONTRIBUTING.md)
**Source:** openai/openai-cookbook

The blog post outlines the contribution process for the OpenAI Cookbook, emphasizing that only repository collaborators can open pull requests. Contributors can report issues, ask questions, or propose new recipes through specific GitHub issue forms. Detailed guidelines are provided for submitting proposals, including ownership, model use, reproducibility, and lifecycle maintenance of examples. Contributors are encouraged to adhere to best practices, such as using synthetic data, providing clear documentation, and maintaining runnable code. The post also highlights the importance of validation checks before submitting pull requests and outlines a rubric for evaluating contributions based on relevance, uniqueness, clarity, and correctness. Contributions are reviewed at the maintainers’ discretion, and various tagging options are available for organizing recipes.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/agents_sdk/evidence_review/README.md)
**Source:** openai/openai-cookbook

The blog post discusses strategies for reviewing evidence across agent runs using the OpenAI Agents SDK. Key announcements include leveraging memory and compaction to manage preferences, evidence, and findings efficiently. The author outlines a process for handling synthetic documents and emphasizes the importance of maintaining a compact session for ongoing reviews. Specific tools and commands using Python and the SDK are provided, allowing for memory saving through reusable user preferences and compaction techniques.

The post also describes how to verify changes in approval statuses and outcomes from document reviews, emphasizing the need for careful inspection of source materials against expected findings. Additionally, the ability to run offline tests is highlighted, which allows for validation without incurring live review costs. Overall, the article emphasizes practical applications of the SDK in structured evidence evaluation workflows.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/agents_sdk/sandboxed-code-migration/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the process of migrating two Python services that utilize Chat Completions to the OpenAI Responses API using the OpenAI Agents SDK. Key steps include establishing a baseline with the OpenAI Cookbook, creating a separate workspace for each task, and executing the migrations in a controlled Docker environment. After implementing changes, the proposed modifications are checked through an artifact checker to ensure they meet specified requirements. The migration maintains the original services' functionality while modifying API calls to fit the new format. Optional configurations are available to customize model selection, documentation access, and tracing. This systematic approach allows for efficient and safe migration of legacy codebases.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/agents_sdk/session_memory/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of short-term memory management using the Agents SDK to enhance customer support interactions. It compares two methods for preparing model requests: **Trimming**, which focuses on recent conversation turns, and **Summarizing**, which condenses earlier messages into a compact record. 

To illustrate these strategies, the post provides instructions for running a session memory example, which does not require an API key. Users can test both approaches by simulating customer interactions, where the summarized method successfully recalls past errors, achieving higher accuracy than the trimming method. 

The article emphasizes the importance of choosing an appropriate strategy based on conversation complexity and highlights mechanisms for maintaining data integrity, error handling, and session management. Finally, users are encouraged to conduct tests and validate responses to optimize their applications effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/audio/transcription_migration/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the migration from OpenAI's Whisper model to the new `gpt-transcribe` and `gpt-live-transcribe` models. Key points include different usage scenarios for these models based on whether the application requires a transcript from uploaded recordings or live audio streams. The post details the migration process, emphasizing the need to adapt code to use new model IDs and features, such as handling audio streams in real-time and utilizing a new format for language hints.

Additionally, it mentions the scheduled shutdown of the Whisper model on February 26, 2027, advising users to verify their application's requirements before transitioning. Code examples are provided to facilitate these changes and to ensure proper implementation testing before moving to production. Users are encouraged to compare outputs against human transcripts to evaluate performance and accuracy in real-world scenarios.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/codex/prompting/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a comprehensive guide on utilizing Codex for precise coding edits through the Responses API. Key sections include effective prompting strategies, where developers are advised to separate general and task-specific instructions. A recommended starter prompt emphasizes verifying file edits and preserving existing code. The guide details tool usage, distinguishing between general coding agents and those with specific context, such as applying patches or inserting buttons. It highlights methods for running comparisons of generated outputs against expected results and troubleshooting approaches for common issues. Additionally, it underscores the importance of maintaining repository conventions and compiling a history of tasks for iterative improvements. Overall, the guide serves as a crucial resource for developers integrating Codex into their workflows, detailing workflows, best practices, and operational procedures.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/evaluation/promptfoo_migration/README.md)
**Source:** openai/openai-cookbook

The blog post details the process for verifying an OpenAI Evals migration to Promptfoo. It underscores the importance of ensuring that your adaptations maintain evaluation integrity, especially as the OpenAI Evals API and dashboard are set to shut down on November 30, 2026. The post outlines steps to replay saved evaluations, comparing saved answers to live model results to confirm migration accuracy. It includes code examples for local replay and live comparison using Promptfoo, emphasizing the need to maintain passing and failing controls in continuous integration (CI). The migration process requires careful mapping of evaluation cases and grading rules to avoid loss of quality assessment. Users are encouraged to perform regular tests and updates to maintain evaluation standards during iterations on the model or application configurations.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/multimodal/transparent_assets/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a detailed process for generating and evaluating transparent PNG assets using Python and the OpenAI Image API. It emphasizes the importance of testing images against different backgrounds to ensure they appear correctly in various contexts.

Key features include the bundled image examples, instructions for local setup, and methods for inspecting pixel transparency. The process involves generating images using `gpt-image-2.6-flare`, validating their structure, and leveraging example prompts for product descriptions. Users can also compare designs across different mockups and visual layouts, such as product packaging and charts. 

The tutorial includes commands for generating images, checking outputs for transparency and quality, and maintaining a sample workflow through automated testing, ensuring that transparent assets meet branding requirements for various applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/partners/AWS/controlled_agentic_commerce_with_agentcore_payments/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the integration of AI agents with payment capabilities through Amazon Bedrock AgentCore Payments, enabling AI applications to interact with paid APIs while maintaining control over spending. A key feature is the establishment of "agentic commerce," where AI agents can request resources within predefined payment rules, including merchant verification and approval processes. 

The post outlines local simulations for supplier purchases that demonstrate this workflow, emphasizing the separation of responsibilities among the AI agent, the application, and AgentCore Payments. It details the process for simulating purchases using Python, including setting supplier research protocols, defining spending limits, and managing approval grants.

Additionally, the post explains how to verify supplier reports and audit trails, showcasing the importance of rejecting unauthorized requests and managing output validation effectively. Finally, it highlights the connection to the AWS testnet for live interactions, stressing the need for stringent security practices.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/partners/harness_aware_plugin_evals/README.md)
**Source:** openai/openai-cookbook

The blog post discusses an evaluation setup for testing a plugin across different model harnesses, particularly focusing on the selection of U.S. employment metrics, such as employed people versus payroll jobs. The evaluation involves using Python and the OpenAI Cookbook to compare model performance by running five questions through various configurations, identifying when fetch requests are appropriate, and ensuring the model adheres to defined data policies. Key findings highlight how changing the model’s harness affects tool requests, where both correct and incorrect usages were observed. The post emphasizes the importance of replaying scenarios, adjusting policies, and using live comparisons to assess plugin effectiveness and accuracy. Contributors from OpenAI and deepsense.ai collaborated on this project, enabling improved data retrieval strategies for BLS metrics.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/partners/schemaflow_design_guide/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the OpenAI Agents SDK's capability to rehearse database changes, specifically for migrating customer loyalty tiers. It highlights the use of SchemaFlow to ensure that migration plans adhere to requests by validating source data and checking for potential errors before executing SQL statements on a PostgreSQL instance. Key features include detailed validation steps, such as checking for duplicates and data length constraints, and running tests in an isolated environment to mitigate errors. The post explains how to initiate the rehearsal using scripts and commands, emphasizing the importance of rigorous testing both pre- and post-migration. It also mentions collaborative contributions by OpenAI and Altimetrik in developing this solution. Overall, the post serves as a practical guide for database migrations with enhanced safety through automated checks and rehearsals.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c6dd79e761bb205199be524ae3247336d445f2f8/examples/partners/temporal_agents_with_knowledge_graphs/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of a time-aware knowledge graph that can answer financial queries, specifically focusing on long-term debt changes for a company after quarterly earnings calls. By utilizing a small graph constructed from select earnings call excerpts, the exercise demonstrates how to track relationships such as product to issuer and reported balance while considering the timing of information retrieval. Key features include the ability to run local examples without API keys and the inclusion of historical context when making queries. The example emphasizes the importance of maintaining old facts in the database for accurate historical insights and suggests methods for testing the graph with temporal data. Lastly, the post notes a collaborative effort between OpenAI and Tomoro on developing the outlined system.