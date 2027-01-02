# aws-sdk-glacier

## 0.20.0

### Minor Changes

- 2c4e0f4: feat!: make internals that looked public private

  Some names that only the clients themselves use could be called or imported like the rest of the API. They are private now, so that they can change later without breaking your code. This applies to every client. If you don't use any of these names, there is nothing to change.

  ```python
  from capo_s3 import AsyncS3Client, SigV4Signer             # before: worked, now: ImportError
  from capo_s3.types.completed_part import serialize_xml     # before: worked, now: ImportError

  AsyncS3Client().operation_options()                        # before: worked, now: AttributeError
  ```

  - The signer classes, such as `Signer` and `SigV4Signer`, can no longer be imported from the package. Credentials and their providers still can.
  - The functions that turn types and errors into a request or read them from a response now start with an underscore: `serialize_*`, `deserialize_*`, `to_*_text`, `from_*_text`, and the `from_json` or `from_xml` of an error class.
  - `redact_sensitive`, which masks secrets before they are logged, is now `_redact_sensitive`.
  - `operation_options` of a client is now `_operation_options`.

  None of them has a public replacement.

## 0.19.0

### Minor Changes

- 24f265d: feat: stream uploads to Glacier, Lambda, CloudSearch and CodeArtifact

  Five operations raised `NotImplementedError` for every body that wasn't `bytes`, so a file had to be loaded into memory first. They now accept a `Body` too: `upload_archive` and `upload_multipart_part` in Glacier, `invoke_async` in Lambda, `upload_documents` in CloudSearch Domain, and `publish_package_version` in CodeArtifact.

  ```python
  from capo_glacier import AsyncGlacierClient, Body

  async with AsyncGlacierClient(region="us-east-1") as glacier:
      await glacier.upload_archive(vault_name="my-vault", account_id="-", body=Body.async_from_path("backup.tar"))
  ```

  AWS wants the hash of the body before the body itself, so the file is read twice: once for the hash, and once to be sent. CodeArtifact reads it once, since you pass the hash as `asset_sha256`. In the other three, a `Body` that can't be opened a second time raises the new `BodyNotReplayableError` before anything is sent.

  A plain iterator can't be read twice, so these operations still don't accept one.

- d054dce: feat(glacier): make `account_id` optional

  Every Glacier operation required `account_id`, even though it is almost always your own account, which Glacier writes as `-`. That is now the default, so you can leave it out.

  ```python
  from capo_glacier import AsyncGlacierClient

  async with AsyncGlacierClient(region="us-east-1") as glacier:
      await glacier.upload_archive(vault_name="my-vault", body=b"Hello, World!")
      await glacier.list_vaults()
  ```

  To work with a vault in another account, pass its `account_id` as before.

- 0d823d3: feat(glacier): compute the hashes of uploads

  Glacier requires two hashes with every upload: the SHA-256 of the body, and a tree hash built from its 1 MiB chunks. `upload_archive` and `upload_multipart_part` now compute and send both. Before, the first was never sent, and the second only if you computed it yourself and passed it as `checksum`.

  ```python
  from capo_glacier import AsyncGlacierClient

  async with AsyncGlacierClient(region="us-east-1") as glacier:
      await glacier.upload_archive(vault_name="my-vault", account_id="-", body=b"Hello, World!")
  ```

  If you compute the tree hash of an upload yourself, you can delete that code. A `checksum` you pass is still sent as it is.

  `complete_multipart_upload` still needs the tree hash of the whole archive from you.

- 060882e: feat!: remove serializers and deserializers that no operation uses

  The modules in `capo_<service>.types` and `capo_<service>.errors` had functions to write a type to a request and to read it from a response, even when a type only ever appears in one of the two. Now a type that only requests use has no `deserialize_*` function, and a type that only responses or errors use has no `serialize_*` function. Together, the packages' source code is 7% smaller.

  What the clients take and return has not changed. You are only affected if you import these functions yourself, for example `deserialize_aws_json_1_0` from `capo_sqs.types.send_message_request`.

- 9acd0a5: feat: declare support for Python 3.15
- 6b53db5: feat!: pass most arguments by name

  Every required argument of an operation could be passed by position, in the order AWS lists them. That made calls hard to read, and when AWS stopped requiring an argument, calls that passed it by position broke. Now only what an operation works on can be passed by position, such as the bucket and key in S3, and only in the packages listed below. In all others, every argument is passed by name.

  ```python
  # Before
  await s3.upload_part("my-bucket", "video.mp4", 1, upload_id, body=part)
  await dynamodb.put_item("users", item)

  # Now
  await s3.upload_part("my-bucket", "video.mp4", part_number=1, upload_id=upload_id, body=part)
  await dynamodb.put_item(table_name="users", item=item)
  ```

  A call that still passes too many arguments by position raises a `TypeError`, and a type checker finds them all without running the code. The names haven't changed, so calls that already use them keep working. The same goes for the `iter_`, `wait_until_` and `presigned_` methods.

  Arguments can still be passed by position in AppConfig Cloud Extension, the Bedrock packages, CloudFront, Direct Connect, ECR, ECS, Inspector 2, Inspector Scan, Interconnect, Invoicing, Kinesis Video WebRTC Storage, License Manager, S3, Secrets Manager, SQS, SSO, SSO OIDC, STS and Transfer Family. The signature of each method shows which ones.

