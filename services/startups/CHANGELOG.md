# aws-sdk-startups

## 0.4.0

### Minor Changes

- 060882e: feat!: remove serializers and deserializers that no operation uses

  The modules in `capo_<service>.types` and `capo_<service>.errors` had functions to write a type to a request and to read it from a response, even when a type only ever appears in one of the two. Now a type that only requests use has no `deserialize_*` function, and a type that only responses or errors use has no `serialize_*` function. Together, the packages' source code is 7% smaller.

  What the clients take and return has not changed. You are only affected if you import these functions yourself, for example `deserialize_aws_json_1_0` from `capo_sqs.types.send_message_request`.

- 9acd0a5: feat: declare support for Python 3.15

## 0.3.0

### Minor Changes

- 508c071: fix: free the connection of a cancelled async request

  Cancelling an async request, with a timeout for example, could keep its connection slot taken. After 10 of those, every later request to the same host waited forever, most easily under trio. The clients now require `zapros` 0.30.0, which fixes this. Sync clients were not affected.

## 0.2.0

### Minor Changes

- 9463a54: feat!: require Python 3.11, drop Python 3.10

  Python 3.10 reached its end of life in October 2026, so every package now declares `requires-python = ">=3.11"`. On Python 3.10, `pip` and `uv` keep resolving to the last release that supported it; upgrade to Python 3.11 or newer to get this release and the ones after it.

## 0.1.0

### Minor Changes

- dffb6d6: feat: add partnercentral-analytics and startups services
- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.
