---
title: OpenAI Cookbook Trends for 2023-2024 Unveiled
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-28"
---
### Meta-Summary of OpenAI Cookbook Blog Post Summaries (2023–2024)

#### 1. Major Trends

**Widespread Migration and Integration with OpenAI Agents/Responses API and Amazon Bedrock**  
Many posts highlight coordinated efforts to migrate legacy systems—including Claude Managed Agents, Chat Completions-based services, Python services, and plugins—to the OpenAI Agents or Responses APIs, often with integration to Amazon Bedrock and AgentCore runtimes. These migrations focus on improving workflow performance, security, and scalability while ensuring smooth transition processes through comprehensive guides, sandbox testing, and flexible configuration options.

**Emphasis on Automation, Evaluation, and Quality Controls**  
Automation is a cornerstone: new capabilities include triggering Workspace Agents via API, building domain-specific agents (for finance analysis, support ticket resolution, plugins, and flight assistants), and automating desktop workflows using tools like the Computer Use tool and Daytona sandboxes. Posts also stress robust quality assurance—introducing agent improvement loops, guardrails (especially for voice agents), structured Promptfoo evaluation, cost-quality tradeoff experiments, and the conversion of feedback to regression tests.

**Enhanced Operational Security, Observability, and Budget Management**  
Security and cost control pervade the documentation. Topics include secure agent-to-API connections, invoke-only IAM policies, spending controllers for token budgets, and detailed guides on access controls for both application and infrastructure levels. Observability and tracing—especially in Bedrock and plugin integrations—enable developers to monitor, debug, and improve workflows, supported by tools like the Agents SDK Deployment Manager, Promptfoo, and OpenTelemetry.

**Data and Knowledge Management: Memory, Testing, and Knowledge Graphs**  
Long-term and session memory (Oracle AI Agent Memory), rehearsal frameworks for database migrations (SchemaFlow), time-aware knowledge graph querying for finance, and fact-checking workflows all demonstrate a growing focus on handling, validating, and reasoning about structured and temporal knowledge—crucial for more complex, production-grade AI agents.

**Guidelines, Contribution Processes, and Cookbook Evolution**  
Numerous posts announce the consolidation, relocation, and evolution of guides and best practices into README files—streamlining access for developers. The Cookbook itself evolves: contributor guidelines, content rubrics, and maintenance policies are established to assure documentation quality, reproducibility, and an effective feedback loop.

#### 2. Key Announcements

- **API and Tool Updates:**  
  - Launch of OpenAI Agents API, Responses API, and migration guides
  - Introduction of the Decisions API and AgentCore Payments for agentic commerce
  - OpenAI Agents SDK enhancements (Computer Use, Deployment Manager, integration with Bedrock)
  - Support for automated triggering of Workspace Agents and expanded plugin capabilities

- **Quality, Testing, and Budget Controllers:**  
  - Implementation of cost/quality measurement for support ticket AI
  - Budget controllers and spending management for token usage
  - Multi-agent workflow support, guardrails for voice assistants, and replay/evaluation loops for agent assessment

- **Memory, Knowledge, and Fact-Checking:**  
  - Durable memory frameworks with Oracle AI DB
  - Workflows for time-aware knowledge graphs and fact-checking with LLMs and open-source models

- **Enhanced Developer Experience:**  
  - Cookbook and guide consolidation, improved issue contribution and review processes
  - Standardized use of Python, Node.js, and Docker, plus requirements for secure code and reproducibility
  - Cookbook maintains an archive for legacy guidance, with rapid migration to new APIs

#### 3. Overarching Themes

- **Migration, modernization, and interoperability are top priorities:**  
  The blog systematically eases developers’ transfer to OpenAI’s modern toolset while detailing interoperability with major cloud providers (notably AWS Bedrock).

- **Agentic workflows are now full-stack:**  
  From desktop automation and voice assistants to finance bots and regulatory review tools, the emphasis is on building, testing, and deploying complex agents spanning local and cloud environments—underpinned by structured, testable APIs and robust observability.

- **Security, privacy, and cost-effectiveness drive production-readiness:**  
  Multiple posts underscore practices for safe deployments, cost controls, secure integration patterns, and compliance—essential for enterprise adoption.

- **Community, documentation, and maintenance are integral:**  
  Active encouragement of collaborative contributions, maintenance cycles, and continual quality checks ensure the Cookbook and its associated tooling remain trusted resources for developers.

---

