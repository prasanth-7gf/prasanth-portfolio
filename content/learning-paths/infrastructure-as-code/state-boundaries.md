---
title: Find the environment boundary
summary: Trace how a routine command knows which environment it will affect.
order: 2
visual:
  scene: page
  caption: The backend identifies the state. The provider identity identifies the account. Check that
    both belong to the intended environment.
  label: Environment check
  items:
  - Backend key
  - Cloud account
---

## Three separate choices

The configuration declares desired infrastructure. The backend identifies the state. Provider credentials determine which cloud account can receive the calls. A folder called production cannot enforce agreement between those three choices.

## Practice

Draw a table with one row for staging and one for production. Give each row a backend key, an account alias and an input file. Now swap only the backend keys. Which check could catch the mismatch before anyone applies the plan?

## Check your reasoning

Verifying the account catches a credential mismatch, but it does not prove that the state belongs to that account. Review both the backend selection and the account identity, then examine whether the plan contains the expected resource addresses.
