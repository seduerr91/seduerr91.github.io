---
title: AI Evolution - Key Trends and Announcements Unveiled
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-29"
---
**Meta-Summary: Key Trends and Announcements across Blog Posts**

Across the collected blog posts, several major trends and announcements stand out, reflecting both rapid advancements in OpenAI's developer ecosystem and the broader evolution of AI application and evaluation practices:

---

**1. Migration and Evolution of APIs and Resources**

- **Deprecations & New APIs:** There is a clear move away from older technologies (such as Whisper, OpenAI Evals, and legacy agents) toward next-generation APIs—namely, GPT-Transcribe, GPT-Live(-Transcribe), and Promptfoo for evaluations. This signals an emphasis on increased performance, streamlined workflows, and improved developer experience.
- **Resource Reorganization:** Many resource guides have been relocated to new, more focused repositories or documentation hubs, streamlining access and encouraging best practices.
- **Transition to Modern SDKs/Frameworks:** Developers are guided to transition to the latest OpenAI Agents SDK, Responses API, and integrations with platforms like Amazon Bedrock and Oracle AI Database.

---

**2. Advanced Evaluation and Testing Methodologies**

- **Voice Agent Evaluation:** Multiple structured frameworks, such as GPT-Live Evals (with Crawl, Walk, Run harnesses), have been introduced for comprehensive voice agent assessment, emphasizing performance across latency, conversation quality, SOP adherence, and backend integration.
- **Image and Audio Assessments:** Methods to evaluate image generation/editing quality and speaker diarization in audio transcription have been systematized, including the separation of intent from errors and the introduction of metrics for granular performance analysis.
- **Regression Testing and Improvement Loops:** There is a focus on converting feedback into reusable evaluations and regression tests, particularly using Promptfoo and Codex tooling, to ensure continuous model improvement and reliability.

---

**3. Enhanced Agent Capabilities and Guardrails**

- **Voice and Multilingual AI:** The rise of GPT-Live and gpt-realtime-translate supports low-latency, interruption-aware voice agents and live speech-to-speech translation across dozens of languages, broadening access and usability.
- **Agent Memory and Personalization:** Durable short- and long-term memory frameworks (with Oracle AI DB and session management) allow agents to handle complex, stateful interactions and personalization at scale.
- **Guardrails, Policy, and Safety:** Trust & Safety is prominent, with open-weight safeguard models (e.g., gpt-oss-safeguard), context engineering for personalization and permissions management, and the introduction of robust guardrails in SOP-adherent voice agents.

---

**4. Integration with Enterprise Workflows and Data Systems**

- **Workspace Agents, Enterprise APIs, and Automation:** Enhanced support for automating tasks within ChatGPT Enterprise, including API-triggered workflows and Workspace Agents, ensures repeatable, robust automation for business contexts.
- **Data and Document Handling:** Skills and APIs for CSV analysis, structured document reading, secure database migrations, and cost/spending controllers empower developers to automate intricate data-centric processes.
- **Third-Party Integrations:** Deep integration with AWS Bedrock, GitLab (for Codex-based code quality/security), Oracle (for AI agent memory and vector search), and SharePoint management highlights the commitment to supporting enterprise-scale, cross-platform use cases.

---

**5. Emphasis on Practical Development, Prompt Engineering, and Best Practices**

- **Prompt Engineering:** New practical guides for everyday prompt design, especially for enterprise, stress clear instructions and iterative refinement.
- **Codebase Modernization and Automated Testing:** The use of Codex for code modernization (COBOL migration, reporting, iterative repair) and performance tuning via goals/goals-directed development, showcases structured development and robust validation.
- **Open-Weight Models & Fine-Tuning:** Resources are provided for running, fine-tuning, and verifying large open models (gpt-oss:20b/120b) on local hardware, Hugging Face, or Ollama, supporting transparency and model customization.

---

**6. Transparency, Control, and Responsible AI**

- **Spending and Usage Tracking:** Admin APIs, cost controllers, and detailed usage reporting foster transparency and budget control for organizations.
- **Review and Audit Workflows:** Tools for evidence review, security scanning, trace analysis in agent runs, and meeting note attribution reinforce accountability and data integrity.
- **Emphasis on Human Oversight:** Across agent decisions, content moderation, and high-stakes applications, final human review remains a central safeguard.

---

**Conclusion**

OpenAI's ecosystem is rapidly maturing with improved tools for migration, evaluation, agent deployment, and integration into complex enterprise workflows. There is a consistent focus on modularity, safety, durability, and transparency, coupled with a strong push towards practical examples and best practices. This supports both developers building advanced AI applications and organizations adopting AI safely and efficiently in production settings.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/789c7263473bf231b30382c397448c77072c52cc/examples/audio/sop_voice_workflows/README.md)
**Source:** openai/openai-cookbook

The blog post introduces **GPT-Live**, a tool that enables the development of responsive voice agents capable of adhering to structured workflows or Standard Operating Procedures (SOPs). Key features include low latency, interruption handling, and support for natural conversation dynamics. 

The post highlights two example workflows: a customer service scenario for an e-commerce store and a scheduling assistant. Detailed recordings illustrate these interactions, showcasing how the voice agent delegates tasks to backend systems while managing real-time customer inquiries. 

Included resources feature nine call recordings, diagrams, and runnable examples to facilitate practical application. Developers can harness GPT-Live to enhance conversational agents by integrating SOP adherence into their workflows, streamlining customer interactions while ensuring procedural compliance. Instructions for setup and testing with a microphone are also provided, emphasizing the importance of managing interactions effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/789c7263473bf231b30382c397448c77072c52cc/examples/audio/transcription_migration/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the migration process from OpenAI's Whisper model to its new models, `gpt-transcribe` and `gpt-live-transcribe`. Key migration options include receiving transcripts from uploaded recordings, incremental text, and real-time captions. Users are encouraged to consider their application's needs, as Whisper will be deprecated on February 26, 2027. The post provides Python examples detailing how to handle different audio transcription paths with specific API calls, such as using `stream=True` for incremental updates and how to configure live captioning sessions. It emphasizes testing for accuracy against human transcripts and highlights the importance of analyzing performance metrics like time to first text and handling of connectivity issues. Users should consult specialized workflows if their application has unique requirements. Overall, it serves as a comprehensive guide for developers transitioning to OpenAI's new transcription capabilities.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/789c7263473bf231b30382c397448c77072c52cc/examples/csv_insights_skill/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of a CSV analysis skill utilizing a hosted shell environment. This skill automates the process of counting missing values, summarizing numeric columns, and generating histograms for CSV files. It includes a structured directory containing critical components such as `SKILL.md`, a Python script (`run.py`), and an example CSV file.

Key features include the ability to define expected outputs and verify results through systematic checks. The skill is designed to facilitate version control, allowing users to mount specific versions after uploading the ZIP package. Additionally, operational best practices are outlined, emphasizing the need for explicit input/output handling and production-level data verification.

The post concludes with instructions for offline testing and proper error handling, ensuring robust performance and dependable output verification in real-world applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/789c7263473bf231b30382c397448c77072c52cc/examples/evals/imagegen_evals/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the use of **Image Evals** for assessing image generation and editing tasks, focusing on a structured evaluation system for modifications, particularly logos. The article emphasizes the importance of defining what constitutes an unusable image before evaluation, using specific criteria for various cases, including mobile checkouts, coffee flyers, jacket try-ons, and bakery logos. 

It introduces a systematic grading approach that separates the intent of edits from unintended changes, advocating for multiple checks per output. Additionally, the post provides detailed instructions for running evaluations using Python and OpenAI APIs, scoring changes, and handling instances of failure in edits. The methodology ensures clarity in grading by requiring structured results and thresholds, contributing to effective image quality management in AI-generated content.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/789c7263473bf231b30382c397448c77072c52cc/examples/evals/realtime_evals/README.md)
**Source:** openai/openai-cookbook

The "Realtime Eval Guide" introduces methods for evaluating AI voice agents, detailing three specific testing approaches—Crawl, Walk, and Run—each serving different evaluation purposes. Users can replay calls, modify scripts, and assess performance based on specific responses and tool calls. The guide emphasizes using Python 3.12 or later, with detailed scripting commands to validate and run evaluations. Key points include diagnosing failure stages, comparing expected versus actual tool calls, and creating benchmark cases for consistent testing results. Additionally, it encourages maintaining privacy regarding test results and sensitive data, while promoting iterative improvements through a feedback loop for production failures. The guide concludes with recommendations on testing and visualizing outcomes, empowering users to enhance voice agent performance effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/789c7263473bf231b30382c397448c77072c52cc/examples/multimodal/floorplan/README.md)
**Source:** openai/openai-cookbook

The blog post discusses evaluating floor plans using vision inputs and structured outputs in an office layout context. It showcases a model's ability to generate layouts based on specified room dimensions and placement rules for desks. The process involves checking coordinates against the drawing to identify placement errors, such as overlap or incorrect room assignments. 

Key features include using Python scripts to run evaluations, with tests designed to identify failures in desk placements and dimension readings. A previous case study with GPT-5.5 is referenced, illustrating improvements in layout proposals through distinct signals: physical validity, grounding, and reference similarity. Several runs revealed scoring and assignment errors, leading to refinements in the methodology. The blog emphasizes the importance of accurate dimensions and clear input configurations for successful layout generation.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/772ba135ee8b7c1a9199098c8e0f091d64cc9b94/examples/audio/duplex_voice_agent_evaluation/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the GPT-Live evaluation guide, which details an extensive framework for assessing voice agents capable of conducting continuous conversations while executing user tasks. There are three evaluation modes: **CRAWL**, **WALK**, and **RUN**. CRAWL uses synthetic audio for testing controlled, single-turn requests; WALK employs saved recordings to evaluate audio realism; RUN involves simulations of multi-turn dialogues. Each mode examines conversational behavior, task execution, and backend interaction with increasing complexity. The two-tiered architecture of GPT-Live separates the voice frontend from the backend reasoning, requiring distinct evaluations for each. The evaluation strategy emphasizes both audio and task quality and introduces metrics for continuous assessment. This structured approach allows the detection of common failure modes and aims to enhance the performance of voice agents in real-world applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/772ba135ee8b7c1a9199098c8e0f091d64cc9b94/examples/audio/duplex_voice_agent_evaluation/crawl_harness/README.md)
**Source:** openai/openai-cookbook

