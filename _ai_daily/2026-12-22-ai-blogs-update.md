---
title: OpenAI's Latest Innovations for Smarter Agent Development
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-22"
---
**Meta-Summary of Key Trends and Announcements:**

Recent blog posts highlight significant advancements in OpenAI’s platform, focusing on enhanced agent development, evaluation tools, structured workflows, improved model capabilities, and streamlined decision-making APIs:

1. **Agent Ecosystem Advancements:**  
   OpenAI introduced robust frameworks and tools for creating, migrating, and evaluating cloud-based agents. Notable developments include the migration guide from Claude Managed Agents to the OpenAI Agents API, emphasizing durable sessions, conversation history, and customizable tools. The OpenAI Agents SDK and Codex model are leveraged for building, maintaining, and evaluating agents, with comprehensive resources for performance optimization, error detection, and continuous improvement loops.

2. **Automated Evaluation and Feedback Loops:**  
   New workflows and scripts facilitate automated replay and evaluation of agents (including audio and multimodal capabilities), supporting both offline and live testing scenarios. Structured processes, such as HALO optimization and prompt-based grading, empower developers to iteratively enhance models' decision-making and conversational performance.

3. **Reusable Workflows via “Skills”:**  
   The introduction of “skills” enables users to package and share reusable code bundles for repeatable tasks (e.g., CSV analysis) within the OpenAI API. Skills support independent versioning, discoverability, and workflow simplification, further encouraging adoption through best practice guidelines and practical examples.

4. **Powerful Decision-making APIs:**  
   The Decisions API stands out for enabling automated, structured evaluation of textual, visual, and JSON inputs. It’s showcased in practical scenarios like customer support routing and product review compliance, allowing batch processing and detailed, confident verdicts—streamlining processes in customer support, retail, and marketing.

5. **Model and Voice Technology Improvements:**  
   OpenAI continues to enhance its models for complex, multimodal, or long-duration tasks—improving document and image analysis (notably with GPT-5.4), speech evaluation, and agentic coding (with Codex). Tools such as GPT-Live voices support sophisticated audio understanding and evaluation loops for multilingual applications.

6. **Best Practices, Maintenance, and Community Contribution:**  
   Supporting documentation provides clear guidelines for contributing to, maintaining, and upgrading OpenAI Cookbook content—covering validation, model ID/version tracking, maintenance catalogs, and PR workflows. There’s strong emphasis on reproducibility, clarity, and quality assurance for community-driven resources.

7. **Operational Improvements and Integration:**  
   Workflow automation is further enabled by Workspace Agents and other integrations, allowing teams to trigger agents asynchronously via APIs and manage workflows seamlessly from external applications.

**Overall:**  
OpenAI’s latest ecosystem updates empower developers and teams to create, manage, evaluate, and share intelligent agents and workflows more efficiently. Innovations in agent frameworks, API capabilities, and reusable code structures (skills) are paired with robust evaluation tools, best-practice guidelines, and advanced model support—solidifying OpenAI’s platform as both developer-friendly and production-ready for diverse applications.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/agents_api/migrate-from-claude-managed-agents/README.md)
**Source:** openai/openai-cookbook

The blog post details the migration process of a Python order assistant from Claude Managed Agents to the OpenAI Agents API, emphasizing the creation of durable, cloud-based agents. Key features highlighted include choosing models and tools while maintaining session continuity and conversation history across turns. The post provides a structured migration approach, outlining necessary changes to agent settings, custom tools, and conversation state. An example of order status inquiries illustrates how to implement the transition effectively, emphasizing minimal database lookups. The migration guide covers essential components, including session management and handling events, while offering coding examples to facilitate direct application. Overall, it serves as a comprehensive resource for developers transitioning from Claude to OpenAI's framework.

---

### [migrate_from_claude_managed_agents.ipynb](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/agents_api/migrate-from-claude-managed-agents/migrate_from_claude_managed_agents.ipynb)
**Source:** openai/openai-cookbook

The blog post outlines the migration process from Claude Managed Agents to the OpenAI Agents API for building cloud-based agents. Key features of the OpenAI Agents API include customizable agent models and tools, allowing users to manage conversation sessions effectively. 

