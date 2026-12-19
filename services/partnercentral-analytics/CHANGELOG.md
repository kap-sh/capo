# aws-sdk-partnercentral-analytics

## 0.2.0

### Minor Changes

- 0843a98: fix: accept an empty response body where a JSON object is expected

  A service may answer with no body at all instead of `{}`. That raised a `JSONDecodeError`; it now reads as an empty response.

## 0.1.0

### Minor Changes

- dffb6d6: feat: add partnercentral-analytics and startups services
- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.

- 4dacd9c: fix: raise the modeled error when a JSON error response has an empty body

  Some services send an error with an empty body and the error code only in the `X-Amzn-Errortype` header. Such a response used to raise `UnknownServiceError` with no code; it now raises the matching modeled error, and is retried when the code is a throttling or transient one.
