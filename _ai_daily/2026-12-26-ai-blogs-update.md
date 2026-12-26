---
title: AI Trends Spotlight - Automation, Voice Tech, and Integration Excellence
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-26"
---
Across these blog posts, several key trends and announcements emerge:

- **Advancements in Workflow Automation and Evaluation:** New multi-agent systems (e.g., using the gpt-6-luna agent via the Agents API) automate bulk review tasks for invoices and contracts, increasing efficiency while maintaining human oversight. Strict expense review policies ensure compliance and accuracy, with specialist subagents and coordinators adhering to clear escalation and documentation protocols.

- **Enhanced Voice and Translation Capabilities:** Two new evaluation frameworks—CRAWL and WALK—enable comprehensive and scalable testing of GPT Live voice agents. CRAWL supports structured, single-turn automated audio tests, while WALK leverages authentic human recordings for nuanced, batch-scale analysis of agent response, tool use, and interaction quality. Additionally, real-time phone translation demos using Twilio and OpenAI APIs offer innovative, developer-friendly solutions for cross-language communication.

- **Seamless Integration and Developer Support:** Deployment guides and code samples illustrate streamlined integration of OpenAI models into production environments, notably with support for Amazon Bedrock and the OpenAI Responses API. Features include structured outputs, state management, file input handling, and robust environment configuration for advanced text generation.

- **Best Practices and Open-Source Collaboration:** Posts emphasize strong project organization, testing, and contribution review processes in the OpenAI Cookbook, ensuring maintainable, high-quality community code. Specific comparisons of API-based code editing methods (apply_patch vs. insert_button) highlight a commitment to ongoing evaluation, semantic accuracy, and ease of troubleshooting in developer tools.

In summary, these updates reflect a push toward more powerful, customizable automation platforms; rigorous evaluation of voice and language AI agents; expanded real-time interaction capabilities; and a continued focus on robust, accessible tooling and collaborative development for the OpenAI ecosystem.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/68d0f64c238e1d59efbbff50020b51fa03b0fc23/examples/agents_api/apps/document_review/README.md)
**Source:** openai/openai-cookbook

The blog post outlines a new feature for bulk review of invoices and contracts using an Agents API with a `gpt-6-luna` agent. This system automates document processing by assigning tasks to specialist subagents, generating individual reports, and providing a consolidated summary, while leaving final approvals to human reviewers. Users need Python 3.14+, Docker, and OpenAI API keys to set up the application.

The workflow includes mounting documents and policies, validating reports, and managing output. Key functionalities allow multi-agent delegation and strict validation of invoices against original documents to ensure accuracy. Furthermore, customization of review policies is possible by replacing the included policy with team-specific guidelines without needing to rebuild the Docker image. Overall, the application enhances efficiency in document handling while maintaining oversight for final decisions.

---

### [SKILL.md](https://github.com/openai/openai-cookbook/blob/68d0f64c238e1d59efbbff50020b51fa03b0fc23/examples/agents_api/apps/document_review/skills/expense-review-policy/SKILL.md)
**Source:** openai/openai-cookbook

The blog post outlines the "Expense Review Policy" (Policy ID: AP-104) aimed at ensuring compliance in reviewing invoices, expense receipts, and service contracts against accounts payable guidelines prior to human approval. Key features include:

- Thorough reading and extraction of invoice details, ensuring all arithmetic uses Python's `decimal.Decimal`.
- A structured approach to identifying and escalating discrepancies between stated and calculated totals.
- Specification that contracts must be reviewed for risks, including automatic renewals and unilateral price increases.
- Documentation categories for review decisions: "needs_info," "escalated," and "ready_for_approval."

The post stresses that specialists must accurately report findings, while coordinators are the only ones authorized to generate summaries, reinforcing strict procedural adherence before any financial decisions are made.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/6cd827aa10c7fedc4d74be49dc90e4f576517201/examples/audio/duplex_voice_agent_evaluation/walk_harness/README.md)
**Source:** openai/openai-cookbook

The blog post introduces WALK, a new voice evaluation harness designed to assess GPT Live voice agents using recorded calls. Key features include the use of approved human recordings to maintain authenticity in accents, pronunciation, and audio conditions, while offering fallback synthetic audio if necessary. Unlike its predecessor, CRAWL, WALK does not modify or generate caller audio during evaluations. It facilitates examinations of user-agent interactions, accurately capturing responses, tool usage, and application states. The evaluation process streams audio to the GPT Live agent and employs deterministic checks against reference data. Results and metrics focus on task completion, audio quality, and user interaction insights. Additionally, WALK allows for scalable evaluations with options for batch processing and various acoustic conditions, along with flexible configurations and outputs for thorough analysis of voice performance.