**Summary Statement:**  
Across the blog posts, OpenAI and its partners advance a comprehensive, production-ready ecosystem for AI agents that emphasizes seamless migration, robust automation, rigorous evaluation, operational security, and developer community engagement. The documentation, tools, and best practices collectively enable scalable, efficient, and safe deployment of intelligent agents across diverse real-world applications.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/734cbd73bdef658cfbaae403aaa4232244d5beab/examples/agents_api/migrate-from-claude-managed-agents/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the migration process for transitioning from Claude Managed Agents to the OpenAI Agents API. Key steps include establishing a baseline conversation with recorded questions and expected answers, verifying local functionalities through Python scripts, and mapping calls between the two systems. A focus is placed on using a single session for multiple turns, enhancing efficiency by reducing redundant lookups. The guide also emphasizes maintaining customer data security while handling order lookups and discusses options for executing commands either within your application or in the OpenAI-hosted environment. Additional considerations include strategies for managing multi-agent workflows and handling ongoing conversations during the migration. Overall, it serves as a comprehensive resource for developers looking to adopt the OpenAI Agents API, ensuring a smooth transition with practical examples and best practices.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/agent_optimization/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a systematic approach to measuring cost and quality in support ticket resolution by utilizing different AI models and configurations. Key announcements include instructions for running a replay experiment using Python 3.14 and the OpenAI SDK, alongside guidelines for altering input configurations (Full, Compact, Routed models) to optimize cost and effectiveness.

Findings reveal that the Routed model significantly reduces estimated costs while maintaining quality, although it sometimes fewer responses pass checks compared to the Full or Compact configurations. The post emphasizes the importance of tracking and evaluating ticket resolution processes, accounting for retries, tools, escalations, and grading costs.

Additionally, it provides practical coding examples and script commands for conducting these tests and highlights the significance of validating access and data retrieval processes before deploying AI solutions in a production environment.

---

### [optimizing_agents_for_cost_and_quality.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/agent_optimization/optimizing_agents_for_cost_and_quality.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide titled "Measure cost and quality on the same support tickets" to the README.md file. It emphasizes the importance of evaluating both the cost and quality metrics associated with support tickets, which can enhance overall support performance and decision-making processes. The guide aims to provide users with insights and methodologies to effectively analyze support ticket metrics, ultimately improving service delivery.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/agents_sdk/sandboxed-code-migration/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a process for migrating legacy Python services that utilize Chat Completions to the OpenAI Responses API, while maintaining existing functionality. Key steps include establishing a proper environment using OpenAI's Agents SDK, conducting migrations in isolated sandboxes, and ensuring that proposed changes are thoroughly examined.

The migration involves creating virtual environments, utilizing a separate workspace for each service, and leveraging Docker for running migrations. After migration, an artifact checker is employed to validate proposed changes, assess test results, and ensure compliance with specifications. The blog emphasizes the importance of reviewing changes carefully and running comprehensive tests in secure, isolated settings. Optional configurations offer flexibility, including model selection and the ability to use custom cloud workers, enhancing the migration process.

---

### [sandboxed_code_migration_agent.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/agents_sdk/sandboxed-code-migration/sandboxed_code_migration_agent.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on migrating a legacy codebase to a new framework using sandbox agents. The updated resource can now be found at the newly provided link: [Migrate a legacy codebase with sandbox agents](README.md). This change facilitates easier access to essential information for developers looking to modernize their codebases while incorporating sandbox agents for enhanced performance and security.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/decisions/product_content_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API, designed to help retailers and suppliers accurately review product images and campaign assets. It emphasizes the need for precise questioning, suggesting that two focused inquiries be made per image submission in order to evaluate aspects like color and detail. The process begins with a catalog record referencing approved images and requirements, and involves separate checks for listings and campaign components. A structured workflow is outlined for evaluating mismatches or insufficient evidence and determining further editorial actions. The API facilitates offline routing and testing, enabling users to compare live results with predefined cases to ensure accuracy and identify issues. Additionally, it provides a systematic approach for continuous testing and refinement as updates are made to the SDK, models, or questions.

---

### [product_content_review.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/decisions/product_content_review/product_content_review.md)
**Source:** openai/openai-cookbook

The blog post announces the transition of a guide to the Decisions API, which is focused on detecting product and campaign errors. The update highlights the API's capabilities in helping users identify and address mistakes effectively, enhancing overall operational efficiency. This move signifies a commitment to improving tools available for managing product and marketing campaigns. Users are encouraged to explore the new documentation provided in the linked README for detailed guidance on utilizing the Decisions API.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/gpt_live_guardrails/README.md)
**Source:** openai/openai-cookbook

The blog post details the implementation of guardrails for GPT-Live voice agents, focusing on managing contextual understanding and response appropriateness during live interactions. Key features include:

1. **Intervention Mechanisms**: The post outlines three types of checks—input, output, and context—to ensure the assistant responds appropriately and stays on-topic, addressing issues like abusive language and irrelevant requests.
   
2. **Testing and Demonstrations**: Readers can run Python scripts to simulate voice interactions, providing a framework for assessing the assistant's performance in recognizing and managing conversations in real-time.

3. **Quality Checks**: The system includes audio assessments for clarity and background noise, enabling the assistant to request clarification from users as needed.

4. **Configuration Guidelines**: Detailed instructions are offered for setting up and conducting live tests, including adjusting audio settings and handling responses.

Overall, the post emphasizes the importance of context-sensitive interventions to maintain effective communication with users.

---