The article provides a migration example, specifically focusing on an order status assistant implemented in Python. It details the structural differences between the two systems, including session management, tool call formats, and the handling of conversation states. 

It also includes practical setup instructions and code snippets for running tests on both platforms, highlighting how to retain functionality while transitioning to OpenAI's system. The post concludes with a step-by-step guide for developers aiming to migrate their existing applications seamlessly.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/agents_sdk/agent_improvement/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the process for replaying an agent evaluation to inspect changes before implementing the full agent improvement loop. Users can run a provided replay script using Python 3.11 or later without needing credentials or additional packages. The script can analyze a synthetic saved run, highlighting check results and offering insights into the grading process, such as requiring agents to cite audit stages before claiming completion. Additionally, users can inspect their own run by utilizing a single-provider report while maintaining customer data privacy. The script confirms that all declared rubrics received a grade and provides guidance on running local checks and understanding further testing options through the OpenAI documentation on Agent evaluations.

---

### [agent_improvement_loop.ipynb](https://github.com/openai/openai-cookbook/blob/c57984af4a98bdca7fc46ac461f32e184ee98ad9/examples/agents_sdk/agent_improvement_loop.ipynb)
**Source:** openai/openai-cookbook

The blog post introduces a comprehensive agent improvement loop utilizing the OpenAI Agents SDK to create a financial analyst capable of reviewing fictional company diligence materials. Key features include offline replay for error identification without API keys and a live notebook that facilitates real-time agent feedback dynamics. The process involves capturing traces from the agent's operations, integrating human and model feedback, generating reusable evaluations with Promptfoo, and applying HALO for optimization. The result is a developer-friendly handoff to Codex, providing detailed recommendations for harness changes. By leveraging real traces within a cohesive loop, users can automate and refine the performance of their agents. The end goal is to enhance the agent's capabilities in a structured and iterative manner, ultimately improving its decision-making in acquisition diligence scenarios.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6e7122b5c513d3c0f20563f397aab39378ea85e8/examples/csv_insights_skill/README.md)
**Source:** openai/openai-cookbook

The blog post provides instructions for running the CSV insights skill locally using Python 3.11 or later within a virtual environment. Users can execute a script that utilizes synthetic data without requiring an API key. The process involves installing necessary packages, running a script with a specified CSV input, and generating an output report and histogram. The output report will contain three rows, three columns, and a missing quantity, while the histogram will display data for quantities 2 and 3. Users are advised to use a new output directory for each execution to prevent result mixing. Additionally, there are suggestions for testing the script with numeric data and links to a packaging walkthrough and a skills guide for further assistance.

---

### [SKILL.md](https://github.com/openai/openai-cookbook/blob/6e7122b5c513d3c0f20563f397aab39378ea85e8/examples/csv_insights_skill/SKILL.md)
**Source:** openai/openai-cookbook

The blog post introduces the "CSV Insights" skill, designed to summarize local CSV files and calculate basic statistics. Key features include counting missing values and generating a Markdown report along with a histogram when applicable. Users can run the script from the directory of the CSV file, requiring Python packages like pandas, matplotlib, and tabulate. If any dependencies are missing, the tool will prompt the user for installation. An example command is provided for analyzing a synthetic dataset, and the resulting report will be saved in the specified output directory, detailing row and column counts, missing values, and numeric summaries, along with a histogram for the first numeric column if available.

---

### [skills_in_api.ipynb](https://github.com/openai/openai-cookbook/blob/6e7122b5c513d3c0f20563f397aab39378ea85e8/examples/skills_in_api.ipynb)
**Source:** openai/openai-cookbook

OpenAI has announced the introduction of "skills" in the OpenAI API, allowing users to package reusable workflows for CSV analysis and other tasks. A skill consists of a bundle that includes scripts, instructions, and assets, which can be run in a hosted shell environment with GPT-6 Astra, or locally. Skills are meant for repeatable procedures, conditional workflows, and code execution. Key benefits include independent versioning and reduced system prompt complexity. The package structure requires a `SKILL.md` manifest, while upload options include direct file upload or ZIP archives. The post outlines best practices for making skills discoverable and managing versions, stressing the importance of clear metadata and examples for effective routing. The functionality enhances the API's usability by providing structured workflows that can be invoked as needed. For a practical implementation, users are encouraged to refer to the CSV insights skill example provided.