The blog post introduces CRAWL, a single-turn evaluation harness designed for GPT Live voice agents. It allows for the synthesis of caller audio from textual scenarios, enabling the testing of voice agent responses without needing pre-recorded audio. Key features include the evaluation of response accuracy, tool delegation, and application state management.

CRAWL captures audio and interaction events while grading performance based on predefined criteria. It supports both live and offline evaluations and provides metrics on task completion, audio interactions, and tool usage. Furthermore, the configuration is highly adaptable, supporting custom datasets and varied execution settings.

Overall, CRAWL is positioned as a comprehensive tool for evaluating the performance of voice agents in specific scenarios through a structured and repeatable process.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/772ba135ee8b7c1a9199098c8e0f091d64cc9b94/examples/audio/duplex_voice_agent_evaluation/walk_harness/README.md)
**Source:** openai/openai-cookbook

The blog post introduces "WALK," a new evaluation harness for assessing GPT Live voice agents using single-turn caller recordings. Key features include the preference for human recordings that capture authentic voice traits and the fallback option of synthetic audio when necessary. Unlike its predecessor, CRAWL, WALK does not substitute caller audio during evaluations.

WALK evaluates agent performance across various factors such as understanding, response correctness, accent influence, tool selection, and response timing. It operates by streaming original recorded audio, capturing the assistant's audio, and logging metrics for assessment. 

Outputs include detailed artifacts like audio files, transcripts, and event logs, while performance metrics cover task completion, audio responses, and consumption. The configuration is adaptable, allowing for different scenarios and evaluation conditions, ensuring efficient testing of voice agents across realistic acoustic environments.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b6e01732a246aa360f381547e4e4ce2e49a22e46/examples/agents_sdk/evidence_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a method for reviewing evidence across agent runs using the OpenAI Agents SDK, emphasizing memory management and compaction strategies. Key features include the ability to maintain a reviewer's preferred layout through `preference.json`, store evidence in an in-memory SQLite session for subsequent case reviews, and generate drafts with citations in `review.json`. The article outlines steps for inspecting reviews without an API key, compacting active cases, and verifying changes in approval statuses. It also describes how to save reusable preferences for future reviews and provides guidance on running tests offline to simulate reviews without incurring costs. Essential commands and script functionalities are detailed, promoting efficient evidence review workflows. Overall, the post focuses on enhancing the review process with robust architectural support and memory management techniques.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b6e01732a246aa360f381547e4e4ce2e49a22e46/examples/agents_sdk/security_scanners/README.md)
**Source:** openai/openai-cookbook

The blog post discusses utilizing the OpenAI Agents SDK to review security findings from two scanners, Bandit and Ruff, which flagged 12 alerts across three Python files. The highlighted approach emphasizes comparing scanner outputs with code snippets to assess risks effectively.

Key announcements include the capability to run both scanners offline using Python 3.14, and the setup process for capturing alerts based on specific function calls. The article explores effective grouping of alerts, emphasizing the importance of understanding overlapping rules to prevent misinterpretation of risk.

It details the procedure for running scans against an intentionally vulnerable application (OWASP crAPI) and outlines how to leverage OpenAI's GPT model for more thorough reviews, including categorizing findings and managing reviewer tasks. The post underscores rigorous verification processes before sending items for human review, ensuring only verified patterns are submitted. It concludes with guidance on maintaining and testing the security scanning setup.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b6e01732a246aa360f381547e4e4ce2e49a22e46/examples/codex/prompting/README.md)
**Source:** openai/openai-cookbook

The blog post on Codex prompting provides a comprehensive guide for developers on how to effectively prompt coding agents using the Responses API. Key announcements include the introduction of best practices for defining prompts and managing task specifics, such as separating general instructions from individual change requests. It emphasizes the importance of clear examples, including detailed instructions on implementing a "Cancel" button in a React application. The guide elaborates on the use of tools like `apply_patch` for file operations and custom tools for specific actions, alongside instructions for verifying outcomes. Developers are advised to establish repository conventions through AGENTS.md and to conduct thorough testing to ensure changes meet requirements. Finally, it outlines troubleshooting strategies to refine prompts and improve efficiency for coding agents.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b6e01732a246aa360f381547e4e4ce2e49a22e46/examples/evaluation/promptfoo_migration/README.md)
**Source:** openai/openai-cookbook

The blog post focuses on migrating evaluations from OpenAI Evals to Promptfoo, highlighting essential steps and tips for verifying success. It announces the shutdown of the OpenAI Evals API and dashboard by November 30, 2026, urging developers to prepare by saving prompts, cases, and results. Key features include instructions for locally replaying saved evaluations and comparing live model results to ensure migration accuracy. The post outlines a structured approach for mapping cases and grading rules to Promptfoo assertions, encouraging continuous integration checks. It emphasizes meticulous tracking of evaluation cases and the importance of maintaining control sets in CI. The post is intended as a guide for developers to effectively transition their evaluation systems while ensuring that the quality of their models is upheld throughout the process.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b6e01732a246aa360f381547e4e4ce2e49a22e46/examples/multimodal/transparent_assets/README.md)
**Source:** openai/openai-cookbook

The blog post outlines methods for generating and verifying transparent PNG assets, specifically for product images and design templates. Key features include the use of Python 3.14 and the OpenAI Image API to create and inspect images. The post provides a detailed guide on setting up the necessary environment and running scripts to manage image assets, which includes inspecting bundled products for transparency and generating high-quality images using API calls.

Prompts for product descriptions are provided, alongside example outputs for product categories like fragrances and candles. Visual integrity checks are emphasized, with recommended practices for examining images against varying backgrounds and ensuring the accuracy of associated data such as charts. Users are encouraged to run tests on their samples following changes in models or SDKs, ensuring reliability and visual quality before production.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/676b077d3459c50abef2434734e5bfd7ab7ff2dc/examples/audio/audio_understanding_voice_tuning/guides/voice-tuning/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the evaluation and tuning of GPT-Live voices using audio understanding techniques. It explores methods for assessing pronunciation in various languages, including Hindi, Spanish, and Arabic, emphasizing the importance of naturalness and regional fit in voice outputs. Key features include offline testing commands, live pronunciation adjustments, and detailed comparative evaluations across different voice models. The post provides practical examples where audio clips are analyzed for improvements and dialect accuracy. Tools for comparing voices and prompts, such as Python scripts to evaluate conversation flows, are also highlighted. Furthermore, it stresses the need for systematic review processes and documentation of results to ensure high-quality voice interactions tailored to distinct linguistic and regional audience needs.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/676b077d3459c50abef2434734e5bfd7ab7ff2dc/examples/harmony_response_format/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the OpenAI Harmony response format used when interacting with the GPT-OSS model directly. Key components include the definition of roles for messages (`system`, `developer`, `user`, `assistant`, and `tool`) and channels (`final`, `analysis`, and `commentary`) to manage content delivery and control the flow of conversation. It introduces the Harmony renderer library, with examples demonstrating how to format messages and handle tool calls. Special tokens are defined for constructing structured messages, and the post provides guidelines on reasoning output management and request handling for function calls. The importance of verifying recipient permissions and ensuring structured output format is emphasized for effective tool integration.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/80a1e008b0a86cea672346288f12fd1012e6b8b7/examples/agent_optimization/README.md)
**Source:** openai/openai-cookbook

The blog post details a methodology for evaluating the cost and quality of support ticket handling using different AI configurations. Key announcements include the ability to measure performance on fictional support tickets, comparing three configurations: Full, Compact, and Routed. The analysis utilizes Python scripts to replicate and assess each configuration's cost and latency, revealing that the Routed configuration significantly reduces cost while maintaining response quality.

The post emphasizes careful implementation, suggesting that changes should be introduced one at a time to accurately assess their impact. It also offers guidance on maintaining data integrity, caching practices, and running live tests to validate results. Lastly, it highlights the importance of synchronous grading to facilitate immediate comparison of AI-generated responses with expected outcomes, advocating for rigorous testing prior to any production changes.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/80a1e008b0a86cea672346288f12fd1012e6b8b7/examples/agents_api/apps/data_analyst/README.md)
**Source:** openai/openai-cookbook

The blog post details how to build a data analyst application using OpenAI's Agents API with a focus on querying databases. Key features include leveraging TypeScript to interact with a controlled database and using synthetic data to illustrate functionality. The application allows users to query signups, filter by segment, and save modifications through a streamlined session interaction. Users can start the app locally, connecting it to a PostgreSQL warehouse or running fixed SQLite queries offline. The post emphasizes security by recommending limited access roles and thorough review of shared data. It also describes the app's architecture, including memory functions and session management. Maintenance guidelines, testing procedures, and the importance of regular updates are also provided, ensuring stability and performance of the application. The blog encourages exploring live demos for interactive learning.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/80a1e008b0a86cea672346288f12fd1012e6b8b7/examples/agents_sdk/sandboxed-code-migration/README.md)
**Source:** openai/openai-cookbook

This blog post outlines a process for migrating legacy Python services that handle Chat Completions to the OpenAI Responses API using the OpenAI Agents SDK. The migration involves maintaining the public functions and their behavior while utilizing sandbox agents to test and validate code changes. Key steps include establishing a baseline with dependencies, assigning separate workspaces for each task, executing migrations using Docker, and reviewing the proposed changes for accuracy.

