# aws-sdk-cloudfront

## 0.33.0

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

## 0.32.0

### Minor Changes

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

## 0.31.0

### Minor Changes

- 508c071: fix: free the connection of a cancelled async request

  Cancelling an async request, with a timeout for example, could keep its connection slot taken. After 10 of those, every later request to the same host waited forever, most easily under trio. The clients now require `zapros` 0.30.0, which fixes this. Sync clients were not affected.

## 0.30.0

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

## 0.29.0

### Minor Changes

- d544aa9: feat: sync smithy models for 53 services

## 0.28.0

### Minor Changes

- d8b4c25: fix: send no Content-Length on a GET, HEAD or DELETE request without a body

  Requests that carry no body, such as S3's `get_object`, `head_object` and `delete_object`, used to send `Content-Length: 0`. They now leave the header out, as HTTP recommends for methods that expect no body. A POST, PUT or PATCH request without a body still sends `Content-Length: 0`.

- 0843a98: fix: accept an empty response body where a JSON object is expected

  A service may answer with no body at all instead of `{}`. That raised a `JSONDecodeError`; it now reads as an empty response.

- 3177b2d: fix: leave an optional output document unset when the response body is empty

  Some operations return their whole response body as one optional field, such as Glacier's `get_vault_notifications` (`vault_notification_config`) and S3's `get_bucket_encryption` (`server_side_encryption_configuration`). An empty response body used to fail to parse and raise. The field is now left out of the response instead.

## 0.27.0

### Minor Changes

- 0d21bc3: fix: leave an optional binary response field unset when the response body is empty

  When an operation returns its data as the raw response body, such as `payload` from Lambda `invoke` or `content` from AppConfig `get_configuration`, an empty body used to come back as `b""`. The field is now left out of the response instead, as the protocol expects, so check for it with `in` or `.get()`.

  ```python
  from capo_lambda import AsyncLambdaClient

  async with AsyncLambdaClient(region="us-east-1") as lambda_:
      response = await lambda_.invoke("my-function", invocation_type="Event")
      print(response["status_code"])  # 202
      print(response.get("payload"))  # None, was b""
  ```

  Streaming bodies, such as S3 `get_object`, are unchanged: an empty one is still a body that reads as `b""`.

- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.

## 0.26.0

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

- 20fd084: feat: add the waiters that check the response

  Most waiters decide by a value in the response, such as a table status or an instance state, and those were missing: only 30 of the 438 waiters AWS defines were available. All of them now exist as `wait_until_*` methods, among them DynamoDB `wait_until_table_exists` and EC2 `wait_until_instance_running`.

  ```python
  from capo_dynamodb import AsyncDynamoDBClient

  async with AsyncDynamoDBClient(region="us-east-1") as dynamodb:
      response = await dynamodb.wait_until_table_exists("users", max_wait_time=300)
      response["table"]["table_status"]  # "ACTIVE"
  ```

  A waiter raises `WaiterFailedError` when the resource reaches a state it cannot recover from, and `WaiterTimeoutError` after `max_wait_time` seconds.

- f2c91af: fix: stop paginating when the service repeats the token

  Some operations signal the last page by returning the token the request sent instead of leaving it out. An `iter_*` method then repeated that request forever: CloudWatch Logs `iter_get_log_events` never returned once it reached the end of a log stream. Every paginator now stops at a page whose token equals the one it was requested with.

## 0.25.0

### Minor Changes