---

### [model-checks.md](https://github.com/openai/openai-cookbook/blob/0fe1d036960048251110ee0e4cf58c36c63f6168/.github/model-checks.md)
**Source:** openai/openai-cookbook

The blog post provides guidelines for checking retired model IDs in a project repository using a Python script. Users can run `python3 .github/scripts/check_models.py` to list instances of retired models in tracked examples and articles. The script is also set to run weekly and can compare changes using the `--changed` option. Additionally, users are instructed to update the `model-shutdowns.json` file with details from the API deprecations documentation, including 173 model IDs as of December 18, 2026. The text check identifies model references in various programming languages and Markdown, focusing on code and documentation integrity while ignoring saved outputs. Manual review is encouraged for certain dynamic values and historical code changes.

---

### [sample-catalog.md](https://github.com/openai/openai-cookbook/blob/66070b0d433abe64e221eb226c079bf320fdeace/.github/sample-catalog.md)
**Source:** openai/openai-cookbook

The blog post discusses a sample maintenance catalog for tracking maintenance evidence within a coding repository. Key points include the requirement for each example to have a unique entry and a primary runnable file, with paths relative to the repository root. It emphasizes the importance of properly documenting model IDs, dependencies, and test files, with specific guidelines for setting the stages of samples: starting as `candidate`, progressing to `maintained` after review, and marking as `deprecated` when retiring a sample. Users are directed to utilize Python 3.11 or later and a specific JSON schema for validation and testing of the catalog.

---

### [codex_prompting_guide.ipynb](https://github.com/openai/openai-cookbook/blob/102455c36fa8398b07ff1c1e1a296881c5311e0a/examples/gpt-5/codex_prompting_guide.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses the capabilities and features of the Codex model, particularly the `gpt-5.3-codex`, tailored for agentic coding through an API. Key advancements include improved speed and efficiency, with higher intelligence for long-duration tasks. The model supports extended reasoning without hitting context limits and excels in Windows environments, especially PowerShell. To optimize performance, users are encouraged to update prompts and tools based on best practices outlined in the guide. It emphasizes autonomy, persistence, and delivery of working code while implementing thorough error handling and efficient read operations. Recommendations for prompt construction highlight the importance of clarity in instructions and context. Finally, users are urged to maintain a focus on user-friendly feature implementation in both backend and frontend tasks, ensuring the final output is polished and ready for testing.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/14434b533f931c56236c23352f5364b8efe78e23/examples/decisions/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API, which facilitates decision-making for applications by analyzing text, images, and JSON inputs. Key examples highlighted include customer support routing and product review comparisons, demonstrating practical applications of the API.

One specific application example routes banking support requests into four queues based on defined choice questions, detailing the setup process and script functionality. Users can preview requests offline and run a demo to assess ten banking-support messages, examining the output for queue assignments and confidence levels.

The post also discusses how to adapt the API for customized applications, emphasizing the need for evaluation and adjustment of thresholds to ensure accuracy in production settings. Additionally, it provides resources such as scripts, a guided notebook, and testing utilities for users to implement and refine their integration with the Decisions API.

---

### [pull_request_template.md](https://github.com/openai/openai-cookbook/blob/d2e0d79451765284f94511715b353b8dae767ee5/.github/pull_request_template.md)
**Source:** openai/openai-cookbook

The blog post outlines necessary changes for a pull request (PR) aimed at enhancing the OpenAI Cookbook. The primary objective is to improve the cookbook by ensuring new content meets submission guidelines, is properly reviewed, and maintains high standards as per outlined rubrics. Key actions include completing the new cookbook submission steps, reviewing new recipes against the rubric, and confirming runnable samples meet quality requirements. Furthermore, contributors are expected to document their work, link to relevant guides, and provide offline test commands, ensuring comprehensive evaluations of any new or modified content. This structured approach aims to bolster the quality and usability of the cookbook.

