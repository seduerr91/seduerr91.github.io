---
title: Voice AI Safeguards - Elevating Cooking Assistant Safety
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-23"
---
The blog posts highlight the integration of robust guardrails into GPT-Live voice agents, particularly for a cooking assistant application. Core trends include a dual focus on user safety and application integrity through real-time input checks (such as abusive language and off-topic requests), and the use of both prompting and application-side interventions to manage conversations. Implementation details emphasize the technical setup—covering software requirements, session management, and performance considerations—while stressing the importance of balancing natural user interactions with effective oversight. Overall, the announcements underscore a design shift toward more responsible, context-aware voice AI experiences through enhanced regulatory mechanisms during live conversations.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/3e4ad91342e3c558d0156b7102ef1695cc6bfc82/examples/gpt_live_guardrails/README.md)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of guardrails for GPT-Live voice agents through the use of the `gpt_live_guardrails.ipynb` notebook. It contrasts a basic cooking assistant model using only prompting with various application-side examples that integrate user input checks. Key features include three guardrail examples focused on term checks, off-topic guidance, and handling overlapping audio during conversations. 

The post outlines requirements for running live conversations, including necessary software and API access, and provides instructions for local setup. It notes performance considerations, such as audio playback and intervention protocols. Additionally, users are guided on session management, including inspecting and saving session data for analysis. Overall, the blog emphasizes the importance of balancing user interaction with effective oversight to enhance the capabilities of GPT-Live agents.

---

### [gpt_live_guardrails.ipynb](https://github.com/openai/openai-cookbook/blob/3e4ad91342e3c558d0156b7102ef1695cc6bfc82/examples/gpt_live_guardrails/gpt_live_guardrails.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses the implementation of guardrails for the GPT-Live cooking assistant, focusing on maintaining application integrity and user safety during voice interactions. Key features include:

1. **User Input Checks**: Detect abusive language, block specific words, handle off-topic requests, and ask for clarifications to create a respectful conversation.
2. **Application-Side Guardrails**: Implement checks on user input and assistant output during live interactions, with options for immediate intervention or determining when to cancel requests.
3. **Technical Setup**: Guidelines for setting up necessary Python libraries, configuring audio devices, and managing API keys.
4. **Prompting Mechanisms**: Utilizing prompting to control conversation and delegate tasks to backend systems while adhering to defined guardrails.
5. **Tradeoffs**: Discusses the balance between input and output guardrails, emphasizing the need for design considerations in handling real-time speech and responses.

These guardrails ensure that GPT-Live behaves appropriately according to the context of use, enhancing user experience.