### [gpt_live_guardrails.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/gpt_live_guardrails/gpt_live_guardrails.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide previously available, now titled "Building Guardrails for GPT-Live Voice Agents." The new link directs users to a README document that presumably contains detailed information on establishing safety measures and protocols for implementing voice agents powered by GPT technology. The focus is on ensuring responsible use and effectiveness in voice interactions.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/AWS/controlled_agentic_commerce_with_agentcore_payments/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the launch of Amazon Bedrock AgentCore Payments, enabling AI agents to access paid external services while maintaining spending control within application code. This feature supports "agentic commerce," where AI models can request paid resources, such as risk reports from suppliers, under predefined approval and spending limits. The system architecture separates responsibilities between the AI agent, application, AgentCore Payments, and the paid API, ensuring secure transactions.

Users are guided through a local simulation example where permissions and spending limits are configured before the agent attempts a synthetic purchase. It details the process of validating requests, managing approvals, and creating a secure session for payment verification. Additionally, the blog outlines the integration possibilities with AWS testnet workflows, reinforcing the importance of maintaining a secure and controlled environment for payment operations.

---

### [controlled_agentic_commerce.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/AWS/controlled_agentic_commerce_with_agentcore_payments/controlled_agentic_commerce.md)
**Source:** openai/openai-cookbook

The blog post announces the transition of a guide to a new location, specifically focusing on the development of an AI agent capable of making payments for APIs through AgentCore Payments. Users can now access comprehensive instructions and resources in the updated README.md file to effectively build and implement this AI payment agent.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/harness_aware_plugin_evals/README.md)
**Source:** openai/openai-cookbook

The blog post discusses evaluating a plugin's effectiveness across different model harnesses, using U.S. employment data as a case study. Key methodologies are outlined, including the use of a resolver for accurate data selection and the implementation of a model to manage tool requests. The evaluation approach utilized Python and examined five specific questions related to employment metrics, with results indicating varying success rates based on the handling of ambiguous requests. The post emphasizes the importance of accurate fetching rules and conditions for proper plugin functionality. Additionally, it details the need for thorough testing across different environments and includes guidance on modifying evaluation cases. OpenAI collaborated with deepsense.ai for this project, and several contributors are acknowledged for their efforts in developing and assessing the BLS connector.

---

### [harness_aware_plugin_evals.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide focused on evaluating a plugin across various model harnesses. The new location for this guide is indicated as a README file. The content likely details methodologies or best practices for assessing the performance and compatibility of a specific plugin within different model frameworks. Readers are encouraged to refer to the updated README for comprehensive information.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/macro_evals_for_agentic_systems/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the identification of recurring handoff patterns in electric vehicle order processing using agent traces. It highlights a key finding that a specific handoff from a Buildability Agent to an Escalation Agent appeared in both failing and passing orders, indicating that handoffs alone do not signify bad decisions. The article details a simulation analysis involving 1,000 simulated orders, highlighting 539 failures and 453 successful outcomes. It emphasizes the method of grouping runs based on handoff patterns and using saved grades for deeper evaluation. Additionally, it provides guidance on reproducing the analysis, conducting comparisons, and interpreting results with code examples. The collaboration between OpenAI and Slalom in developing this analysis is also noted, along with contributions from specific individuals.

---

### [macro_evals_for_agentic_systems.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/macro_evals_for_agentic_systems/macro_evals_for_agentic_systems.md)
**Source:** openai/openai-cookbook

The blog post announces a relocation of a guide focused on identifying recurring handoff patterns in agent traces. The new link for accessing this guide is provided in the form of a reference to a README file. The update emphasizes the practical utility of the guide in analyzing agent traces for enhanced performance and collaboration.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/schemaflow_design_guide/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the use of the OpenAI Agents SDK to rehearse database changes effectively. It illustrates a client scenario involving loyalty tier migration, emphasizing the importance of validating SQL migration steps. SchemaFlow enhances the migration process by checking requests, proposed plans, and final outcomes independently. Key steps include adding a new column, backfilling data, and creating indexes while ensuring downstream compatibility. The rehearsal occurs in a disposable PostgreSQL environment, concluding with checks on data integrity and transaction rollback. Additionally, the post outlines agent functionalities, which parse requests, assess impacts, and verify procedural correctness. Users are advised to evaluate generated reports to catch discrepancies after changes. The SchemaFlow framework, co-developed by OpenAI and Altimetrik, streamlines these processes, fostering more reliable database operations.

---

### [schemaflow_cookbook.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/schemaflow_design_guide/schemaflow_cookbook.md)
**Source:** openai/openai-cookbook

The blog post announces a relocation of a guide focused on rehearsing database changes using the OpenAI Agents SDK. The new location for this guide can be found at the provided link, indicating a streamlined resource for users interested in implementing database change rehearsals with OpenAI's tools. This move aims to enhance accessibility and improve the user experience when working with the SDK.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/temporal_agents_with_knowledge_graphs/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a method for querying a time-aware knowledge graph to analyze changes in financial data, specifically focusing on the reported long-term debt of companies, like AMD. It emphasizes the importance of accurate temporal data retrieval, illustrating how different cutoffs for data can yield different results. The example uses Python and SQLite to build a graph from earnings call excerpts, detailing how to structure these queries for accurate historical insights. Key features include the separation of data extraction from the model, rigorous testing through regression methods, and the ability to distinguish between when events occurred and when they were reported. The blog stresses maintaining historical accuracy in financial reporting and outlines the tools and dependencies needed for implementation, including sample commands for execution.

