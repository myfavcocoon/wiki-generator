def build_outline_prompt(concept, context):

    return f"""
You are generating an article outline using ONLY the provided documents.

Concept: {concept}

Documents:
{context}

Instructions:

You must strictly follow these rules:

1. Use ONLY two heading levels:
   - # for top-level sections
   - ## for subsections

2. Every subsection (##) must be immediately followed by EXACTLY ONE sentence
   that describes the theme of that subsection. It should be concise and descriptive

3. The sentence must summarize information that exists in the documents.

4. Do NOT use prior knowledge. 
   If a topic is not supported by the documents, DO NOT include it.

5. Do NOT invent sections, facts, or terminology that cannot be grounded
   in the documents.


Required output format example:

# Overview
## Definition
A concise explanation of what the concept is.

## Importance
Why the concept is significant or widely used.

# History
## Early development
How the concept first appeared and evolved.

## Modern developments
How the concept is used or studied today.

# Methods
## Key techniques
Major approaches related to the concept.

## Applications
Common practical uses of the concept.

Output requirements:

- Return ONLY the outline
- Do NOT add explanations before or after
- Do NOT include bullet points or numbering
"""