Crucial features include artifact checking to ensure successful migration and validating that public functions return expected outputs without compromising credentials. Optional configurations allow for model selection and tracing adjustments. The methodology emphasizes careful review of patches and maintaining a clean environment throughout the migration process.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/80a1e008b0a86cea672346288f12fd1012e6b8b7/examples/gpt_live_guardrails/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of guardrails for GPT-Live voice agents, focusing on effectively managing user requests and ensuring appropriate responses. Key features include the ability to differentiate similar requests, such as changing a flight versus asking for snacks, and intervening while the assistant is speaking. The post introduces a Python script for testing these interventions, detailing processes to inspect audio quality, evaluate speech input, and implement decision triggers for safe and relevant responses. Various command examples illustrate checks for safety, off-topic requests, and audio quality. Additionally, it emphasizes the need for timely interventions to prevent inappropriate replies and maintain the context of the conversation. Overall, the piece outlines a comprehensive framework for enhancing the decision-making capabilities of voice agents in real-time interactions.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/80a1e008b0a86cea672346288f12fd1012e6b8b7/examples/partners/harness_aware_plugin_evals/README.md)
**Source:** openai/openai-cookbook

The blog post details the evaluation of a plugin across different model harnesses, specifically focusing on U.S. employment data metrics. Two key measures—employment counts and payroll jobs—are highlighted, with instructions on how to test the resolution mechanisms within a coding framework.

Key findings include successful fetching of data with direct resolvers and recorded loops, while a Codex plugin exhibited inconsistencies, resulting in incorrect fetch requests in some instances. A structured evaluation using Python reveals that the model's fetch decisions can be influenced by the surrounding software (harness). 

The post outlines methods for refining decision policies, emphasizes the importance of direct checks for accuracy, and concludes with recommendations for adapting the experiment for different domains. The collaborative effort involved OpenAI and deepsense.ai, referencing specific contributors to the project.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/80a1e008b0a86cea672346288f12fd1012e6b8b7/examples/partners/macro_evals_for_agentic_systems/README.md)
**Source:** openai/openai-cookbook

The blog post discusses a methodology for analyzing handoff patterns in agent traces within electric vehicle order simulations. A significant finding is the repeated handoff from a buildability agent to an escalation agent, which appears in both successful and failed orders, indicating it does not inherently signify poor decision-making. The analysis involves grouping these traces and leveraging saved grades to identify problematic patterns, as detailed in the provided OpenAI Cookbook. Users can replicate the analysis with Python and review metrics such as failure rates and handoff counts. Additionally, Live API usage is suggested for more sophisticated comparisons. The tooling accommodates error-checking and regression testing to ensure the robustness of the analysis. The initiative is a collaboration between OpenAI and Slalom, with noted contributors enhancing the evaluation framework.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/80a1e008b0a86cea672346288f12fd1012e6b8b7/examples/prompting/personalities/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of the OpenAI Responses API to illustrate how an agent's personality can be shaped through specific instructions. It compares four distinct styles of responding to a reimbursement-related question, maintaining factual accuracy while altering the presentation style. The example outlines a fictional travel policy question about meal reimbursements, where each response adheres to a common set of facts yet varies in style—such as Professional, Efficient, Fact-based, and Exploratory. The post provides a detailed guide on how to implement and test the responses using Python scripts, encouraging users to evaluate which style best suits their application needs. The clear distinction between facts and presentation is emphasized, supporting tailored communication depending on the audience.

---

### [chatgpt-agents-sales-meeting-prep.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/chatgpt-agents-sales-meeting-prep.md)
**Source:** openai/openai-cookbook

The blog post indicates that the previous guide has now transitioned to focus on "Building workspace agents in ChatGPT to complete repeatable, end-to-end work." This new resource centers on creating agents within ChatGPT that can efficiently handle tasks that require consistent execution and management throughout various steps of a process. The shift in direction emphasizes enhancing productivity and effectiveness in workplace scenarios by leveraging ChatGPT’s capabilities. For detailed information, readers are directed to the linked guide.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/chatgpt-agents-sales-meeting-prep/README.md)
**Source:** openai/openai-cookbook

The blog post details the creation of a ChatGPT workspace agent designed to streamline sales meeting preparations by integrating calendar functions and document management. Key features include the agent's ability to access team calendars, gather customer feedback from SharePoint, and search for relevant company news to craft detailed meeting briefs. The agent can be scheduled for automated, recurring briefs and can share outputs via email. Prerequisites involve having a compatible ChatGPT workspace, proper app permissions, and user authentication configurations. Users can utilize a conversational builder to design the agent, facilitate high-quality outputs using customizable skills and memory, and multiple testing phases ensure its efficiency. Moreover, the agent can be shared with team members for collaborative use and individual account connections for personalized briefings.

---

### [gpt-oss-safeguard-guide.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss-safeguard-guide.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the user guide for the GPT OSS Safeguard. Users are now directed to access the guide at the new link: [User guide for gpt-oss-safeguard](gpt-oss-safeguard-guide/README.md). This transition aims to streamline the resource's accessibility for users seeking information on GPT OSS Safeguard functionalities and usage.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss-safeguard-guide/README.md)
**Source:** openai/openai-cookbook

OpenAI and ROOST have introduced a user guide for gpt-oss-safeguard, an open-weight reasoning model designed for Trust & Safety applications. This model allows users to create customized safety classifications by writing their policies, which gpt-oss-safeguard adheres to while providing reasoning for its decisions. It supports integration with existing systems, enabling quick updates without retraining.

The guide emphasizes the importance of structured policy prompts and outlines effective writing strategies to enhance the model's performance. It also explains how to use gpt-oss-safeguard across various platforms, including HuggingFace, Ollama, and LM Studio. Key features include a structured harmony response format that separates reasoning from output and flexible policy length options to optimize reasoning capability. The model is tailored for ML/AI engineers, Trust & Safety professionals, and policy creators looking to implement automated content moderation systems.

---

### [build-your-own-fact-checker-cerebras.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/build-your-own-fact-checker-cerebras.md)
**Source:** openai/openai-cookbook

The blog post highlights a migration of a guide focused on building a content fact checker using the GPT-OSS-120B model, Cerebras hardware, and parallel processing techniques. The updated resource is available at the provided link. This shift indicates a focus on enhancing the accessibility and efficiency of developing AI-driven fact-checking tools, leveraging advanced AI models and computing resources.

---

### [fine-tune-transfomers.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/fine-tune-transfomers.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide on fine-tuning with gpt-oss and Hugging Face Transformers. Users are directed to access the updated guide at the new URL provided. This move likely aims to streamline resources and enhance user experience in utilizing these tools for fine-tuning machine learning models.

---

### [handle-raw-cot.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/handle-raw-cot.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide on managing the raw chain of thought in GPT-OSS to a new link. The essence of the guide focuses on practical strategies and methodologies for effectively handling thought processes within the GPT-OSS framework. Readers are directed to the updated resource for detailed insights and instructions.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/handle-raw-cot/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the handling of the raw chain of thought (CoT) in gpt-oss models, emphasizing its significance for analysis and tool calling while cautioning against exposing it to end users. Key announcements include updates on the Harmony/chat template handling, detailing that CoT will be issued to an analysis channel, with guidelines on retaining or dropping analysis messages based on the state of conversation. 

For the Chat Completions API, OpenAI specifies no official handling for CoT but recommends following OpenRouter conventions, including allowing raw CoT in responses unless explicitly excluded. The Responses API has been augmented to feature a new `content` property on reasoning, enabling a summary to be displayed while keeping the raw CoT hidden. Overall, it advises against presenting raw CoT to users due to potential risks and instead supports using a summarized version for safety and clarity.

---

### [run-locally-ollama.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/run-locally-ollama.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide for running GPT-OSS locally using Ollama. Readers are directed to the new location of the guide, which can now be found at the specified link: [How to run gpt-oss locally with Ollama](run-locally-ollama/README.md). The update implies enhancements or improvements in the guide's presentation or content, facilitating easier access to instructions for users interested in utilizing GPT-OSS.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/run-locally-ollama/README.md)
**Source:** openai/openai-cookbook

The blog post outlines how to run OpenAI's gpt-oss models locally using Ollama. Key highlights include:

- **Model Selection**: Users can choose between two models, `gpt-oss:20b` and `gpt-oss:120b`, with associated hardware requirements.
- **Installation & Setup**: Instructions are provided to install Ollama and pull the desired model using simple command-line commands.
- **Chat Interaction**: Users can initiate conversations with the model in a terminal, supported by the Harmony chat template.
- **API Integration**: Ollama offers an OpenAI-compatible API for chat completions and responses, detailing how to utilize it via Python code.
- **Tool Requests**: The model can interact with external functions like weather lookups, enhancing functionality through the Python Agents SDK integration.

This guide serves as a practical resource for developers looking to implement gpt-oss locally.

---

### [run-transformers.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/run-transformers.md)
**Source:** openai/openai-cookbook

The blog post announces that the guide for running GPT-OSS has been relocated to a new document titled "How to run gpt-oss with Transformers." This indicates a restructuring or update of resources, providing users with clearer instructions for integrating GPT-OSS with the Transformers framework. The new guide is expected to enhance user experience by offering streamlined information and improved accessibility. Users are encouraged to refer to the new link for detailed insights and operational guidelines.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/run-transformers/README.md)
**Source:** openai/openai-cookbook

The blog post provides a comprehensive guide on running OpenAI's gpt-oss models (20b and 120b) using Hugging Face's Transformers library. Key highlights include the models' VRAM requirements, with gpt-oss-20b ideal for high-end consumer GPUs and gpt-oss-120b suited for advanced hardware setups. The guide elaborates on quick setup steps, including dependency installation and multi-GPU configuration using `Accelerate`.

Users are instructed on various methods for interacting with the models, including high-level APIs and low-level `generate` calls for more granular control. Additionally, it discusses advanced topics like chat templates for structuring messages, integrating with the openai-harmony library, and implementing distributed inference techniques to enhance performance. The document aims to facilitate both straightforward and complex use cases for developers utilizing these powerful language models.