---

### [temporal_agents.md](https://github.com/openai/openai-cookbook/blob/020181ab19cb626c4b3cffe71731aa4ad51be1f3/examples/partners/temporal_agents_with_knowledge_graphs/temporal_agents.md)
**Source:** openai/openai-cookbook

The blog post announces the relocation of a guide concerning the functionality of answering questions using a time-aware knowledge graph. The new link directs users to the updated resource, aimed at enhancing the understanding and application of this advanced feature. Users are encouraged to explore the guide for improved insights and methodologies related to time-aware data interactions.

---

### [build-your-own-fact-checker-cerebras.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/articles/gpt-oss/build-your-own-fact-checker-cerebras.md)
**Source:** openai/openai-cookbook

The blog post introduces a guide for building a fact-checking tool using gpt-oss, Cerebras, and Parallel. The process involves breaking down articles into claimable components, seeking independent evidence, and evaluating citations for each claim. Users are encouraged to implement the example locally using Python 3.12, with instructions for running a script that processes claims related to the Apollo 11 mission. 

Key features of the tool include the ability to validate claims against public texts or URLs, with warnings regarding the use of untrusted sources. The workflow involves extracting claims, conducting searches for validation, and requiring evidence before reaching conclusions. The project is a collaborative effort supported by OpenAI, Cerebras Systems, and Parallel Web Systems, emphasizing the need for careful review and independent verification of information.

---

### [fine-tune-transfomers.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/articles/gpt-oss/fine-tune-transfomers.md)
**Source:** openai/openai-cookbook

The blog post discusses the fine-tuning of OpenAI's multilingual reasoning model, gpt-oss-20b, using Hugging Face's TRL library. It details the steps to adapt the model for effective reasoning across multiple languages by leveraging a specialized dataset called Multilingual Thinking. Key features include using the "reasoning language" instruction, implementing low-rank adaptation (LoRA) to train specific weights while keeping the base model static, and utilizing a structured conversational format for training data.

The authors provide instructions for setting up a local GPU environment, preparing the dataset, adapting the model, training the adapter, and evaluating its performance via inference in different languages. The post emphasizes the importance of proper configuration and validation to ensure model accuracy and adherence to the designated reasoning languages.

---

### [computer_use_with_daytona.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/examples/agents_sdk/computer_use_with_daytona/computer_use_with_daytona.md)
**Source:** openai/openai-cookbook

The blog post outlines the use of the Agents SDK's Computer Use tool in conjunction with the Daytona sandbox to automate desktop tasks, particularly filling out web forms. The key feature highlighted is the ability to control a Linux desktop environment using a Python SDK that implements simple primitives like screenshot, click, type, and scroll. The example presented involves an agent that fills out a multi-section HTML form hosted within the sandbox, demonstrating the process through a recorded session.

Additionally, the post details how to set up and run the example locally, utilizing the `DaytonaAsyncComputer` class as an adapter between the Agents SDK and the Daytona API. It emphasizes that the Computer Use tool is versatile, applicable for various UI workflows, and can be adapted for different forms or desktop environments. The recording of the interaction is saved as an `.mp4` file for verification of successful completion.

---

### [workspace-agents-api-trigger.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/examples/chatgpt/workspace_agents/workspace-agents-api-trigger.md)
**Source:** openai/openai-cookbook

The blog post discusses the newly introduced feature allowing teams to trigger Workspace Agents from an API in ChatGPT, streamlining repetitive tasks through automated workflows. The process involves sending a source event to start a previously designed workflow, with the option to queue runs asynchronously without immediate feedback on the output. 

Key steps include setting up Workspace Agents with specific instructions and output destinations, creating an API channel for triggering, and utilizing Python to execute commands. The post provides clear prerequisites and detailed requirements for successfully implementing this feature, including authentication and error-handling guidelines. 

Developers can expect improved efficiency in task management and integration with external systems, further enhancing the utility of ChatGPT within their operations.

---

### [chatgpt_agents_sdk_aws_agentcore_cookbook.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/notebooks/chatgpt_agents_sdk_aws_agentcore_cookbook.md)
**Source:** openai/openai-cookbook

The blog post outlines a tutorial for building a private flight assistant plugin for ChatGPT using the OpenAI Agents SDK and Amazon Bedrock. Named **Eliza Airlines**, this fictional airline showcases how to expose read-only tools to ChatGPT, validate inputs, and display results within a ChatGPT widget. Key features include leveraging the **Model Context Protocol (MCP)** for tool discovery, executing workflows locally, and optionally using an **AgentCore Runtime** on AWS for deployment. The tutorial also discusses how to track and evaluate agent responses with tools like Promptfoo and AWS Distro for OpenTelemetry. Users can run the flight assistant locally without needing cloud credentials, making it accessible for initial testing. Finally, the blog provides detailed instructions on connecting the plugin to ChatGPT through a secure MCP Tunnel, ensuring proper setup and configuration for a seamless user experience.

