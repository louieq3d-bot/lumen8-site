---
title: "Manage API jobs"
description: "How to submit asynchronous API work, track its status, retrieve results and handle failures — pending API documentation checks."
product: lumen8
lang: en
section: api
slug: manage-api-jobs
status: review
check_markers: 20
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Manage API jobs

[CHECK: is an asynchronous API-jobs feature available to customers, and what are its supported operations?]

The instructions below describe the general pattern for long-running API work: submit the request, keep the identifier it returns, use that identifier to follow the work, then read the outcome. Each step needs confirmation against the API documentation before you rely on it.

## Before you start

- You need access to the Lumen8 API.
- [CHECK: required API authentication method and scopes are not provided in the facts.]
- [CHECK: verify the job identifier field and the status, result, and cancellation requests in the API documentation.]
- [CHECK: accepted job types and submission fields are not provided in the facts.]

## Submit asynchronous work

1. Send the request for the asynchronous operation to its endpoint.
   - [CHECK: verify the submission endpoint in the API documentation.]
2. Read the response and keep the identifier it returns.
   - [CHECK: verify the job identifier field in the API documentation.]
3. Do not treat the submission response as the final result; use the identifier while the work runs.
   - [CHECK: verify what the submission response contains beyond the identifier.]

## Track job status

1. Retrieve the job using its identifier.
   - [CHECK: verify the job status endpoint and its request format.]
2. Read the status returned for the job.
   - [CHECK: verify the status values the job can report.]
3. Follow the job until it reaches a finished state.
   - [CHECK: verify the recommended polling behaviour and interval.]

## Retrieve results

1. Once the job has finished, read the result it carries.
   - [CHECK: verify whether status and result are retrieved through one operation or separate operations.]
2. [CHECK: verify the result retrieval operation and completed-state condition.]
3. [CHECK: verify the result field and response schema.]
4. [CHECK: verify how a completed job with no result is represented and handled.]

## Handle job failures

1. Read the failure state and error details returned for the job.
   - [CHECK: verify the failure states and error response format.]
2. [CHECK: verify the supported recovery procedure for each failure state.]
3. [CHECK: verify whether resubmission is supported and any retry rules.]
4. To stop a job that is still running, use the cancellation operation.
   - [CHECK: verify whether a cancellation operation exists and which job states it supports.]

## Tips

- Store the job identifier as soon as you submit the request.
- Distinguish a failed job from a finished job that carries no result.
- [CHECK: verify whether job-stage information is available and how it should guide retries.]
- [CHECK: verify whether concurrent duplicate submissions are prevented or discouraged.]

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Handle API errors](../api/handle-api-errors.md)
- [Manage API jobs](../api/manage-api-jobs.md)