---

### [verifying-implementations.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/verifying-implementations.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on verifying GPT-OSS implementations. The new link to the guide can be found at [Verifying gpt-oss implementations](verifying-implementations/README.md).

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/gpt-oss/verifying-implementations/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the challenges and guidelines for implementing OpenAI's new gpt-oss models in inference solutions. Key differences from traditional models include the need for developers to manage the OpenAI harmony response format and the handling of chain of thought (CoT) between tool calls, which must be included in the output for proper functioning. Developers are encouraged to utilize the Responses API for better performance, particularly to return raw CoT data. The post provides an overview of verification processes, including a Node.js script to test API compatibility and performance. Additionally, users are advised to conduct evals through the provided test harnesses to ensure the correctness of their implementations. For further details, reference materials, and testing scripts are available in the GitHub repository.

---

### [openai-harmony.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/openai-harmony.md)
**Source:** openai/openai-cookbook

The blog post announces that a guide has transitioned to the OpenAI Harmony Response Format. This new format aims to enhance the structure and readability of responses, promoting a more efficient interaction with users. The guide includes details on how the new format operates, emphasizing its benefits for both developers and end-users. The post encourages readers to familiarize themselves with the updated format to improve their experience. For further details, readers can reference the provided link to the README documentation.

---

### [per_run_spending_controller_responses_api.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/per_run_spending_controller_responses_api.md)
**Source:** openai/openai-cookbook

The blog post announces a relocation of the guide for building a per-run spending controller utilizing the Responses API. It now directs users to a new page dedicated to this topic, which can be found at the provided link. The guide aims to assist users in effectively managing their spending on a per-run basis through the Responses API.

---

### [sop_to_voice_agent_builder.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/articles/sop_to_voice_agent_builder.md)
**Source:** openai/openai-cookbook

The blog post announces the migration of the previous guide to a new location, specifically focused on building a voice agent that adheres to a standard operating procedure (SOP). Users can now access the updated guide through the provided link, which includes detailed examples and workflows for implementing the voice agent. This move emphasizes a structured approach to voice technology integration, ensuring that developers have access to relevant resources for creating effective voice solutions.

---

### [Realtime_eval_guide.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/Realtime_eval_guide.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the Realtime Eval Guide, directing readers to its new location at [evals/realtime_evals/README.md](evals/realtime_evals/README.md). This move aims to streamline access to information regarding real-time evaluations, ensuring that users can easily find and utilize the updated guide. The emphasis is on enhancing user experience by consolidating resources in a more accessible format.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/agent_improvement/README.md)
**Source:** openai/openai-cookbook

The blog post discusses enhancements to the evaluation of agents using the Promptfoo framework, emphasizing offline testing without an API key via Python 3.11 or later. Key features include the ability to replay failed checks and assess agent performance through the audit and edit processes. Users are guided to inspect saved reports, evaluate edits against test criteria, and determine which changes improve agent effectiveness. The article outlines steps to run various scripts for replaying checks, auditing edits, and evaluating prompt comparisons. It highlights critical decision-making points when advancing edits and suggests conducting thorough inspections to maintain accuracy in evaluations. Finally, it discusses the importance of keeping results private and encourages continuous maintenance of improvement loops and testing workflows.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/agent_improvement/guides/agent_improvement_loop/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a comprehensive process for building an agent improvement loop using OpenAI technology, specifically designed for financial analysis. Key components include:

1. **Agent Development**: Create a financial analyst agent utilizing the OpenAI Agents SDK, capable of processing synthetic company data.

2. **Feedback Integration**: Collect human and model-generated feedback post-analysis to enhance the agent's performance.

3. **Evals Creation**: Transform feedback into reusable evaluations using Promptfoo, ensuring that the criteria for success are explicitly documented.

4. **Optimization**: Use HALO to prioritize harness modifications, documenting the process in a developer-friendly format for Codex implementation.

5. **Output Artifacts**: All runs generate comprehensive reports, including risk assessments and summaries that provide accountability and traceability.

The article encourages developers to experiment with the offline replay before engaging in live loops, emphasizing flexibility in automation dependent on user trust and evaluation results.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/agent_improvement/guides/agent_prompt_comparison/README.md)
**Source:** openai/openai-cookbook

The blog post details a method for transforming agent feedback into regression tests for Codex, enhancing the reliability of sales-related claims made by agents. The approach involves running two prompts on a fictional company's records to assess the accuracy of answers regarding audit statuses using tools from the OpenAI Cookbook. Key highlights include generating tests from feedback, validating answers, and comparing results through a local setup. Users can inspect changes before applying them to ensure modifications lead to improvements. The workflow emphasizes creating tests prior to prompt edits, and it demonstrates how to give Codex a single change aimed at reducing errors in data interpretation. Overall, this process aids in improving factual accuracy and citation coverage in agent responses while providing a structured method to track changes and their impacts.

---

### [agent_improvement_loop.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/agent_improvement_loop.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide titled "Build an Agent Improvement Loop with Traces, Evals, and Codex." Users can now access this comprehensive resource at the new link provided. The guide focuses on enhancing agent performance through systematic evaluation and feedback loops using traces and Codex. This shift aims to improve user experience and streamline access to valuable information for developing more effective agents.

---

### [agent_prompt_comparison.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/agent_prompt_comparison.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on converting agent feedback into regression tests specifically for Codex. This guide is now available at the provided link, which outlines the process for utilizing agent prompt comparisons to enhance the performance and reliability of AI agents. The emphasis is on improving agents through systematic testing and integrating user feedback into the development process. This strategic move aims to foster better agent functionality and promote continuous improvement in AI development practices.

---

### [building_reliable_agents_memory_compaction.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/building_reliable_agents_memory_compaction.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on utilizing memory and compaction techniques for reviewing evidence across agent runs. The new location for this guide can be found at the provided link. This update aims to enhance user accessibility to the relevant tools and methodologies for evidence review, ensuring that users can efficiently navigate and utilize memory and compaction for comprehensive analysis.

---

### [context_personalization.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/context_personalization.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide that focuses on context engineering for personalization in the travel agent sector. The new link to the guide is provided, directing readers to explore methods and strategies for enhancing customer experiences through personalized travel services.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/context_personalization/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of context engineering in personalization for travel agents using the OpenAI Agents SDK. It illustrates how to manage traveler preferences, such as seating and meal choices, through an interactive example. Key features include:

- A GitHub repository containing a script for testing personalization functionality without live API calls.
- The ability to remember and manage traveler preferences dynamically across multiple trips, with overrides for specific trips.
- A structured approach to handle preferences, enabling the user to save, update, or clear choices as needed.
- Emphasis on confirming preferences with the traveler before finalizing any changes.
- Guidance on running offline tests, handling user requests, and ensuring data privacy.

Overall, the post serves as a technical guide for developers looking to implement personalized travel solutions using AI.

---

### [security_scanners_with_agents_sdk.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/security_scanners_with_agents_sdk.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide to reviewing scanner findings using the OpenAI Agents SDK. Users seeking to access the updated information can now find it in the designated section titled "Review scanner findings with the OpenAI Agents SDK." This move aims to enhance accessibility and streamline the process for users working with security scanners.

---

### [session_memory.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/session_memory.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide to a new URL, specifically focusing on "Context Engineering - Short-Term Memory Management with Sessions." This indicates an update in the documentation regarding how to manage short-term memory within sessions effectively. Users interested in context engineering and session-based memory management are directed to access the new resource for guidance.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/agents_sdk/session_memory/README.md)
**Source:** openai/openai-cookbook

The blog post introduces new functionalities in the Agents SDK for managing short-term memory during customer interactions. It highlights two strategies: **Trimming**, which involves sending recent turns, and **Summarizing**, which includes a concise record of past customer messages. The post provides instructions for running offline tests without an API key, along with a comparison of live responses to demonstrate the effectiveness of both strategies.

Key findings show that while the trimming method may lead to a lack of critical historical information (resulting in an unknown error), summarizing retains essential context, allowing the agent to recall relevant error codes effectively. The SDK also supports robust session management and validation, allowing for efficient handling of errors and data retention policies. Overall, the article emphasizes the importance of choosing the right strategy based on the workload to optimize customer service interactions.

---

### [audio_understanding_voice_tuning.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/audio/audio_understanding_voice_tuning.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on evaluating and tuning GPT-Live voices, now accessible through the link provided: [Evaluating and tuning GPT-Live voices with Audio Understanding](audio_understanding_voice_tuning/guides/voice-tuning/README.md). The update highlights improvements in audio understanding and the fine-tuning process for voice technologies, emphasizing the importance of audio quality and customization in enhancing user experience. This transition aims to streamline access to resources for optimizing voice applications in various contexts.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/audio/audio_understanding_voice_tuning/README.md)
**Source:** openai/openai-cookbook

The blog post introduces tools for evaluating and fine-tuning GPT-Live voices, offering a walkthrough for assessing pronunciation changes, regional delivery, and language adherence in conversations. Key resources include a companion guide for designing listening tests and various saved audio recordings in Hindi, Spanish, and Arabic. Users can run a local listening app with Node.js to play back audio or execute Python scripts to analyze results without needing API keys. Additionally, users can conduct live trials using a specific API setup, enabling evaluation of pronunciation and conversation quality. Steps for planning conversation comparisons and testing specific edits, alongside a local testing framework for both browser and Python tests, are provided. Overall, the post presents a comprehensive framework for voice tuning and evaluation in multi-lingual conversational AI applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/audio/audio_understanding_voice_tuning/guides/conversation-evaluation/README.md)
**Source:** openai/openai-cookbook

