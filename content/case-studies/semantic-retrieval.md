---
title: "Connecting a language model to stored documents"
summary: "Building the retrieval and tool-integration pieces of an AI-assisted workflow."
category: "Application platforms"
tags: ["Python","Amazon Bedrock","PGVector","LangChain"]
order: 5
visual:
  title: Follow a question to its source passage
  layout: flow
  steps:
  - label: Question
    icon: search
    note: Represent the question as an embedding so it can be compared with stored document embeddings.
  - label: Passage search
    icon: database
    note: PGVector returns candidate passages that are close to the query in the embedding space. Inspect
      what was returned.
  - label: Model context
    icon: document
    note: Supply the selected passages with the question. If the expected passage never reached this step,
      investigate retrieval first.
cover:
  file: semantic-retrieval.svg
  alt: Document pages pass through semantic search to a highlighted source passage.
---

## The engineering problem

A language model needs a way to retrieve material held by the application and interact with the tools behind it. I built parts of a Python workflow that combined model calls, semantic search and external tool access.

## Implementation

I used embeddings and PGVector for semantic retrieval, LangChain and Amazon Bedrock for model-backed workflows, and MCP to connect tools and data sources. I also developed Lambda components and containerized application components with Docker.

## Where to investigate a poor answer

I separate retrieval from generation when reasoning about this design. First inspect the passages returned for a question. If the expected passage is missing, changing the final prompt leaves the retrieval problem in place. If the passage is present, the next question is how the workflow supplied it to the model.

## Operational scope

The work crossed application and infrastructure boundaries. Packaging the service, connecting it to its data store and running the container on EKS were part of delivering the workflow alongside the model integration.
