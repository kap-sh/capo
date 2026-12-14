# aws-sdk-partnercentral-marketing

## 0.4.0

### Minor Changes

- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.

## 0.3.0

### Minor Changes

- 098e283: fix: assume roles through STS in the client's region

  A profile with `role_arn`, or a web identity token such as an EKS service account, gets its credentials from STS. That call went to `sts.us-east-1.amazonaws.com` whatever region the client was created with, unless `AWS_REGION` or the profile's `region` was set. It now goes to the client's region, so it works from a network that only reaches the regional STS endpoint and in the China and GovCloud partitions.

  ```python
  # ~/.aws/config
  # [default]
  # role_arn = arn:aws:iam::123456789012:role/app
  # source_profile = base

  from capo_s3 import AsyncS3Client

  async with AsyncS3Client(region="eu-west-1") as s3:
      # the role is assumed through sts.eu-west-1.amazonaws.com
      await s3.list_buckets()
  ```

  This applies to every client. The region comes from the client's `region`, then `AWS_REGION`, then the profile's `region`, and every role in a chain of `source_profile` roles is assumed in that one region. When none of them is set, resolving the credentials raises `AssumeRoleError` instead of calling `us-east-1`.

  A provider you create yourself does not see the client's region, so give it one unless `AWS_REGION` or the profile sets it:

  ```python
  from zapros import AsyncClient

  from capo_s3 import AssumeRoleCredentialsProvider, AsyncS3Client

  provider = AssumeRoleCredentialsProvider(AsyncClient(), profile="dev", region="eu-west-1")
  AsyncS3Client(region="eu-west-1", credentials_provider=provider)
  ```

  `WebIdentityCredentialsProvider` takes the same `region` argument.

- f2c91af: fix: stop paginating when the service repeats the token

  Some operations signal the last page by returning the token the request sent instead of leaving it out. An `iter_*` method then repeated that request forever: CloudWatch Logs `iter_get_log_events` never returned once it reached the end of a log stream. Every paginator now stops at a page whose token equals the one it was requested with.

## 0.2.0

### Minor Changes

- 802a66a: chore: regenerate services, no API changes

## 0.1.0

### Minor Changes

- 28169de: feat: add six new services