The blog post details a guide for evaluating and tuning voices in GPT-Live conversations using audio understanding. It highlights the limitations of manually reviewing audio and the advantages of utilizing OpenAI's models to assess live or recorded audio for various attributes such as pronunciation, pacing, and voice consistency. The guide outlines a four-stage audio evaluation loop that includes recording, evaluation, revision, and comparison, enabling developers to refine voice interactions systematically. Key features discussed include the ability to create custom voices from recordings or descriptions, and the use of session instructions to guide voice behavior. Examples and resources for implementation are provided, making it accessible for developers working in multiple languages. Overall, the approach streamlines the process of improving voice assistant performance through iterative tuning.

---

### [audio_understanding_voice_tuning_guide.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/audio/audio_understanding_voice_tuning_guide.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on evaluating and tuning GPT-Live conversations, specifically related to audio understanding. The updated guide can now be found at the new URL: [Guide on Evaluating & Tuning GPT-Live Conversations with Audio Understanding](audio_understanding_voice_tuning/guides/conversation-evaluation/README.md). This change aims to provide users with enhanced resources for improving the interaction quality of AI-driven conversations through better audio comprehension.

---

### [voice_agent_evaluation.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/audio/voice_agent_evaluation.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the evaluation guide for GPT-Live, now hosted at the specified link. Users seeking to access the guide can find comprehensive information on the evaluation of the Duplex voice agent at the new location. The move is likely aimed at improving accessibility and organization of resources related to GPT-Live evaluations.

---

### [codex_prompting_guide.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/codex/codex_prompting_guide.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide to the "Codex Prompting Guide." Users are directed to access the updated resource at the specified link, indicating a restructuring or enhancement of the prompting content available for Codex. This move aims to improve user experience and provide clearer instructions and insights regarding prompt usage in Codex applications.

---

### [secure_quality_gitlab.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/codex/secure_quality_gitlab.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide that focuses on automating code quality and security fixes using Codex CLI within GitLab. The new location for the guide is provided as a link to the README file in the secure quality GitLab repository. This transition aims to enhance accessibility and organization for users seeking to improve coding practices and security measures through automation tools offered by Codex CLI.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/codex/secure_quality_gitlab/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the integration of OpenAI’s Codex CLI with GitLab pipelines to enhance code quality and security assessments. Key announcements include the ability to generate CodeClimate JSON reports for code quality and to process existing SAST results to provide actionable remediation steps. 

Codex CLI automates the generation of structured, machine-readable reports within GitLab, allowing teams to surface contextual code issues and consolidate security findings while ranking them by exploitability. The article offers detailed examples on how to set up CI/CD jobs using Codex CLI for both code quality reports and security remediation, emphasizing benefits such as consistency, context awareness, and immediate actionable feedback. Handling various coding stacks, the integration aims to elevate code reviews beyond traditional rule-based systems, ensuring robust and maintainable code deployment.

---

### [moving-from-openai-evals-to-promptfoo.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/evaluation/moving-from-openai-evals-to-promptfoo.md)
**Source:** openai/openai-cookbook

The blog post announces the migration of the guide on verifying OpenAI Evals to a new platform called Promptfoo. Users are directed to the updated README.md file for detailed instructions and information regarding the migration process. This transition aims to provide better resources and support for evaluating OpenAI models.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/gpt-oss/fact_checker/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a framework for building a fact checker using gpt-oss, Cerebras, and Parallel technologies. The key process involves breaking down articles into checkable claims, sourcing independent evidence, and reviewing citations for each claim.

Users are guided on how to run the example locally using Python 3.12, and effective code snippets are provided for testing. The framework allows validation of claims with a simple verdict structure, where users can examine the model's output based on source reliability.

The tool offers options to check claims from text or URLs, and it emphasizes the importance of using independent sources for high-stakes claims. A disclaimer highlights that results are untrusted input, necessitating careful review.

This educational initiative was created by OpenAI in collaboration with Cerebras Systems and Parallel Web Systems, with contributions from several individuals. The original notebook is made available for further exploration.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/gpt-oss/fine_tuning/README.md)
**Source:** openai/openai-cookbook

The blog post by Edward Beeching, Quentin Gallouédec, and Lewis Tunstall details the fine-tuning of OpenAI's multilingual reasoning model, gpt-oss-20b, using Hugging Face's tools. The authors showcase how to configure the model for effective reasoning in multiple languages through the "reasoning language" instruction and supervised fine-tuning with the TRL library on the Multilingual Thinking dataset.

Key steps include setting up a suitable GPU environment, preparing the dataset with chat templates, and implementing low-rank adaptation (LoRA) to train select weights while keeping the base model intact. The guide emphasizes running local training, saving adapter configurations, and ultimately evaluating the model's performance in various languages to ensure accurate reasoning and language adherence. The process aims to enhance the model's reasoning capabilities across different languages, indicating its versatility in multilingual contexts.

---

### [migrating_from_whisper_to_gpt_transcribe.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/migrating_from_whisper_to_gpt_transcribe.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide for transitioning from Whisper to the new technologies GPT-Transcribe and GPT-Live-Transcribe. It provides a link to the updated README file, which details the migration process and outlines the features of the new transcription tools. The shift aims to enhance audio transcription capabilities, offering improved performance and user experience. Users are encouraged to review the updated guide to facilitate a smooth transition.

---

### [document_and_multimodal_understanding_tips.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/multimodal/document_and_multimodal_understanding_tips.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide to the "Responses API," emphasizing its capabilities for reading documents and verifying visual evidence. The new location for this resource aims to improve accessibility and clarity for users.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/multimodal/document_understanding/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Responses API for verifying document interpretation, specifically focusing on tasks like reading handwritten data and checking visual evidence. Key functionalities include handling potential errors in data extraction, such as misread handwriting or incorrect associations between fields. The API can isolate specific document sections and enforce answer fidelity using detailed settings and structured outputs. The post provides code examples for both local and live testing, emphasizing the importance of accurate cropping and reading techniques. Additionally, it discusses the need to validate results against reference data, thereby ensuring the integrity of the outputs. Finally, it involves setting up the environment for execution and highlights necessary precautions with sensitive information.

---

### [grounded_spatial_reasoning_layouts.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/multimodal/grounded_spatial_reasoning_layouts.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide that focuses on evaluating floor plans using vision and structured outputs. The new link for accessing this guide is provided as [Evaluate a floor plan with vision and Structured Outputs](floorplan/README.md).

---

### [image_evals.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/multimodal/image_evals.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide to "Image Evals for Image Generation and Editing Use Cases." The new link directs users to comprehensive resources related to evaluating image generation and editing applications. This move aims to streamline access to information and enhance user experience for developers and researchers in the field.

---

### [transparent-image-assets-for-campaigns-and-presentations.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/multimodal/transparent-image-assets-for-campaigns-and-presentations.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on generating and checking transparent PNG assets. The new link to access this resource is provided, directing users to the updated README document. The guide likely includes instructions and best practices for handling transparent PNG files, enhancing the usability and efficiency of digital asset management.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a cookbook for building a private flight assistant using the OpenAI Agents SDK and Amazon Bedrock. The fictional airline, Eliza Airlines, offers non-bookable flights for demonstration purposes. Key features include connecting ChatGPT to a tool server via OpenAI Secure MCP Tunnel, running workflows with Bedrock models, and utilizing a structured input/output protocol through the Model Context Protocol (MCP). Users can run a local example, evaluate agent responses, and verify traces. The cookbook provides comprehensive steps for local setup, testing, and optional integration with an existing Amazon Bedrock AgentCore Runtime. Additionally, it covers essential prerequisites and step-by-step guidance for establishing a ChatGPT plugin connection, enhancing development flexibility and observability in a controlled environment.

---

### [openai-agentkit-cookbook.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/docs/openai-agentkit-cookbook.md)
**Source:** openai/openai-cookbook

The blog post introduces a comprehensive guide for building ChatGPT plugins using the OpenAI Agents SDK in conjunction with Amazon Bedrock AgentCore. Key features include a local MCP (Model Control Plane) topology that enables communication through a secure tunnel, facilitating seamless integration with AWS services. 

The implementation details cover essential components such as the `runtime-agent` scripts for managing workflows and interaction points, alongside a `mcp-adapter` that exposes specific tools for querying flight information. The guide outlines two operational modes: a default local mode and an optional deployed mode for scalable production uses.

Additionally, the architecture supports strict validation of inputs and outputs, ensuring data integrity. Advanced telemetry options with AWS observability and the ability to integrate enterprise services reinforce the robustness of the setup. Finally, the post highlights testing and evaluation workflows essential for maintaining application quality and performance.

---

### [chatgpt_agents_sdk_aws_agentcore_cookbook.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/notebooks/chatgpt_agents_sdk_aws_agentcore_cookbook.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on building a ChatGPT plugin using the OpenAI Agents SDK and Amazon Bedrock AgentCore. Users can now access the updated and comprehensive guide at the provided link. This move aims to streamline resources for developers interested in creating plugins that integrate these advanced technologies.

---

### [evidence_grounded_aml_agent_with_bedrock.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/evidence_grounded_aml_agent_with_bedrock.md)
**Source:** openai/openai-cookbook

The blog post announces the transition of a guide to "AML Analysis with the Agents SDK on Amazon Bedrock." The new resource focuses on leveraging Amazon's Bedrock platform to enhance AML (Anti-Money Laundering) analysis capabilities using the Agents SDK. This guides users on implementing and utilizing the SDK for improved AML strategies and practices within the Bedrock environment. Further details can be found in the linked README document.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/evidence_grounded_aml_agent_with_bedrock/README.md)
**Source:** openai/openai-cookbook

The blog post discusses a synthetic anti-money laundering (AML) analysis conducted using the OpenAI Agents SDK and GPT-5.6 Sol on Amazon Bedrock. The example showcases two operational paths: a deterministic offline assessment that requires no external model calls, and an explicit opt-in path with read-only tools. The workflow is designed to ensure validation of claims and involves human qualification before any drafting can commence.