---

### [CONTRIBUTING.md](https://github.com/openai/openai-cookbook/blob/d2e0d79451765284f94511715b353b8dae767ee5/CONTRIBUTING.md)
**Source:** openai/openai-cookbook

The blog post outlines guidelines for contributing to the OpenAI Cookbook, a community-driven resource designed for sharing practical examples and workflows for OpenAI technologies. It encourages contributions to both existing content and new examples, with an emphasis on maintaining clarity, relevance, and correctness. Guidelines include selecting issues or pull requests to address, proposing new content in a dedicated Slack channel, and ensuring runnable and well-documented examples. Contributors are advised to validate their changes and follow specific tagging conventions to classify their contributions effectively. The post emphasizes thorough review processes and the importance of engaging with maintainers and relevant teams before publication. Key areas are outlined for contributor focus, including reproducibility, simplicity, and public access to resources.

---

### [document_and_multimodal_understanding_tips.ipynb](https://github.com/openai/openai-cookbook/blob/7198d5f31a0da516775d2b98e0092124abf100f8/examples/multimodal/document_and_multimodal_understanding_tips.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses the advancements of GPT-5.4 for handling complex multimodal tasks involving document analysis and vision systems. Key features include improved interpretations of challenging document types—such as handwritten forms and charts—within a single model pass. Effective model configuration is critical, with specific parameters impacting performance, including image detail, verbosity, reasoning effort, and tool integration.

The post outlines configurations for:
- Image detail settings to enhance clarity for dense or low-quality images.
- Verbosity adjustments to ensure faithful transcriptions.
- Increased reasoning effort for tasks requiring multi-step reasoning, such as analyzing layouts or charts.
- Utilization of the Code Interpreter for detailed inspections involving multiple regions of a document.

The guide serves as a framework for optimizing document handling tasks, highlighting practical implementation strategies and examples for users aiming to maximize GPT-5.4's capabilities.

---

### [workspace-agents-api-trigger.ipynb](https://github.com/openai/openai-cookbook/blob/66b18898e9f5d2663b1f54c451145e2cd056913f/examples/chatgpt/workspace_agents/workspace-agents-api-trigger.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses the functionality of Workspace Agents within ChatGPT, focusing on how to trigger these agents via an API. Workspace Agents allow teams to streamline repetitive tasks by saving workflows, which can be executed through external system triggers. Users will learn how to set up an API channel, write agent instructions, and configure outputs for efficient communication. Important prerequisites include having Workspace Agents enabled and understanding how to manage API tokens securely. The triggering mechanism operates asynchronously, meaning that once an event is initiated, the system queues it without waiting for a completion response. Ultimately, by following the detailed steps, users will establish a functional integration to activate Workspace Agents from external events, facilitating smoother operations in their workflows.

---

### [Build_iterative_repair_loops_with_Codex.ipynb](https://github.com/openai/openai-cookbook/blob/8e5513cb8d4268935c5382f7c5f759e894c172e7/examples/codex/Build_iterative_repair_loops_with_Codex.ipynb)
**Source:** openai/openai-cookbook

The blog post details the development of a closed-loop agent workflow utilizing Codex to enhance documentation reliability by detecting, repairing, and validating stale or inaccurate API and SDK examples. The workflow consists of three phases: 

1. **Review:** Codex assesses current artifacts and produces structured findings without modifying files.
2. **Repair:** It applies specific edits based on the review findings and validation feedback, creating a new copy of the artifact.
3. **Validate:** The system performs checks on the repaired copy, determining remaining issues that inform the next review cycle.

The article encourages users to set up the live loop with Codex and Jupyter, providing instructions for local execution. Structured outputs enable iterative improvement and adaptability across various artifacts, ensuring debugging and enhancement processes are efficient.

---

### [audio_understanding_voice_tuning.ipynb](https://github.com/openai/openai-cookbook/blob/3cdf5cbc9c048cb7124f647622895bc538cba9cb/examples/audio/audio_understanding_voice_tuning.ipynb)
**Source:** openai/openai-cookbook