---

### [evidence_grounded_aml_agent_with_bedrock.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/examples/partners/AWS/evidence_grounded_aml_agent_with_bedrock.md)
**Source:** openai/openai-cookbook

The blog post outlines a synthetic anti-money laundering (AML) analysis example using the OpenAI Agents SDK and GPT-5.6 on Amazon Bedrock. It introduces a workflow that performs a deterministic offline assessment without model calls or credentials, validating claims and allowing for a qualified human review before drafting can begin. The script supports running locally using Python with specified commands, along with separate boundaries for evidence and authority management. Optional Bedrock tools for deeper analysis incur inference costs, facilitating multiple agent loops to assess synthetic cases. Key features include structured validation checks for evidence support, the management of rejected reviews, and strict drafting authority controls. The example serves as a learning tool and emphasizes the importance of production-ready compliance through expert review and secure data handling protocols.

---

### [openai_models_with_amazon_bedrock.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/examples/partners/AWS/openai_models_with_amazon_bedrock.md)
**Source:** openai/openai-cookbook

The blog post describes how to utilize OpenAI models on Amazon Bedrock through a comprehensive cookbook centered on building a support-assistant workflow for a fictional retailer, BrightCart. Key highlights include:

1. **Integration with Amazon Bedrock**: It demonstrates how to set up the Bedrock-hosted OpenAI model using environment variables and verify the Responses API endpoint.
2. **Python SDK Usage**: The article explains sending text requests, generating structured JSON, and using application-managed function tools for direct PDF inputs and state management.
3. **Structured Outputs**: It discusses the creation of schema-constrained JSON for structured outputs, allowing for effective data parsing.
4. **Application Tools**: The workflow enables calling local function tools and managing multiple parallel calls, enhancing the interaction between the model and external data sources.

Overall, the post serves as an essential guide for developers looking to implement OpenAI's capabilities within Amazon Bedrock infrastructure.

---

### [policy_to_review_prior_authorization_agents_sdk_agentcore.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/examples/partners/AWS/policy_to_review_prior_authorization_agents_sdk_agentcore.md)
**Source:** openai/openai-cookbook

The blog post discusses the development of a prior authorization review assistant using the OpenAI Agents SDK integrated with Amazon Bedrock AgentCore. This application simplifies the assessment process for human reviewers by validating policy criteria from the Centers for Medicare & Medicaid Services (CMS) and organizing review queues, while not making coverage decisions itself. The application leverages OpenAI models to extract text from clinical evidence, map it to policy criteria, and generate assessments. Additionally, it employs a managed Knowledge Base for policy retrieval and utilizes three distinct agents within the same runtime for efficient processing. The setup process includes configuring the environment, defining policy mappings, ingesting CMS documents, and validating application functionality. The final deployment to AgentCore includes comprehensive checks to ensure the correct functioning of the application.

---

### [deep_research_openai_agents.md](https://github.com/openai/openai-cookbook/blob/64e6ab0069da7fc26cfc7cd225f4d2540de48c95/examples/vector_databases/oracle_db/deep_research_openai_agents.md)
**Source:** openai/openai-cookbook

The blog post introduces the Oracle AI Agent Memory framework, emphasizing the importance of long-term memory in AI workflows for enhancing continuity and efficiency in agent tasks. It details a specific implementation within the OpenAI Agents SDK, leveraging Oracle AI Database to differentiate between short-term session memory and durable research findings. Key features include a `Session` interface for short-term memory management and the `save_research_finding` tool for storing reusable findings. The post outlines operational modes of AI agents and provides a practical example involving a deep research agent focused on genome exploration, utilizing live web research through Tavily. Readers are guided through setting up and running experiments, verifying memory continuity, and ensuring safe schema configuration. Key takeaways emphasize the distinct roles of short-term and long-term memory, the necessity of precise agent instructions, and the testable nature of memory functionality.

---

### [sample-catalog.md](https://github.com/openai/openai-cookbook/blob/5d68e3daaca39be610a9ba0b1c43215da0fecc10/.github/sample-catalog.md)
**Source:** openai/openai-cookbook

The blog post outlines the procedures for maintaining a sample maintenance catalog, emphasizing the need for unique entries for each example and specific guidelines for recording evidence and dependencies. A candidate entry must not be published before confirmation from a GitHub user or team, with stages transitioning from "candidate" to "maintained" after thorough review. The maintenance process includes weekly report generation to highlight overdue reviews and gaps in documentation, alongside ensuring that dependencies and model statuses are kept current. Additional guidance covers triaging reports, checking CI paths, and adding offline coverage for Python samples to facilitate reproducibility and documentation of testing processes. The blog stresses the importance of maintaining clean and accessible examples for developers.

---

### [AGENTS.md](https://github.com/openai/openai-cookbook/blob/5d68e3daaca39be610a9ba0b1c43215da0fecc10/AGENTS.md)
**Source:** openai/openai-cookbook

