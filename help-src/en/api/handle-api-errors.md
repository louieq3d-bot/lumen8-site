---
title: "Handle API errors"
description: "Guidance for reading an API error response, deciding whether to retry a failed call, and recording enough detail to diagnose it."
product: lumen8
lang: en
section: api
slug: handle-api-errors
status: needs-review
check_markers: 15
source_commit: a7067f9b
generated: 2026-11-28
generator: MiniMax-M3 from code fact pack (review before publishing)
---
# Handle API errors

## What this does

This guide covers what to do when an API call fails: how to read the error response, when a call is safe to repeat, how to capture the details you need for support, and how to narrow down the cause. Lumen8 can be deployed on your own machine, so the exact error codes and retry policy for your deployment must be confirmed against the live API before you rely on them.

## Before you start

Have the failed request ready: the method, the path, the parameters you sent, and the complete response body. Keep them together as you work through the checks below.

[CHECK: confirm whether a public Lumen8 API, authentication, and request or job identifiers are supported]

## Common API error responses

[CHECK: the FACTS do not give the API error response codes, status codes or error body schema. Confirm these values against the live API response before publishing.]

[CHECK: the FACTS do not identify which error conditions are retryable, or the delay required before a retry. Confirm the live API policy before setting out exact retry rules.]

## Retry failed calls

1. Record the failed request and the error returned. [CHECK: confirm whether the API supplies request identifiers]
2. Check whether the operation is safe to repeat. Do not repeat an operation that may already have created or changed a resource without checking first.
3. Retry when the API indicates that it is safe to retry. [CHECK: the retry limit and backoff interval are unknown]
4. Stop retrying once the operation reaches its documented retry limit. [CHECK: the retry limit is unknown]

## Use fallback procedures

[CHECK: the FACTS do not specify fallback endpoints, fallback operations or supported fallback behaviour. Confirm the approved fallback procedure for each failed call.]

## Check request limits

[CHECK: the FACTS do not state request-rate limits, burst limits, concurrency limits or quota periods. Confirm these in the live API documentation before quoting them.]

## Diagnose failed calls

1. Confirm that the request reached the API. [CHECK: confirm how API receipt can be verified]
2. Read the response status and the error message.
3. Record the method, path and parameters you sent. Remove credentials, tokens and other sensitive values before sharing the record.
4. Compare the failed request with a request that succeeded. Look at identifiers, parameter types and required fields. [CHECK: confirm the API's site, design, parameter and required-field model]
5. If the call returned an identifier of any kind, keep it with the record. [CHECK: confirm whether request identifiers are issued]
6. If the request is still failing, note the time, method, path, sanitised parameters and the complete response body, then pass them to the team that supports your deployment.

## If something goes wrong

### The call returns a validation error

1. Read the field, parameter or value named in the error message.
2. Compare the request against the same request that worked, checking parameter names, types and required fields.
3. Correct the request and submit it again.

### The request times out

1. Check whether the operation may still be running before resubmitting it.
2. If the operation is safe to repeat, retry it and record the outcome.
3. If it is not safe to repeat, check your deployment's own job or activity records before sending it again. [CHECK: confirm whether the API creates jobs and how a job is identified]

[CHECK: the FACTS do not define the API timeout duration.]

### The response indicates an access or permission failure

1. Confirm which account or token made the call.
2. Check that the caller has access to the resource named in the error.
3. Use a supported account and authentication method. [CHECK: confirm the supported accounts and authentication methods]

### The service is unavailable

1. Check the connectivity guidance for your deployment.
2. Keep the request details, including any identifier the response supplied.
3. Retry only after confirming that repeating the operation is safe.

[CHECK: confirm the connectivity guidance and any linked troubleshooting page]

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Troubleshoot API connectivity](../troubleshooting/troubleshoot-api-connectivity.md)
- [Handle API errors](../api/handle-api-errors.md)
