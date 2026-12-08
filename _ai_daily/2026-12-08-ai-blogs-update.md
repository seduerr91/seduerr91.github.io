---
title: Unlocking Efficiency with OpenAI's New Decisions API
tags: [AI, Blogs, Cookbooks]
style: fill
color: primary
description: "A summary of new posts from openai/openai-cookbook on 12-08"
---
**Meta-Summary:**

OpenAI’s new Decisions API is prominently featured across the blog posts, with a focus on its rapid, structured, and flexible approach to evaluating text, images, and JSON data. Key trends include the API’s significant speed improvement—being around 10 times faster than the previous Responses API—and its practical applications in both customer support message routing and content review workflows for product listings and campaigns. The API offers typed, explainable outcomes (e.g., match, mismatch, insufficient evidence) along with confidence scores, enabling efficient, automated decision-making processes. Posts highlight features such as customizable queue definitions, probabilistic judgments, compatibility with downstream workflows, and easy integration with existing data systems through code examples and resources. Overall, the Decisions API marks a substantial advancement for automating and enhancing content classification, product validation, and workflow decisioning in modern applications.

## New Cookbook Recipes

### [README.md](https://github.com/openai/openai-cookbook/blob/b95ea38718e42c0ebe69c52811f0920a94f2913d/examples/decisions/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the new Decisions API by OpenAI, designed to efficiently handle focused questions about text, images, and JSON, achieving responses approximately 10 times faster than the Responses API. Key features include customer support message routing, where banking-support queries are classified into four specialist queues based on predefined criteria using the `gpt-6-luna` model. The post provides a hands-on example with setup instructions, allowing users to classify messages like "I was charged a fee for a card payment" into specific queues. Users can execute demo scripts in Python, with the ability to customize queue definitions and test inputs. The content emphasizes practical implementation and testing while providing additional resources for adaptation and development. Overall, the Decisions API enhances content classification and decision-making workflows in applications.

---

### [README.md](https://github.com/openai/openai-cookbook/blob/dad23fd7a7d5827e37466608d5cf4a6a15e859f1/examples/decisions/product_content_review/README.md)
**Source:** openai/openai-cookbook

The blog post introduces the Decisions API, designed to evaluate evidence through structured questions related to product listings and campaigns, producing results classified as `match`, `mismatch`, or `insufficient_evidence`. This API facilitates an efficient product-review process, providing probabilities and confidence levels for each outcome while accommodating independent queries based on shared JSON and image data.

A practical use case is highlighted where a retailer reviews product images and campaign materials. The workflow involves checks against established requirements, with mismatches flagged for editor review. The post includes instructions for running a Jupyter notebook, dependencies setup, and adapting workflows to incorporate existing data systems. Key resources available include the use-case implementation notebook, utilities for image handling, and fictional catalog data for demonstration purposes.

---

### [product_content_review.ipynb](https://github.com/openai/openai-cookbook/blob/dad23fd7a7d5827e37466608d5cf4a6a15e859f1/examples/decisions/product_content_review/product_content_review.ipynb)
**Source:** openai/openai-cookbook

The blog post discusses the capabilities of the Decisions API, which evaluates various inputs, including text and images, to provide typed responses through independent judgments. This API facilitates product listing and campaign reviews by enabling checks on attributes like color and configuration, yielding outcomes of match, mismatch, or insufficient evidence. 

Key features include structured outputs for explanation generation, the ability to handle multiple judgment criteria in workflow, and a process for reviewing submitted assets against predefined catalog and campaign requirements. Practical examples demonstrate how to assess images for discrepancies and determine the necessary editorial review steps, emphasizing the need for clear and accurate representations in retail product listings and marketing campaigns.