The blog post presents comprehensive guidelines for contributing to the OpenAI Cookbook repository. Key instructions include:

1. **Contributions**: Collaboration is restricted to repository collaborators for pull requests, while issues must be documented based on personal user experience.
2. **Project Structure**: New Jupyter notebooks are not allowed, and documentation should be written in Markdown or MDX. Code examples must be runnable and linked appropriately.
3. **Development Practices**: Standard tools like `uv` for environment management and `Ruff` for linting are required. Testing guidelines emphasize mocking external services and maintaining independent examples.
4. **Commit Protocols**: Contributors are advised to adhere to naming conventions and maintain clear metadata for content organization. Review and publication processes are outlined to ensure documentation quality.
5. **Recent Findings**: Insights gained include best practices for managing virtual environments, handling shared imports in testing, and refining audio evaluations.

These guidelines aim to streamline contributions and maintain high-quality standards in the repository.

---

### [per_run_spending_controller_responses_api.md](https://github.com/openai/openai-cookbook/blob/5d68e3daaca39be610a9ba0b1c43215da0fecc10/articles/per_run_spending_controller_responses_api.md)
**Source:** openai/openai-cookbook

The blog post introduces a budget management controller for managing spending on model tokens in the Responses API. It demonstrates how to reserve funds before sending requests by calculating the estimated cost based on input and output tokens. The controller allows for dynamic budgeting per ticket, ensuring that each ticket has its specific budget.

Key features include:
- The ability to run the controller offline for testing without an API key.
- Mechanisms to allocate and release funds based on actual usage.
- Functions to estimate costs of requests using historical data and fictional pricing models.
- Guidelines for connecting the controller to the live API while managing reservations effectively to avoid over-spending, particularly in cases of timeouts.

Overall, the implementation provides a framework for controlling token expenses while interacting with API models.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/5d68e3daaca39be610a9ba0b1c43215da0fecc10/examples/responses/run_budget/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of a spending controller for the Responses API, which checks budgets before drafting support replies without sending them to customers. Users can run examples offline using the `uv` command, with command variations accommodating different budget settings. The controller evaluates pricing for the API, requiring users to confirm rates based on specific token costs, with budgets adjustable up to seven decimal places. Live request testing is guided, necessitating the setup of an API key. The blog emphasizes testing and linting procedures, noting that the sample is primed for ongoing maintenance, and encourages monitoring rates and model support when updating the SDK.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/ef22d25d33ead9d3b8e26a694097da9db697efc4/examples/agents_sdk/agent_improvement/README.md)
**Source:** openai/openai-cookbook

The blog post details enhancements in an agent evaluation workflow using the OpenAI Cookbook. Key features include the ability to replay saved Promptfoo reports to analyze agent failures, including a practical refund example to highlight potential flaws in review rules. Users are encouraged to follow the agent improvement loop to determine evaluation tests and audit edits thoroughly.

The post also describes specific commands for running scripts to identify failed checks and evaluate edits systematically. Additionally, it outlines methods for comparing different prompts using the Agents SDK while maintaining data privacy. Comprehensive instructions for local testing and maintenance emphasize the necessity of continual updates and reviews for the improvement loop. Overall, the guidelines support a structured approach to refining agent performance and decision-making processes.

---

### [investment_memo.md](https://github.com/openai/openai-cookbook/blob/ef22d25d33ead9d3b8e26a694097da9db697efc4/examples/agents_sdk/agent_improvement/saved/investment_memo.md)
**Source:** openai/openai-cookbook

The blog post assesses the financial health of a company facing elevated near-term financing risks, with a monthly cash burn of $2.9 million and an 11-month runway remaining. The FY2025 reports a revenue of $30.26 million with a gross margin of 69%. However, there is uncertainty regarding the exact cash balance, debt availability, and overall financing strategy. A distinction is made between finance-controlled ARR of $36.9 million and the board-reported $43 million, highlighting non-recurring revenue elements that could impact growth projections. The analysis recommends that management develop a credible plan to extend the runway, as the current risk is deemed high due to the lack of vital financial details and a clear path forward.

---

### [open_questions.md](https://github.com/openai/openai-cookbook/blob/ef22d25d33ead9d3b8e26a694097da9db697efc4/examples/agents_sdk/agent_improvement/saved/open_questions.md)
**Source:** openai/openai-cookbook

The blog post outlines several key financial inquiries related to a company's financial health and strategic planning. It raises questions about the company's current unrestricted cash and its correlation to the reported 11-month runway. Additionally, it seeks clarification on the existence of debt facilities and any minimum cash requirements. The post emphasizes the need for information about management's financing plans, including timeline and amount, as well as contingency strategies if market conditions are unfavorable. Furthermore, it discusses potential actions for reducing cash burn and their impact on runway extension. Finally, there is a critical debate regarding which Annual Recurring Revenue (ARR) figure—$36.9 million or $43.0 million—should be used during financing discussions.

---