The blog post outlines a comprehensive framework for evaluating and tuning GPT-Live voices via an audio understanding process, specifically targeting bilingual shopping assistants. Key features include building a repeatable audio evaluation loop, which involves preparing and replaying audio recordings, assessing complete responses, and comparing baseline revisions. The default notebook supports Spanish, Arabic, and Hindi recordings, and introduces a structured environment for offline and live workflows. Users can benefit from existing evaluation tables, voice-design recipes, and practical methods for tuning based on audio understanding findings. The article encourages specific set-ups and configurations to facilitate voice generation, conversation grading, and higher-quality audio outputs. Additional resources such as a companion guide enhance the understanding of the evaluation loop and tuning methodology.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/3cdf5cbc9c048cb7124f647622895bc538cba9cb/examples/audio/audio_understanding_voice_tuning/README.md)
**Source:** openai/openai-cookbook

The blog post details a structured approach to evaluate and tune the GPT-Live system using audio conversations. Key components include a narrative guide and an executable notebook for practical implementation. Users are instructed to create a Python environment and utilize JupyterLab to run the project. The post outlines workflows for various objectives, such as reviewing saved examples, comparing conversations, and tuning prompts based on audio evidence. Special emphasis is placed on configurations for speech generation and live conversation replay, including the necessity for API keys and settings adjustments. Additionally, specific processes for improving a Spanish voice are provided. Users can engage with detailed prompts for conversation judgement and voice design, as well as implement a matrix for stress testing and validation of voice functionalities. Overall, the post serves as a comprehensive guide for leveraging audio understanding to enhance GPT-Live conversations.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b4b691a36edae483838bc4ca6a7f02c1782b6b93/examples/chatgpt/daily_usage_limits/scripts/README.md)
**Source:** openai/openai-cookbook

The blog post outlines the process for verifying a usage budget starter in a repository. It details the commands to be executed from the `examples/chatgpt/daily_usage_limits` directory, emphasizing the requirement of Python 3.11 or later for packaging checks and Node.js 24 or later for local simulations. The commands provided facilitate various tests, including packaging verification and running demos with simulated accounts. Successful completion of the demos is indicated by the message "Demo complete. All simulated state stayed in memory." The process also includes steps for rebuilding the ZIP file after file modifications and highlights the importance of verifying the extracted starter through a dedicated documentation link.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/b27b52a930285ac50dd89fe36eb85dc63927e40e/examples/decisions/product_content_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API, designed to provide typed answers to questions about text, images, and JSON based on provided evidence. It outlines how the API supports a product-review workflow by returning outcomes such as `match`, `mismatch`, or `insufficient_evidence`. The use case highlights a retailer's process for reviewing product listings and marketing campaigns, ensuring that details and visuals align with predefined requirements.

Key features include the ability to check asset validity against catalog records, using shared inputs for listing and campaign reviews. The post includes setup instructions for running a Python notebook that demonstrates API calls and review rules. It emphasizes that the application can be adapted with existing data and that model outputs do not guarantee accuracy. Key files provided include implementation notebooks and helper scripts.

---

### [product_content_review.ipynb](https://github.com/openai/openai-cookbook/blob/b27b52a930285ac50dd89fe36eb85dc63927e40e/examples/decisions/product_content_review/product_content_review.ipynb)
**Source:** openai/openai-cookbook

The blog post introduces the **Decisions API**, designed to evaluate multimedia content—texts, images, and JSON—returning structured evaluation results. Specifically leveraging **choice questions**, the API compares submitted images against catalog records and reference materials, facilitating independent checks on product details, such as color and configuration.

For instance, a retailer reviewing a navy backpack uses the API to ensure supplier listings and campaign creatives meet defined criteria. The blog illustrates this with examples, detailing how various listings are evaluated for matches, mismatches, or insufficient evidence.

Key features include the ability to run multiple checks simultaneously through a single API call, confident handling of verdicts that trigger different editorial outcomes, and structured outputs suitable for generating contextual explanations. Overall, the Decisions API streamlines the review process in retail and marketing, ensuring compliance with product and campaign standards.