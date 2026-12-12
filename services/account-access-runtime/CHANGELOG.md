# aws-sdk-account-access-runtime

## 0.3.0

### Minor Changes

- 76034cc: feat: add the paginators missing from 11 services

  76 operations that return their results in pages had no `iter_*` method, so the next-page token had to be passed by hand. Each of them now has one, among them Lambda `iter_list_functions` and `iter_list_aliases`. The services are Access Analyzer, Account Access Runtime, Backup Gateway, Backup Search, Clean Rooms, DataZone, End User Messaging, Lambda, Marketplace Agreement, Pinpoint SMS Voice V2 and Social Messaging.

  ```python
  from capo_lambda import AsyncLambdaClient

  async with AsyncLambdaClient(region="us-east-1") as lambda_:
      async for function in lambda_.iter_list_functions():
          function["function_name"]  # "my-function"
  ```

  The sync clients have the same methods.

- f2c91af: fix: stop paginating when the service repeats the token

  Some operations signal the last page by returning the token the request sent instead of leaving it out. An `iter_*` method then repeated that request forever: CloudWatch Logs `iter_get_log_events` never returned once it reached the end of a log stream. Every paginator now stops at a page whose token equals the one it was requested with.

- 098e283: chore: regenerate the endpoint runtime

## 0.2.0

### Minor Changes

- 802a66a: chore: regenerate services, no API changes

## 0.1.0

### Minor Changes

- 28169de: feat: add six new services