### [summary_answer.md](https://github.com/openai/openai-cookbook/blob/ef22d25d33ead9d3b8e26a694097da9db697efc4/examples/agents_sdk/agent_improvement/saved/summary_answer.md)
**Source:** openai/openai-cookbook

The blog post highlights financial concerns for a company, revealing a monthly cash burn of $2.9 million and an 11-month runway, indicating a potential need for near-term financing. The board's documentation supports these figures, suggesting urgency unless costs are lowered, revenue growth accelerates, or additional capital is acquired. 

The company's Annual Recurring Revenue (ARR) quality is questionable, with discrepancies noted between a controlled ARR bridge of $36.9 million and the board's report of $43 million, which includes non-recurring components. Additionally, the dataroom lacks crucial financial details, such as cash balance and financing strategies, leaving uncertainties about the company's liquidity and financing options.

---

### [agent_improvement_loop.md](https://github.com/openai/openai-cookbook/blob/ef22d25d33ead9d3b8e26a694097da9db697efc4/examples/agents_sdk/agent_improvement_loop.md)
**Source:** openai/openai-cookbook

The blog post outlines the creation of an agent improvement loop using OpenAI's Agents SDK, focusing on developing a financial analyst agent. Key steps in the process include capturing traces from synthetic company data, collecting both human and model feedback, and generating reusable evaluations through Promptfoo. The output includes a structured set of artifacts, such as summaries, risks, and evidence tables, which inform future improvements.

The approach integrates human insights with model-generated critiques to optimize the agent's performance continuously. Additionally, a HALO optimization pass ranks potential changes, and Hand-off documentation guides Codex in implementing recommended updates. The workflow encourages developers to automate the process while retaining sufficient oversight. State-of-the-art practices allow for the agent to adapt over time based on feedback and evaluations, enhancing the accuracy and reliability of its analysis.

---

### [agent_prompt_comparison.md](https://github.com/openai/openai-cookbook/blob/ef22d25d33ead9d3b8e26a694097da9db697efc4/examples/agents_sdk/agent_prompt_comparison.md)
**Source:** openai/openai-cookbook

The blog post discusses a method for converting agent feedback into regression tests for improving the Codex model. It demonstrates how to create correction tests that prevent agents from making misleading claims by using sample prompts and financial diligence questions. The process allows inspecting local outputs before incurring model call costs. Key features include establishing test cases based on specific criteria, validating responses, and comparing results in a controlled environment. Users can refine the prompts for the Codex model based on identified failures. The blog emphasizes the importance of thorough testing and the potential for meaningful improvements in model performance through revised prompts, underscoring the reliability of the agent's output. Clear instructions and code snippets are provided to facilitate the implementation of this testing strategy.

---

### [CONTRIBUTING.md](https://github.com/openai/openai-cookbook/blob/084d91a19780df784fea2f352ad740208eb5a5fc/CONTRIBUTING.md)
**Source:** openai/openai-cookbook

The blog post outlines detailed guidelines for contributing to the OpenAI Cookbook repository on GitHub. Key announcements include the invitation for users to report issues, propose new recipes, and suggest corrections, emphasizing that only repository collaborators can submit pull requests. Contributors are encouraged to communicate specific problems, ask questions, or present improvements through designated issue forms. The guidelines stress the importance of maintaining security and ensuring reproducibility in code examples. Additionally, the blog provides a structured process for collaborators to propose and validate new content, highlighting requirements for samples, naming conventions, and documentation standards. Contributors are reminded to validate checks and maintain clean code before submission. Overall, the post serves as a comprehensive guide to facilitating collaborative efforts towards improving the OpenAI Cookbook.

---

### [pull_request_template.md](https://github.com/openai/openai-cookbook/blob/b3d4e4b706af3e4874a5f8ac5116ff003d8e53f3/.github/pull_request_template.md)
**Source:** openai/openai-cookbook

The blog post outlines the necessary changes to the OpenAI Cookbook, emphasizing the importance of improving content quality and usability. Key announcements include the completion of the new recipe checklist and adherence to the Cookbook rubric for quality assurance. The motivations for these changes focus on enhancing the Cookbook's overall utility and ensuring that new or rewritten samples meet rigorous standards. Contributors are encouraged to link relevant guides, document ownership for reviews, and follow established checklists for maintaining runnable samples. Collectively, these efforts aim to create a more effective and user-friendly resource for developers.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b3d4e4b706af3e4874a5f8ac5116ff003d8e53f3/README.md)
**Source:** openai/openai-cookbook

The OpenAI Cookbook has been launched as a comprehensive resource for developers utilizing the OpenAI API. It includes runnable Python examples and guides, with the option to implement concepts in other programming languages. Notable features include an interactive customer support routing request example and the ability to access an archive of historical recipes, although these may reference outdated models or APIs.

Developers can contribute by reporting issues through designated forms, while collaboration on the repository is limited to selected contributors. Additionally, the guide provides setup instructions for Python development tools and highlights other related resources available online. The Cookbook is licensed under the MIT License, ensuring broad accessibility for users.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/7f7dc7cabb2719acc0cc8658a0244cb50ae747e9/examples/agents_sdk/deployment_manager/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Agents SDK Deployment Manager, a tool that allows users to run demo projects locally and inspect trace data via a web interface. Key prerequisites include Python 3.12+, Node.js 26, Docker, and various command-line tools. Users can easily launch the manager, deploy apps, and inspect logs and traces through a browser interface at specified ports. 