- 156417d: feat: sync smithy models for 96 services

  Brings 96 services up to the AWS API models of 1 December 2026, the re:Invent batch: 451 new operations in total. The ones most worth knowing about, most important first.

  **S3: a default storage class per bucket, and reading a single uploaded part.** Objects written without a storage class now take the bucket's default, so a bucket can send everything to Intelligent-Tiering without touching the writers. `get_part` downloads one part of a multipart upload, in progress or completed.

  ```python
  from capo_s3 import AsyncS3Client

  async with AsyncS3Client(region="us-east-1") as s3:
      await s3.put_bucket_default_storage_class("my-bucket", {"default_storage_class": "INTELLIGENT_TIERING"})

      async with s3.get_part("my-bucket", "big.bin", upload_id, 3) as part:
          part["multipart_upload_status"]  # "IN_PROGRESS" or "COMPLETED"
          async for chunk in part["body"]:
              ...
  ```

  **STS: scope down the credentials you already have.** `get_scoped_credentials` returns temporary credentials for the same identity with narrower permissions and, optionally, a shorter lifetime. No role to assume.

  ```python
  import json

  from capo_s3 import AsyncS3Client
  from capo_sts import AsyncSTSClient

  policy = {
      "Version": "2012-10-17",
      "Statement": [{"Effect": "Allow", "Action": "s3:GetObject", "Resource": "arn:aws:s3:::reports/*"}],
  }

  async with AsyncSTSClient(region="us-east-1") as sts:
      scoped = (await sts.get_scoped_credentials(policy=json.dumps(policy), duration_seconds=900))["credentials"]

  read_only = AsyncS3Client(
      region="us-east-1",
      credentials={
          "access_key": scoped["access_key_id"],
          "secret_key": scoped["secret_access_key"],
          "session_token": scoped["session_token"],
      },
  )
  ```

  STS also gains workload identities (`issue_workload_identity_context`, `get_certificate`, `get_trust_bundles`), and IAM the 30 operations that manage their providers and templates.

  **S3 Tables: stream rows straight into a table.** `put_rows` takes newline-delimited JSON or an Avro container file, up to 50 MiB and 500,000 rows per call. The payload checksum is added for you.

  ```python
  import json

  from capo_s3tables import AsyncS3TablesClient

  rows = [{"id": 1, "event": "signup"}, {"id": 2, "event": "login"}]

  async with AsyncS3TablesClient(region="us-east-1") as tables:
      response = await tables.put_rows(table_arn, "\n".join(json.dumps(row) for row in rows).encode(), "JSON")
      response["accepted_rows"]  # 2

      channel = await tables.get_channel(table_arn)
      channel["approximate_number_of_buffered_rows"]  # rows not yet committed to the table
  ```

  **Athena: query results as an Apache Arrow stream.** `get_query_result_stream` returns the raw result in Arrow IPC stream format, instead of pages of string rows.

  ```python
  from capo_athena import AsyncAthenaClient

  async with AsyncAthenaClient(region="us-east-1") as athena:
      async with athena.get_query_result_stream(query_execution_id) as result:
          async for chunk in result["body"]:  # feed to pyarrow.ipc.open_stream
              ...
  ```

  Athena moved from AWS JSON 1.1 to REST JSON on the wire. Method names, arguments and responses are unchanged.

  **Transcribe: a transcript in one call.** `transcribe_audio` takes a media file and returns the transcript in the response, with no job to start and no status to poll.

  ```python
  from capo_transcribe import AsyncTranscribeClient

  async with AsyncTranscribeClient(region="us-east-1") as transcribe:
      response = await transcribe.transcribe_audio({"MediaBytes": audio}, language="en")
      response["transcript_response"]["results"]["transcript"]  # "hello world"
  ```

  **EC2: fail over Multi-AZ EBS volumes.** `failover_volumes` promotes the standby replica of one volume, or of every Multi-AZ volume attached to an instance.

  ```python
  from capo_ec2 import AsyncEC2Client

  async with AsyncEC2Client(region="us-east-1") as ec2:
      response = await ec2.failover_volumes(volume_id="vol-0123456789abcdef0")
      response["volume_failovers"][0]["target_active_availability_zone"]  # "us-east-1b"
  ```

  EC2 also adds virtual edge network gateways, secondary network ACLs and the `gp3a` and `io2a` volume types.

  **Bedrock: projects.** A project is a workload boundary inside an account that inference requests are associated with, carrying its own data retention mode.

  ```python
  from capo_bedrock import AsyncBedrockClient

  async with AsyncBedrockClient(region="us-east-1") as bedrock:
      project = await bedrock.create_project("checkout-assistant", data_retention={"mode": "none"})
      project["status"]
  ```

  Also new: Agentic WorkSpaces (37 operations), SageMaker global inference gateways, model leaderboards and model monitor configs, FSx SnapMirror relationships and cluster peering, Textract blueprints and document insights, Polly custom voices, Route 53 hosted zone tiers and change history, `create_mount_session` for EFS and S3 Files, Cognito CIMD policies, MSK topic reassignment, Lake Formation `analyze_access`, AgentCore payment intents and WAF security events.

  Breaking, following the AWS models:

  - `capo-glue`: `put_asset_type` and `delete_asset_type` are removed, and 21 members of the asset, attachment, glossary and catalog export types are removed or renamed: `put_asset(asset_type_id=...)` is now `asset_type_identifier`, and `SearchResultItem.asset_name` is now `name`.
  - `capo-partnercentral-revenue-measurement`: revenue shares are keyed by `marketplace_revenue_share_identifier` and a `products` list instead of a single `product_id`; 33 members are removed and 23 new ones are required.