---

### [openai_models_with_amazon_bedrock.ipynb](https://github.com/openai/openai-cookbook/blob/91598c2907c417b50952afb17abee706e28a3e19/examples/partners/AWS/openai_models_with_amazon_bedrock.ipynb)
**Source:** openai/openai-cookbook

The blog post provides a comprehensive guide to using OpenAI models on Amazon Bedrock, focusing on a practical support-assistant workflow for a fictional retailer named BrightCart. Key features include access to an OpenAI-compatible Responses API, support for structured outputs, direct file inputs, and response state management. The guide outlines steps to configure the Bedrock environment, verify the Responses endpoint, and utilize the OpenAI Python SDK. Important topics covered include sending text requests, integrating file inputs, managing conversation states, caching prompts, and performing background processing. It specifies the required environment variables, dependencies, and the default model and region settings (`openai.gpt-5.4` in `us-west-2`). Overall, the article serves as a foundational resource for implementing advanced text generation workflows using OpenAI models in a production environment.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/f0784441f222704304c24bc6ba7f1d644591c2ba/examples/voice_solutions/realtime_translation_guide/twilio-translation-demo/README.md)
**Source:** openai/openai-cookbook

The blog post introduces a server-side demo for two-person phone translation using Twilio Media Streams and the `gpt-realtime-translate` API. Callers dial a shared Twilio number and indicate their preferred languages, enabling real-time translations between them. The server processes audio from Twilio, converting it for translation and then sending it back as `media` messages.

Key features include Node.js installation for local testing, instructions to simulate calls without a phone number, and steps to connect a Twilio number for live testing. The demo incorporates a structured call flow, detailing how calls are paired and translated. It highlights deployment considerations, such as using separate secrets for Twilio and OpenAI credentials. 

A limitation noted is the lack of fallback for untranslated audio, which may lead to silence if no translation is available. Overall, the demo showcases an innovative approach to real-time language translation in phone calls.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/25ea1c9e50ecfba9272a02088eafa223462b40d2/examples/audio/duplex_voice_agent_evaluation/crawl_harness/README.md)
**Source:** openai/openai-cookbook

The blog post announces the release of CRAWL, a single-turn evaluation harness designed for testing GPT Live voice agents. This tool transforms scenario text into reusable audio, evaluates the voice agent's performance on a spoken request, and grades various aspects such as response relevance, delegation, and tool execution. CRAWL is efficient in identifying regressions and comparing different configurations without the need for pre-recorded audio.

Key features include:

1. A structured setup for input scenarios and expected outcomes.
2. Detailed metrics for assessing task completion, audio performance, and tool accuracy.
3. Options for executing evaluations in concurrency and selectively testing scenarios.

Users can enhance configurations through a TOML file and access comprehensive output artifacts, including audio files, transcripts, and event logs. CRAWL aims to improve the evaluation of voice interactions while maintaining privacy and efficiency.

---

### [AGENTS.md](https://github.com/openai/openai-cookbook/blob/2fe0eedf26973f65f2d90c92cc424ce6569bba84/AGENTS.md)
**Source:** openai/openai-cookbook

The blog post outlines structured guidelines for organizing and managing contributions to a cookbook for OpenAI APIs. Key points include:

- **Project Structure**: Organize examples and articles in dedicated folders, ensuring proper documentation and attribution through metadata files.
- **Development Practices**: Utilize a virtual environment for dependencies, follow PEP 8 coding standards, and ensure notebooks are clearly structured and well-documented.
- **Testing**: Run tests thoroughly before commits, mock external dependencies, and document required environment variables rather than hardcoding sensitive information.
- **Pull Request Protocol**: Follow a submission checklist and perform thorough reviews for consistency, clarity, and accuracy in contributions. 
- **Recent Learnings**: Addressed issues like virtual environment conflicts, testing module resolution, and grading methods to enhance the framework's robustness and usability.

These guidelines aim to streamline collaboration and maintain high-quality contributions in the repository.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/2fe0eedf26973f65f2d90c92cc424ce6569bba84/examples/codex/prompting/README.md)
**Source:** openai/openai-cookbook

The blog post compares two methods for editing code using OpenAI's Responses API: `apply_patch` and `insert_button`. The `apply_patch` method allows the model to select the file and propose a diff, while `insert_button` lets the application determine the insertion point, with the model providing a JSX line. It includes setup instructions to run the examples with the OpenAI Cookbook and a walkthrough for conducting live comparisons. The procedures ensure API calls do not require a project file or external cleanup. A Python script is provided for comparing results against expected outputs. The post emphasizes the importance of testing for semantic equivalence and troubleshooting potential API errors. Lastly, it mentions ongoing maintenance needs for the sample code.