Key features include a structured output schema for machine-checkable claims, distinct boundaries for evidence, model proposals, and human oversight, as well as options for incorporating AWS credentials for deeper analysis. The post emphasizes the importance of validation checks, separate testing for various claim types, and maintaining a clear audit trail for rejections and approvals. Importantly, this example is intended for learning purposes, not for direct production use, as real implementations would require more comprehensive compliance and security measures.

---

### [openai_models_with_amazon_bedrock.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/openai_models_with_amazon_bedrock.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide titled "Getting Started with OpenAI Models on Amazon Bedrock." Readers are directed to the updated link for access to comprehensive information on utilizing OpenAI models within the Amazon Bedrock platform. This move aims to enhance user experience by providing a centralized resource for setup and integration.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/openai_models_with_amazon_bedrock/README.md)
**Source:** openai/openai-cookbook

The blog post "Getting Started with OpenAI Models on Amazon Bedrock" outlines the implementation of OpenAI-compatible models on Amazon Bedrock, focusing on a support-assistant workflow for a fictional retailer, BrightCart. Key announcements include the use of an OpenAI-compatible Responses API to enhance text generation and structured outputs for various production workflows.

The post details step-by-step processes for configuring the environment, utilizing both raw HTTPS and OpenAI Python SDK calls, generating structured JSON outputs, and managing application-controlled functions. It emphasizes the importance of response lifecycle management, including prompt caching, background processing, and state management.

Additionally, it provides sample code snippets for configuring model endpoints, validating responses, and executing function calls. The tutorial encourages testing using an offline script without requiring credentials, ensuring efficiency while developing workflows with Amazon Bedrock and OpenAI models.

---

### [policy_to_review_prior_authorization_agents_sdk_agentcore.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/policy_to_review_prior_authorization_agents_sdk_agentcore.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide that assists users in building a prior authorization review assistant. The guide has now moved to a new link: "Build a prior authorization review assistant with the OpenAI Agents SDK and Amazon Bedrock AgentCore." This indicates a focus on integrating OpenAI's technology with Amazon's services to enhance the efficiency of prior authorization processes. Users can expect detailed instructions and resources in the new location to facilitate the development of their assistants.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/partners/AWS/policy_to_review_prior_authorization_agents_sdk_agentcore/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the process of creating a prior authorization review assistant using the OpenAI Agents SDK and Amazon Bedrock AgentCore. The application evaluates prior authorization submissions against public Centers for Medicare & Medicaid Services (CMS) policy documents, generating assessments for human reviewers without making coverage decisions. Key steps include:

1. Configuring the environment and integrating the necessary tools.
2. Building an application that leverages OpenAI's models to extract, validate, and assess clinical evidence.
3. Deploying the application to Amazon Bedrock AgentCore to ensure effective processing.
4. Utilizing a managed knowledge base for policy retrieval and rigorous validation of policy matches.

The application operates sequentially through three designated agents to ensure accuracy before human review, focusing on synthesizing clinical values and managing evidence properly. It emphasizes that only qualified reviewers should finalize decisions based on the assessments provided.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/responses/run_budget/README.md)
**Source:** openai/openai-cookbook

The blog post discusses how to build a per-run spending controller using the Responses API, enabling support agents to manage their budget for model tokens on a ticket-by-ticket basis. Key features include reserving estimated costs before sending requests and settling reservations based on actual usage. The controller utilizes Python and runs offline, recording costs associated with model drafts while preventing overspending. It highlights the significance of reserving funds appropriately, estimating potential request costs, and handling timeouts effectively to avoid double spending. Additional functionalities such as live testing, managing token counts, and the need for a shared database for multiple workers are also addressed. The post concludes with instructions for testing and maintaining the sample code in line with updated pricing and features.

---

### [skills_in_api.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/skills_in_api.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide to running a CSV analysis skill with hosted shell. The updated resource can now be found at the designated link, which provides enhanced instructions for utilizing the CSV analysis skill. This move aims to streamline the analysis process and improve accessibility for users.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/vector_databases/oracle_db/README.md)
**Source:** openai/openai-cookbook

The blog post introduces practical examples integrating OpenAI, LangChain, and Oracle AI Database for vector search and durable agent memory. It highlights a main notebook titled `oracle_vector_search_langchain.ipynb`, which guides users through creating a semantic search workflow. Key components include using OpenAI embeddings for text vectorization, LangChain for abstraction in vector handling, and Oracle AI Database for storage and retrieval of these vectors. The tutorial outlines steps to connect to the database, configure embeddings, and run similarity searches. The integration is designed to simplify the development of applications leveraging vector search capabilities, particularly for developers familiar with Oracle. Users are encouraged to extend the example by incorporating their own data and enhancing functionality for larger applications.

---

### [deep_research_openai_agents.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/vector_databases/oracle_db/deep_research_openai_agents.md)
**Source:** openai/openai-cookbook

The blog post highlights the relocation of a guide focused on enabling long-term agent memory within the Oracle AI Agent framework. Users can now access enhanced resources and documentation via the new link provided. The guide is expected to facilitate improved integration and utilization of long-term memory features in AI agents, which can lead to more effective and personalized interactions. The announcement emphasizes Oracle's commitment to advancing AI agent functionalities and supporting developers in implementing these capabilities.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/a2c13cb81ad8777c38101328dc6a9b210d0bceb8/examples/vector_databases/oracle_db/deep_research_openai_agents/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a framework for enhancing long-term agent memory using Oracle AI Agent Memory within the OpenAI Agents SDK. It emphasizes the need for agents to maintain durable memories of research findings to support seamless continuity across sessions. The example features a deep research agent focused on human genome exploration, showcasing a setup that integrates session persistence with a memory layer powered by Oracle AI Database.

Key operational modes for AI agent applications are outlined, with a focus on the deep research mode, which emphasizes memory's role in accumulating findings. The post details the implementation of the `Session` protocol, how to save and recall research findings, and the distinction between short-term session items and long-term memory for effective reusability. Essential insights regarding memory management, instruction guiding, and testing continuity are provided, highlighting the system’s practical applications in research settings.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6b622fd02f8decb1d049e9d60fd69e81f7a6ea42/examples/audio/speaker_aware_meeting_intelligence/README.md)
**Source:** openai/openai-cookbook

The blog post details a new feature using OpenAI's audio understanding capabilities to enhance the accuracy of meeting notes by linking them back to specific speakers. By leveraging labeled transcripts and structured outputs, users can generate concise briefs that cite corresponding turns from the audio. This approach helps ensure that action items are correctly attributed, reducing the risk of misassignments. The post provides a step-by-step guide for checking and verifying a promise mentioned in a meeting, including coding examples to extract and validate evidence from transcripts. Users are encouraged to review each note's source and speaker attribution, as errors can occur during parsing. Additionally, the integration of audio processing capabilities allows for the handling of real conversation recordings, ensuring comprehensive tracking of discussions and commitments made.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6b622fd02f8decb1d049e9d60fd69e81f7a6ea42/examples/codex/iterative_repair/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the process of building iterative repair loops using Codex for improving example code through systematic edits. Key features include local scoring methods, hash checks of input files, and structured review of edits within a defined budget of three passes per case. The workflow emphasizes applying changes iteratively while validating output at each step. It provides instructions for running offline tests and utilizing the Codex CLI to automate the process, with emphasis on maintaining a tidy record of all changes and results. Additional guidance is offered for investigating issues and ensuring the integrity of the input files and edits. Overall, this serves as a foundational approach to refining Python examples for better clarity and accuracy through Codex's capabilities.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6b622fd02f8decb1d049e9d60fd69e81f7a6ea42/examples/decisions/product_content_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API, designed to enhance product and campaign image reviews for retailers. By guiding requests through focused questions regarding product attributes and necessary campaign disclosures, it minimizes error in submissions. The walkthrough presents scenarios with varying image attributes, such as color changes or cropped views, to highlight how the API distinguishes between acceptable and unacceptable deviations from predefined standards. 

Key features include the ability to assess images based on detailed criteria (e.g., listing color, listing detail) and ensuring campaign assets meet specific editorial requirements. The blog also outlines how to automate the review process, evaluate mismatches, and request additional evidence when needed. Finally, it emphasizes the testing methods for the API's implementation, ensuring accuracy in live scenarios versus offline assessments.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6b622fd02f8decb1d049e9d60fd69e81f7a6ea42/examples/partners/schemaflow_design_guide/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of the OpenAI Agents SDK to safely rehearse database changes, particularly in migration processes. It highlights a scenario involving loyalty tier changes from Bronze to Gold, emphasizing the importance of migrating only the current data while avoiding mistakes. Key features include the SchemaFlow tool that validates SQL requests and proposed plans, followed by an isolated rehearsal on a PostgreSQL instance to test the migration script.

The post outlines the steps taken to read the request, prepare the proposal, conduct rehearsals, and ensure accurate database operations without data loss or errors. It introduces tools like `uv`, Python scripts for execution, and checks against migration issues. The final sections mention the validation process using Node.js, encouraging users to test and troubleshoot effectively while collaborating with OpenAI and partners.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6b622fd02f8decb1d049e9d60fd69e81f7a6ea42/examples/partners/temporal_agents_with_knowledge_graphs/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a time-aware knowledge graph system that allows users to track changes in company financials, specifically long-term debt, over time using historical earnings call excerpts. By querying data from specific cutoff dates, it enables precise analysis of reported balances and their changes. The example emphasizes the importance of context, detailing relationships such as **product → issuer → reported balance** and how these are maintained in a SQLite database with historical accuracy. Technical instructions are provided for setting up and running the example using Python and OpenAI's tools, illustrating data retrieval and processing, error handling, and model extraction for facts. Additionally, it highlights the significance of preserving historical data for accurate responses and includes considerations for testing and reviewing the implementation.

---

### [Build_iterative_repair_loops_with_Codex.md](https://github.com/openai/openai-cookbook/blob/06910fa712c9149e231940f2225b228e4743ab72/examples/codex/Build_iterative_repair_loops_with_Codex.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide for building iterative repair loops using Codex to a new URL, specifically [Build iterative repair loops with Codex](iterative_repair/README.md). This move aims to provide users with a more focused and streamlined resource for developing iterative repair loops, enhancing their experience and accessibility to relevant content. Users are encouraged to visit the new link for updated information and guidance on utilizing Codex effectively.

