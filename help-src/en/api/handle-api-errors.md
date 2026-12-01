---
title: "Handle API errors"
description: "Guidance for reading an API error response, deciding whether to retry a failed call, and recording details for diagnosis."
product: lumen8
lang: en
section: api
slug: handle-api-errors
status: review
check_markers: 0
source_commit: ade65a8f9
generated: 2026-12-01
generator: MiniMax-M3, [CHECK] points resolved against the production code (review before publishing)
---
# Handle API errors

## What this does

This guide covers what to do when an API call fails: how to read the error response, when a call is safe to repeat, how to capture the details you need for support, and how to narrow down the cause. Lumen8 can be deployed on your own machine, so the exact error codes and retry policy for your deployment must be confirmed against the live API before you rely on them.

## Before you start

Have the failed request ready: the method, the path, the parameters you sent, and the complete response body. Keep them together as you work through the checks below.

## Common API error responses

## Retry failed calls

1. Record the failed request and the error returned.
2. Check whether the operation is safe to repeat. Do not repeat an operation that may already have created or changed a resource without checking first.
3. Retry when the API indicates that it is safe to retry.
4. Stop retrying once the operation reaches its documented retry limit.

## Use fallback procedures

## Check request limits

## Diagnose failed calls

1. Confirm that the request reached the API.
2. Read the response status and the error message.
3. Record the method, path and parameters you sent. Remove credentials, tokens and other sensitive values before sharing the record.
4. Compare the failed request with a request that succeeded. Look at identifiers, parameter types and required fields.
5. If the call returned an identifier of any kind, keep it with the record.
6. If the request is still failing, note the time, method, path, sanitised parameters and the complete response body, then pass them to the team that supports your deployment.

## If something goes wrong

### The call returns a validation error

1. Read the field, parameter or value named in the error message.
2. Compare the request against the same request that worked, checking parameter names, types and required fields.
3. Correct the request and submit it again.

### The request times out

1. Check whether the operation may still be running before resubmitting it.
2. If the operation is safe to repeat, retry it and record the outcome.
3. If it is not safe to repeat, check your deployment's own job or activity records before sending it again.

### The response indicates an access or permission failure

1. Confirm which account or token made the call.
2. Check that the caller has access to the resource named in the error.
3. Use a supported account and authentication method.

### The service is unavailable:

1. Check the connectivity guidance for your deployment.
2. Keep the request details, including any identifier the response supplied.
3. Retry only after confirming that repeating the operation is safe.

For more help, see [Troubleshoot API connectivity](../troubleshooting/troubleshoot-api-connectivity.md).

## Related

- [Use the Lumen8 API](../api/use-the-api.md)
- [Manage API jobs](../api/manage-api-jobs.md)
- [Troubleshoot API connectivity](../troubleshooting/troubleshoot-api-connectivity.md)
- [Handle API errors](../api/handle-api-errors.md)