## 0.24.0

### Minor Changes

- 802a66a: chore: regenerate services, no API changes

## 0.23.0

### Minor Changes

- 862d88b: feat: add adaptive retry mode

## 0.22.0

### Minor Changes

- f2b74de: feat: public union variant types (`<Union><Variant>Member`)

## 0.21.0

### Minor Changes

- 741133f: feat!: represent unknown union variants and events as "$unknown" dicts

## 0.20.0

### Minor Changes

- 36f7363: docs: better pypi description for the packages

## 0.19.0

### Minor Changes

- 15fc422: feat(client): fill missing required members on deserialization
- 2a6dc74: feat: add UnknownUnionMember and UnknownEvent for forward compatibility

## 0.18.0

### Minor Changes

- 742ae0b: feat: resolve credentials from credential_process profiles
- fc67135: regenerate services

## 0.17.0

### Minor Changes

- e18bb0f: feat: attach the HTTP response to all service errors
- 8ff4d5f: feat: add basic logging
- d635b50: feat: add support for retry quotas
- eee4b04: fix: retry well-known AWS throttling and transient error codes

## 0.16.0

### Minor Changes

- 66c56b4: fix: sign requests whose path contains an ARN or a literal "@"/"$"
- 3445285: chore: bump minimal zapros version to 0.21.0
- 5facfed: fix: reuse the client's handler for the default credentials chain

## 0.15.0

### Minor Changes

- 3f69a13: feat add anonymous option to send unsigned requests

## 0.14.0

### Minor Changes

- f3c2061: fix: links in operation and type docs rendering as relative URLs because of escaped quotes in docstrings
- 5f29843: feat: add two more services, update smithy for 44 services

## 0.13.0

### Minor Changes

- f6fe1c8: fix: 429, transient 5xx and responses not being retried unless the error is marked

## 0.12.0

### Minor Changes

- d14a26b: update the smithy spec

## 0.11.0

### Minor Changes

- ee9fd83: fix(auth): honor aws.auth#unsignedPayload when signing
- 86ce12c: eventstream: include message CRC in total_length
- be3f0d5: fix: use STREAMING-AWS4-HMAC-SHA256-EVENTS for signing event stream requests

## 0.10.0

### Minor Changes

- 4ddb736: add Body helper back

## 0.9.0

### Minor Changes

- 50a001f: honor disableDoubleEncoding and sign all S3-family services as S3
- a330d6a: do not decompress streaming blob responses
- 74bb9ab: add Body, a replayable streaming request body that survives retries
- 0ff41e5: overlay endpoint authSchemes on the default sigv4 scheme

## 0.8.0

### Minor Changes

- aa2cb1f: cache signing key calculation

## 0.7.0

### Minor Changes

- ae570f9: resolve errors from status code when response has no body
- c397a47: get rid of some type ignores, improve typing

## 0.6.0

### Minor Changes

- 454ecc9: fix the memory leak

## 0.5.0

### Minor Changes

- 5d8c6ad: fix XML deserialization of namespace-prefixed @xmlName
- 70a7337: properly handle timezones

## 0.4.0

### Minor Changes

- 314162f: fix error handling

## 0.3.0

### Minor Changes

- 80d1393: regenerate services

## 0.2.0

### Minor Changes

- f64f8a4: fix streaming blob requests with static body
- 6f43445: load the client config from the providers chain
- ab1d012: expose interceptor related classes
- de1a15c: feat: add ecs and ec2 credential providers to the default chain
- 8e3f19a: list possible errors in the operation's docstring
- 1d8a08c: regenerate all the services
- d06898d: fix: import Never type from typing_extensions for older versions compat
- cb488d3: migrate from pyright to ty
- 283fe68: relax enum validation
- f8da526: change the waiter prefix to wait_until
- e666883: Move ensure_async_iterator to \_iter helper file
- 96aafd6: get rid of redundant imports

### Patch Changes

- a716c38: Regenerate SDK services