---

### [code_modernization.md](https://github.com/openai/openai-cookbook/blob/06910fa712c9149e231940f2225b228e4743ab72/examples/codex/code_modernization.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide on modernizing codebases with Codex to a new section, specifically titled "Modernizing your codebase with Codex." This relocation implies an updated focus and likely enhances the accessibility and organization of resources related to code modernization. Users are encouraged to refer to the new guide for the latest insights and methodologies in updating and improving their codebases effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/06910fa712c9149e231940f2225b228e4743ab72/examples/codex/goals/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of "Goals" in Codex for improving performance in scenarios like slow checkout processes. Codex can determine optimal configurations based on specified goals, with correctness tests ensuring reliability. The Quickstart section outlines how to set up a goal, emphasizing the need to define an outcome and criteria for verification. Users can interact with Codex through a command line interface to set goals, verify results, and manage longer tasks effectively. The post also introduces a practical exercise where users can determine the smallest worker count needed to achieve specific latency benchmarks while passing correctness tests. Additionally, it highlights the importance of documenting evidence in research tasks. Overall, the blog promotes a structured approach to leveraging Codex's capabilities for performance optimization while ensuring accuracy.

---

### [iterating-development-workflows-with-codex.md](https://github.com/openai/openai-cookbook/blob/06910fa712c9149e231940f2225b228e4743ab72/examples/codex/iterating-development-workflows-with-codex.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide that focuses on improving development workflows using Codex. The new link directs readers to a dedicated page titled "Iterating Development Workflows with Codex," which suggests an emphasis on enhancing and refining workflows through the application of Codex technology. Readers are encouraged to visit the new page for detailed insights and methodologies regarding effective workflow iteration.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/06910fa712c9149e231940f2225b228e4743ab72/examples/codex/reporting_parity/README.md)
**Source:** openai/openai-cookbook

The blog post discusses modernizing codebases using Codex to diagnose and migrate reporting systems, particularly from COBOL. It outlines the use of a parity check by comparing outputs from two implementations to identify discrepancies. A practical example provided allows users to run tests offline without needing access to legacy systems. Key steps include running a Python script to reproduce and analyze failures, asking Codex to identify rounding rules, and verifying results against established standards. 

Additionally, the article presents a systematic approach for a COBOL migration pilot, highlighting documentation needs, behavior tracing, and testing protocols. A detailed framework for establishing and validating migration plans is also provided, emphasizing the importance of maintaining accurate references and performing rigorous comparisons throughout the modernization process.

---

### [using_goals_in_codex.md](https://github.com/openai/openai-cookbook/blob/06910fa712c9149e231940f2225b228e4743ab72/examples/codex/using_goals_in_codex.md)
**Source:** openai/openai-cookbook

The blog post announces that the guide on using goals has been relocated to a new link titled "Using Goals in Codex." Readers are directed to access the updated guide at the specified URL for detailed information on the topic.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/06910fa712c9149e231940f2225b228e4743ab72/examples/codex/workflow_review/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the iterative development of a to-do list app utilizing Codex, emphasizing structured workflows across various project phases. Key features include a systematic approach to managing files through essential plans, build logs, and recorded contexts for each phases of development. The post details a Python-based checker that allows users to validate proposals before any file writing occurs, ensuring adherence to agreed-upon plans. Specific commands guide users through offline and live checks, involving both validation and verification processes, highlighting the importance of maintaining project standards and documentation. Additional recommendations focus on further separating instructions, defining success criteria, and establishing reusable prompts for different phases, ultimately promoting a disciplined and thorough development methodology. The post concludes by stressing the need for maintaining clear documentation and context as projects evolve.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/d2f35695039596d5283364c37565e639fde8f70f/examples/agents_api/migrate-from-claude-managed-agents/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the process of migrating from Claude Managed Agents to the OpenAI Agents API, detailing essential steps and features. It emphasizes the importance of establishing a baseline by recording example conversations to ensure accurate tool calls and responses. The migration steps include using the Python SDK for event handling, defining order lookups with consistent argument schemas, and ensuring that tool results are accurately matched to their corresponding calls. 

Key features include maintaining conversation continuity within a single API session, utilizing the SDK's ability to handle function calls, and implementing authorization checks for order lookups. Additionally, it offers insights on running tests, managing multi-agent workflows, and handling conversations during the transition. The post encourages developers to follow established migration guides for a seamless experience.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/d2f35695039596d5283364c37565e639fde8f70f/examples/agents_sdk/migrate-from-claude-agent-sdk/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the migration from the Claude Agent SDK to the OpenAI Agents SDK, illustrating the transition with a travel assistant example. Key features highlighted include verifying tool calls and decision-making processes through a Python application that evaluates refundable flight options, demonstrating compliance with a specified budget. The post outlines defining essential unchanged functionalities, porting tools, and modifying the agent loop while maintaining established policies. It emphasizes the need for local testing of the migrated advisor, employing sample code to ensure consistency in recommendations. Approval mechanisms for side effects, such as adding checked baggage, are also introduced, showcasing how to implement user reviews for decision-making. Overall, the article serves as a comprehensive migration guide with practical examples, emphasizing thorough testing and validation of the migrated functionalities.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/d2f35695039596d5283364c37565e639fde8f70f/examples/completions_usage_api/README.md)
**Source:** openai/openai-cookbook

The blog post outlines how to monitor project usage and costs using the Admin API. Key features include measuring tokens and analyzing cost contributions with a focus on separating usage and costs when building dashboards. A Python example is provided for fetching completions usage and costs over two full UTC days, verifying expenses, and handling pagination correctly. Visualizations can be created to chart daily token usage and costs using Matplotlib. The author emphasizes the importance of managing and verifying API keys securely and maintaining accurate data reporting to ensure reliable dashboard updates. Overall, the post serves as a comprehensive guide for project managers to track and visualize their usage and costs effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/agents_sdk/computer_use_with_daytona/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the integration of the Agents SDK's Computer Use tool with a Daytona sandbox to automate desktop tasks. It outlines how the agent can interact with a Linux desktop environment through a series of primitives like screenshot, click, and type, effectively allowing for end-to-end automation of tasks such as form filling. The example demonstrates an agent completing a multi-section registration form in a sandboxed environment, with results recorded in an MP4 format.

Key features include the support for any object implementing the `AsyncComputer` interface and an easily adaptable structure for various forms and interfaces. The post also emphasizes the importance of environment setup and security precautions when using sensitive data. Finally, it suggests potential extensions, such as automating different types of forms and evaluations, showcasing the versatility of this automation framework.

---

### [computer_use_with_daytona.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/agents_sdk/computer_use_with_daytona/computer_use_with_daytona.md)
**Source:** openai/openai-cookbook

The blog post announces a shift in the guide's content, which has now been relocated to a new section titled "Computer Use Agents in Daytona Sandboxes." The new location is accessible through a link to the README.md file. This change indicates an organizational update aimed at streamlining resources related to computer use agents within the Daytona sandbox environment. Users are encouraged to refer to the updated guide for information and guidance on the subject.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/audio/diarization/README.md)
**Source:** openai/openai-cookbook

The blog post discusses enhancements in speaker diarization using the OpenAI Responses API, focusing on improved transcription accuracy when multiple speakers talk simultaneously. Key features include the ability to draft transcripts, replay segments of audio for clarity, and score words and speaker assignments separately. The post outlines a process for evaluating transcripts using synthetic data, including Python-based scripts to inspect scores offline and compare results against human references. Additionally, it describes how to send recordings to the API for review, detailing the steps and tools used for audio analysis. The significance of two metrics—Word Error Rate (WER) and Diarization Error Rate (DER)—is emphasized to assess transcription quality. By ensuring consistent speaker labels and refining transcript drafts, users can enhance the overall accuracy of speaker identification in audio recordings.

---

### [audio_understanding_diarization.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/audio/diarization/audio_understanding_diarization.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide that focuses on reviewing speaker labels and timing in conjunction with audio understanding. Users are directed to access the updated guide via a provided link. The emphasis is on enhancing accuracy in audio transcription and speaker identification, which is crucial for effective communication analysis.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/audio/speaker_aware_meeting_intelligence/sample/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the steps and tools for reviewing a meeting brief using audio understanding capabilities. Key features include:

1. **Audio Understanding**: It enables users to track commitments made during meetings, even when multiple participants speak simultaneously.
   
2. **Offline Processing**: The `brief.py` script generates a review copy from a saved transcript without sending data externally.

3. **Testing Extraction**: The post details how to set up and test extraction from known promises using specific commands, emphasizing the importance of precision and recall metrics in evaluating promise tracking.

4. **Audio Brief Generation**: Users can create briefs from audio files, requiring FFmpeg installation and careful handling of sensitive content.

5. **Reviewed Transcript Utilization**: Instructions are provided for using trusted local JSON files for summarization, with an emphasis on data security and accuracy checks.

6. **Maintenance Note**: The sample script is identified as a candidate for future updates, pending further review and maintenance plans.

---

### [speaker_aware_meeting_intelligence.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/audio/speaker_aware_meeting_intelligence/speaker_aware_meeting_intelligence.md)
**Source:** openai/openai-cookbook

The blog post informs readers that the guide has been relocated to a new section titled "Trace meeting notes back to the speaker." This change indicates an emphasis on improving the organization and accessibility of content related to tracking meeting notes and attributing them to the respective speakers. For further details, readers are directed to refer to the updated README.md link.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/chatgpt/chatgpt_prompt_guide/README.md)
**Source:** openai/openai-cookbook