## 0.18.0

### Minor Changes

- 508c071: fix: free the connection of a cancelled async request

  Cancelling an async request, with a timeout for example, could keep its connection slot taken. After 10 of those, every later request to the same host waited forever, most easily under trio. The clients now require `zapros` 0.30.0, which fixes this. Sync clients were not affected.

## 0.17.0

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

## 0.16.0

### Minor Changes

- d8b4c25: fix: send no Content-Length on a GET, HEAD or DELETE request without a body

  Requests that carry no body, such as S3's `get_object`, `head_object` and `delete_object`, used to send `Content-Length: 0`. They now leave the header out, as HTTP recommends for methods that expect no body. A POST, PUT or PATCH request without a body still sends `Content-Length: 0`.

- 0843a98: fix: accept an empty response body where a JSON object is expected

  A service may answer with no body at all instead of `{}`. That raised a `JSONDecodeError`; it now reads as an empty response.

- 228c46f: fix: send a streamed upload as application/octet-stream when no content type is given

  Uploads whose body is raw bytes or a stream, such as S3's `put_object` and `upload_part`, used to go out with no `Content-Type` header. They now send `application/octet-stream`, the same as other binary request bodies, and storage services such as S3 keep that type on the object. A content type you pass yourself still wins.

  ```python
  from capo_s3 import AsyncS3Client

  async with AsyncS3Client() as s3:
      await s3.put_object("my-bucket", "data.bin", body=b"\x00\x01")  # stored as application/octet-stream
      await s3.put_object("my-bucket", "index.html", body=b"<h1>Hi</h1>", content_type="text/html")  # stored as text/html
  ```

  This applies to every client with a streamed upload: S3, Glacier, Lambda, EBS, CodeArtifact, CloudSearch Domain, Lex runtime, MediaStore Data and Omics.

- 3177b2d: fix: leave an optional output document unset when the response body is empty

  Some operations return their whole response body as one optional field, such as Glacier's `get_vault_notifications` (`vault_notification_config`) and S3's `get_bucket_encryption` (`server_side_encryption_configuration`). An empty response body used to fail to parse and raise. The field is now left out of the response instead.

- 2f0003d: fix: send an empty JSON object when an optional request document is left out

  Some operations take their whole request body as one optional argument, such as Glacier's `set_vault_notifications` (`vault_notification_config`) and Pinpoint's `create_app` (`create_application_request`). Leaving that argument out used to send an empty body with no `Content-Type`. It now sends `{}` as `application/json`, as AWS expects.

## 0.15.0

### Minor Changes

- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.

- 4dacd9c: fix: raise the modeled error when a JSON error response has an empty body

  Some services send an error with an empty body and the error code only in the `X-Amzn-Errortype` header. Such a response used to raise `UnknownServiceError` with no code; it now raises the matching modeled error, and is retried when the code is a throttling or transient one.

## 0.14.0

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

## 0.13.0

### Minor Changes

- 802a66a: chore: regenerate services, no API changes

## 0.12.0

### Minor Changes

- 862d88b: feat: add adaptive retry mode

## 0.11.0

### Minor Changes

- 741133f: feat!: represent unknown union variants and events as "$unknown" dicts

## 0.10.0

### Minor Changes

- 36f7363: docs: better pypi description for the packages

## 0.9.0

### Minor Changes

- 15fc422: feat(client): fill missing required members on deserialization
- f8933b0: fix: don't send @default values the caller didn't set
- 2a6dc74: feat: add UnknownUnionMember and UnknownEvent for forward compatibility

## 0.8.0

### Minor Changes

- 742ae0b: feat: resolve credentials from credential_process profiles

## 0.7.0

### Minor Changes

- e18bb0f: feat: attach the HTTP response to all service errors
- 8ff4d5f: feat: add basic logging
- d635b50: feat: add support for retry quotas
- eee4b04: fix: retry well-known AWS throttling and transient error codes

## 0.6.0

### Minor Changes

- 66c56b4: fix: sign requests whose path contains an ARN or a literal "@"/"$"
- 3445285: chore: bump minimal zapros version to 0.21.0
- 5facfed: fix: reuse the client's handler for the default credentials chain

## 0.5.0

### Minor Changes

- 64d5d1a: fix: fail waiters on unmatched errors and add jitter to polling delay
- 3f69a13: feat add anonymous option to send unsigned requests

## 0.4.0

### Minor Changes

- f3c2061: fix: links in operation and type docs rendering as relative URLs because of escaped quotes in docstrings

## 0.3.0

### Minor Changes

- f6fe1c8: fix: 429, transient 5xx and responses not being retried unless the error is marked

## 0.2.0

### Minor Changes

- ea077db: regenerate services