The post emphasizes the importance of handling app security by only importing trusted projects that require environment credentials. Development and testing processes are detailed, including commands for building the UI, running tests, and local deployment configurations. Additional features include trace capturing for monitoring application behavior and customizable Docker deployments. The comprehensive guide serves both developers interested in testing local agents and those requiring monitoring of app performance.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b8ec4a508f9859d31c675a8719b70c8873d72020/examples/agents_api/README.md)
**Source:** openai/openai-cookbook

The blog post presents various applications and sandbox integrations for the Agents API, detailing example implementations for easy integration and testing. Key applications outlined include a SRE bot for alert management, a Slack bot that leverages conversation history, a data analyst tool for querying warehouses, a GitHub issue investigator for bug reproduction, and a document reviewer for invoice and contract assessments. 

It describes two sandbox integration modes: application-managed and webhook-managed, with guidance on running examples using Node.js and Python. Instructions for setting up the environment are provided, emphasizing the use of the OpenAI TypeScript SDK and Python's client for interaction. Documentation links are included for further reference on the Agents API and self-hosted environments.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b8ec4a508f9859d31c675a8719b70c8873d72020/examples/agents_api/apps/data_analyst/README.md)
**Source:** openai/openai-cookbook

The blog post details the introduction of a data analyst application utilizing the OpenAI Agents API. Key highlights include the app's ability to query a controlled database using the API, enabling users to analyze various metrics such as signups and conversions in real-time. The example provided demonstrates a TypeScript implementation that begins with synthetic data. Users can operate the app in both offline and live environments by exporting API keys and leveraging PostgreSQL connections. Essential features encompass SQL querying, memory storage for personal corrections, and session management for maintaining conversation history. The blog emphasizes the significance of secure database connections and offers guidance on running tests and managing the application for development and production use.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/ba74eb5b05eb57c7650b5adc149b9dfffa17d4e5/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a comprehensive guide for creating a private flight assistant using the OpenAI Agents SDK in conjunction with Amazon Bedrock's AgentCore. This project, termed **Eliza Airlines**, demonstrates how to connect ChatGPT with a toolset for querying flight statuses without booking capabilities. Key steps include setting up a Secure MCP Tunnel for communication and configuring various environment settings for execution via a local agent or existing AgentCore Runtime. 

Significant components discussed include the Model Context Protocol (MCP) for structured data interaction, the integration of a rendering widget within ChatGPT, and a tracing mechanism to manage observability of operations. Developers are instructed on requisite permissions, software installation, and testing processes to ensure successful implementation. The post emphasizes the need for AWS configuration and provides detailed permission matrices for developers and administrators.

---

### [aws-iam.md](https://github.com/openai/openai-cookbook/blob/ba74eb5b05eb57c7650b5adc149b9dfffa17d4e5/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/docs/aws-iam.md)
**Source:** openai/openai-cookbook

The blog post details the setup and permissions for utilizing the Amazon Bedrock AgentCore Runtime, emphasizing an invoke-only access model for developers to interact with pre-deployed runtimes without managing AWS infrastructure. Key implementations include specific IAM policies for local telemetry publishing and observability checks, requiring permissions related to AWS CloudWatch, X-Ray, and Service Quotas. Developers are advised to configure AWS CLI profiles and manage environment variables for seamless operation. Furthermore, optional permissions for an AgentCore Evaluations role are described, focusing on evaluation capabilities separate from basic invoke permissions. The blog asserts that IAM policies should remain scoped for specific roles and resources, maintaining security and efficiency during development and evaluation. Additional guidance includes the management of runtime execution roles and the deployment processes outside the scope of the examples provided.

---

### [openai-agentkit-cookbook.md](https://github.com/openai/openai-cookbook/blob/ba74eb5b05eb57c7650b5adc149b9dfffa17d4e5/examples/partners/AWS/chatgpt_agents_sdk_aws_agentcore_cookbook/docs/openai-agentkit-cookbook.md)
**Source:** openai/openai-cookbook

This blog post provides a comprehensive guide for building a ChatGPT plugin utilizing the OpenAI Agents SDK and Amazon Bedrock AgentCore. It outlines the integration of a locally hosted MCP adapter that communicates with Amazon Bedrock's OpenAI-compatible model endpoint, with a focus on observability through AWS services. Key components include the definition of the OpenAI Agents SDK workflow, local invocation scripts, and the export of telemetry data to Amazon CloudWatch.

The architecture allows teams to select between local or deployed modes, with an emphasis on security and control over private service connections. The post details installation and configuration steps, alongside specific commands for running the local server and testing functionalities, including flight search and status checks. Additionally, it describes optional evaluation paths for assessing output quality using Promptfoo and AWS-native evaluation mechanisms, reinforcing the importance of robust testing before public deployment.