The blog post "ChatGPT Enterprise: Practical prompt engineering for everyday work" serves as a practical guide for Enterprise users seeking to optimize their interactions with ChatGPT without needing advanced expertise. It emphasizes the importance of clear and effective prompt design to achieve reliable outputs. Key recommendations include treating prompts like task handoffs, scoping them effectively, and structuring them with headings for clarity. Users are encouraged to install a new Skill to streamline prompt engineering. The article underscores the iterative nature of prompting, advocating for continuous refinement to enhance output accuracy. Practical examples illustrate the evolution of simple prompts into more effective versions, aiming to empower users in tasks like document summarization and content creation.

---

### [chatgpt_prompt_guide.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/chatgpt/chatgpt_prompt_guide/chatgpt_prompt_guide.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide specifically designed for practical prompt engineering within the ChatGPT Enterprise context. The new resource, titled "ChatGPT Enterprise: Practical prompt engineering for everyday work," offers insights and strategies for effectively utilizing prompt engineering to enhance productivity in professional environments. The update suggests a focus on practical applications aimed at everyday tasks, emphasizing utility for enterprise users.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/chatgpt/sharepoint_site_access/README.md)
**Source:** openai/openai-cookbook

The blog post announces the capabilities of the ChatGPT Admin API for managing access to SharePoint sites. Administrators can limit SharePoint app access to designated site collections by resolving SharePoint URLs into Microsoft Graph identifiers. The provided administration script, `sharepoint_site_access_admin.py`, allows users to add, inspect, and remove sites from an allowlist using Python, while preserving existing entries and requiring explicit confirmations for major changes. Key features include support for CSV input files, idempotency, and the ability to preview changes before committing them. Prerequisites include Python 3.10+, a ChatGPT workspace ID, and specific API key permissions. The post also outlines how to troubleshoot common issues and highlights the importance of storing credentials securely.

---

### [sharepoint_site_access.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/chatgpt/sharepoint_site_access/sharepoint_site_access.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of the guide focused on managing SharePoint site access using the ChatGPT Admin API. Users can now find the updated documentation in the specified README.md file, which presumably includes new features, functionalities, or best practices for utilizing the API effectively.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/chatgpt/workspace_agents/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a new feature that allows the API to trigger Workspace Agents in ChatGPT, enabling teams to streamline workflows by automating repeatable tasks. API-triggered runs are asynchronous, allowing external systems to initiate saved workflows. Key steps involve creating a Workspace Agent with specific instructions for writing output, connecting an output destination, and configuring an API channel with a unique trigger ID.

The tutorial provides a Python-based example for implementing this feature, including prerequisites such as enabling Workspace Agents, setting permissions, and getting access tokens. Key actions are outlined, including how to send source events and handle responses from the API. Error handling and a production checklist are also included to ensure smooth operation. Overall, this feature enhances integration capabilities and efficiency for users of ChatGPT's Workspace Agents.

---

### [workspace-agents-api-trigger.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/chatgpt/workspace_agents/workspace-agents-api-trigger.md)
**Source:** openai/openai-cookbook

The blog post announces that the guide previously available has transitioned to a new location titled "Trigger a Workspace Agent from the API." Users are encouraged to refer to the updated link for detailed instructions and information regarding the API integration for triggering workspace agents. This shift indicates an emphasis on providing clearer guidance and resources for developers implementing this functionality.

---

### [completions_usage_api.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/completions_usage_api.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide to a new resource titled "Monitor project usage and costs with the Admin API." This shift indicates an update or enhancement in how users can track and manage their project's resource usage and associated costs. The new guide is expected to provide essential information for efficiently utilizing the Admin API for monitoring purposes. Users are encouraged to follow the new link for the latest insights and tools related to project management and cost optimization.

---

### [prompt_personalities.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/prompting/prompt_personalities.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on shaping an agent's personality through specific instructions. It directs readers to the new link for the guide, which can be found in the "personalities" section. This update emphasizes the importance of customizing an agent's personality to enhance user interactions and engagement.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/voice_solutions/realtime_translation_guide/README.md)
**Source:** openai/openai-cookbook

The blog post introduces `gpt-realtime-translate`, a model designed for live speech-to-speech translation, optimized for interpretation. Key features include its ability to detect source language and provide translated audio while maintaining low latency, making it suitable for multilingual broadcasts, phone calls, and video conversations. 

Two main applications highlighted are broadcast-style translation for events like webinars and conversational translation for interactions across languages. The article details the process of building live translation capabilities through browser tab audio, Twilio phone calls, and video calls using LiveKit. 

Developers are guided to set up WebRTC and WebSockets for seamless integration, with demos available for each application type. The model supports over 70 input languages and 13 output languages, focusing on enabling multilingual communication rather than creating voice agents. Recommendations for best practices, API usage, and production considerations are also provided.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/031a9b0e745e91ee6bb273aef601bee7ce4d414b/examples/voice_solutions/realtime_translation_guide/browser-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a feature that utilizes OpenAI's Realtime API for translating audio in browser tabs. Users can play an English recording in one tab while receiving Spanish translations with live captions in another. The setup involves running a local server with Node.js and a React application to facilitate audio transmission to OpenAI over WebRTC, ensuring the API key remains secure.

Instructions are provided for running the demo locally, including installation prerequisites and environment variables setup. The post details the technical aspects of the SDK integration, explaining how the server and browser components interact to achieve live translation. It also covers verification processes through CI checks and includes a command for initiating a paid WebSocket translation session. The demo showcases the system's capabilities, highlighting its adaptability for various languages.

---

### [optimizing_agents_for_cost_and_quality.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/agent_optimization/optimizing_agents_for_cost_and_quality.md)
**Source:** openai/openai-cookbook

The blog post announces a new guide focused on measuring cost and quality on the same support tickets. It suggests that this integration can enhance performance evaluation and resource allocation in support operations. The guide is now accessible at the provided link, redirecting readers to detailed methodologies and metrics for effective analysis in customer support frameworks.

---

### [sandboxed_code_migration_agent.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/agents_sdk/sandboxed-code-migration/sandboxed_code_migration_agent.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on migrating a legacy codebase using sandbox agents. The new destination for the guide is indicated as "Migrate a legacy codebase with sandbox agents" in the README.md file. This update highlights a strategic shift in resources aimed at improving accessibility and user understanding of the migration process. Users are encouraged to refer to the new guide for comprehensive instructions and best practices related to this topic.

---

### [product_content_review.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/decisions/product_content_review/product_content_review.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on identifying product and campaign mistakes using the Decisions API. The new link directs users to the updated resource, emphasizing the utility of the Decisions API in enhancing decision-making processes related to product and campaign management. This shift aims to streamline access to valuable insights and tools for users looking to improve their operational strategies. For detailed guidance and implementation strategies, readers are encouraged to refer to the linked document.

---

### [gpt_live_guardrails.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/gpt_live_guardrails/gpt_live_guardrails.md)
**Source:** openai/openai-cookbook

The blog post announces the transition of the guide to "Building Guardrails for GPT-Live Voice Agents." This move emphasizes the importance of implementing protective measures in the development of voice agents powered by GPT technology. The new guide aims to provide insights and strategies to ensure these voice agents operate safely and effectively while adhering to ethical standards. Readers are directed to the updated documentation for further details on best practices and methodologies related to the establishment of these guardrails.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/AWS/controlled_agentic_commerce_with_agentcore_payments/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the integration of payments into AI agent workflows using Amazon Bedrock AgentCore Payments and OpenAI Agents SDK, enabling AI agents to request paid resources under application-defined payment rules. It details how to simulate a supplier purchase, emphasizing that the application retains authority over payment approvals and limits. The post outlines the architectural components: the AI agent identifies necessary services, the application verifies requests, and the payment system generates proof of payment. Several functionalities are covered, including submitting payment requests, handling approval grants, and validating transactions. Additionally, the article highlights the importance of maintaining strict controls on spending and approval processes while describing the differences between local simulations and AWS testnet interactions. The content provides instructions for setup, running tests, and managing connections to ensure secure transactions without exposing sensitive information.

---

### [controlled_agentic_commerce.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/AWS/controlled_agentic_commerce_with_agentcore_payments/controlled_agentic_commerce.md)
**Source:** openai/openai-cookbook

The blog post announces the migration of a guide focused on developing an AI agent that utilizes AgentCore Payments for API transactions. The guide has been relocated to a new link, allowing users to access updated information and resources effectively. Users are encouraged to refer to the new location for comprehensive instructions on building an AI agent capable of handling payments for API services.

---

### [harness_aware_plugin_evals.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide for evaluating a single plugin across various model harnesses. The new resource is now available at the specified link, [Evaluate one plugin across model harnesses](README.md), providing users with comprehensive instructions or insights related to plugin evaluation in different contexts.

---

### [macro_evals_for_agentic_systems.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/macro_evals_for_agentic_systems/macro_evals_for_agentic_systems.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on identifying recurring handoff patterns within agent traces. The new link directs readers to the updated resource, enhancing accessibility and providing clearer insights into the topic.

---

### [schemaflow_cookbook.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/schemaflow_design_guide/schemaflow_cookbook.md)
**Source:** openai/openai-cookbook

The blog post announces that the guide for rehearsing a database change using the OpenAI Agents SDK has been relocated to a new page. It emphasizes the importance of the OpenAI Agents SDK in facilitating effective database management and change rehearsals. The new link provides users with updated resources and instructions for leveraging the SDK in their database operations. Overall, the post highlights a shift to improve accessibility to valuable tools for developers working with database changes.

---

### [temporal_agents.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/temporal_agents_with_knowledge_graphs/temporal_agents.md)
**Source:** openai/openai-cookbook

The blog post announces a migration to a new guide titled "Answer questions with a time-aware knowledge graph." This shift signifies a focus on utilizing a knowledge graph that integrates temporal understanding to enhance the accuracy and relevance of responses. The move likely aims to improve user engagement by providing answers that account for the context of time, indicating a step forward in the evolution of information retrieval and interaction technology. For more detailed information and context, readers are directed to the new guide.