# aws-sdk-connectscheduling

## 0.7.0

### Minor Changes

- 508c071: fix: free the connection of a cancelled async request

  Cancelling an async request, with a timeout for example, could keep its connection slot taken. After 10 of those, every later request to the same host waited forever, most easily under trio. The clients now require `zapros` 0.30.0, which fixes this. Sync clients were not affected.

## 0.6.0

### Minor Changes

- 9463a54: feat!: require Python 3.11, drop Python 3.10

  Python 3.10 reached its end of life in October 2026, so every package now declares `requires-python = ">=3.11"`. On Python 3.10, `pip` and `uv` keep resolving to the last release that supported it; upgrade to Python 3.11 or newer to get this release and the ones after it.

- ee42584: docs: add argument types to operation and waiter docstrings

  Each argument in a docstring now carries its type and whether it is optional, so help text, editor hovers and tools that read docstrings show it without opening the signature. An alias is written as the Python type behind it, and a structure, union or enum by its full import path.

  ```python
  from capo_sqs import SQSClient

  help(SQSClient.send_message)
  # Args:
  #     queue_url (str): ...
  #     delay_seconds (int, optional): ...
  #     message_attributes (dict[str, capo_sqs.types.message_attribute_value.MessageAttributeValue], optional): ...
  ```

## 0.5.0

### Minor Changes

- d8b4c25: fix: send no Content-Length on a GET, HEAD or DELETE request without a body

  Requests that carry no body, such as S3's `get_object`, `head_object` and `delete_object`, used to send `Content-Length: 0`. They now leave the header out, as HTTP recommends for methods that expect no body. A POST, PUT or PATCH request without a body still sends `Content-Length: 0`.

- 0843a98: fix: accept an empty response body where a JSON object is expected

  A service may answer with no body at all instead of `{}`. That raised a `JSONDecodeError`; it now reads as an empty response.

- 1776d72: fix: fill error fields that the service sends in response headers

  Some errors carry part of their data in HTTP headers rather than the body, most often `retry_after_seconds` from `Retry-After` on `ThrottlingException`, `TooManyRequestsException` and `InternalServerException`. Those fields were always missing from `e.data`; they are now read from the response headers. This applies to every client of a restJson1 service whose errors model such headers.

  ```python
  from capo_lambda import AsyncLambdaClient
  from capo_lambda.errors import TooManyRequestsException

  async with AsyncLambdaClient(region="us-east-1") as lambda_:
      try:
          await lambda_.invoke("my-function", payload=b"{}")
      except TooManyRequestsException as e:
          # before: e.response.headers.get("Retry-After")
          print(e.data.get("retry_after_seconds"))  # "7"
  ```

  A header value that does not parse, such as a `Retry-After` sent as an HTTP date where the model expects a number, leaves the field at its default or unset: the error itself is still raised.

## 0.4.0

### Minor Changes

- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.

- 4dacd9c: fix: raise the modeled error when a JSON error response has an empty body

  Some services send an error with an empty body and the error code only in the `X-Amzn-Errortype` header. Such a response used to raise `UnknownServiceError` with no code; it now raises the matching modeled error, and is retried when the code is a throttling or transient one.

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

## 0.2.0

### Minor Changes

- 802a66a: chore: regenerate services, no API changes

## 0.1.0

### Minor Changes

- 28169de: feat: add six new services
