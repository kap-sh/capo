# aws-sdk-omics

## 0.23.0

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

## 0.22.0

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

## 0.21.0

### Minor Changes

- 2cdcea2: feat: sync smithy models for 22 services
- 508c071: fix: free the connection of a cancelled async request

  Cancelling an async request, with a timeout for example, could keep its connection slot taken. After 10 of those, every later request to the same host waited forever, most easily under trio. The clients now require `zapros` 0.30.0, which fixes this. Sync clients were not affected.

## 0.20.0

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

- b36334f: feat!: make required idempotency tokens optional keyword arguments

  Some operations model their idempotency token as required, so you had to make up a UUID and pass it as a positional argument on every call. The token is now an optional keyword argument everywhere: leave it out and the client sends a fresh UUID, pass it to choose your own. This applies to every operation with a required token in the packages listed here, including their `iter_*` and `wait_until_*` methods.

  ```python
  from capo_efs import AsyncEFSClient

  async with AsyncEFSClient(region="us-east-1") as efs:
      # before: the token was a required positional argument
      # await efs.create_file_system(str(uuid.uuid4()))

      # after: the client generates it
      await efs.create_file_system()

      # or pass your own, by keyword
      await efs.create_file_system(creation_token="backups-2026")
  ```

  Calls that pass the token positionally must switch to the keyword. Where other required arguments follow the token, they each move one position to the left, so a positional call can bind the token to the wrong parameter instead of raising: check those calls when upgrading.

## 0.19.0

### Minor Changes

- d544aa9: feat: sync smithy models for 53 services

## 0.18.0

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

## 0.17.0

### Minor Changes

- dffb6d6: feat: sync smithy models for 47 services
- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.

- 4dacd9c: fix: raise the modeled error when a JSON error response has an empty body

  Some services send an error with an empty body and the error code only in the `X-Amzn-Errortype` header. Such a response used to raise `UnknownServiceError` with no code; it now raises the matching modeled error, and is retried when the code is a throttling or transient one.

## 0.16.0

### Minor Changes

- fc20357: feat: send operations to the host prefix from their model

  Some operations live on their own host: the service model gives a prefix that goes in front of the endpoint host, such as `sync-` for Step Functions `StartSyncExecution` or the graph ID for Neptune Analytics queries. The clients ignored it and sent every operation to the base host. They now add the prefix.

  ```python
  from capo_sfn import AsyncSFNClient

  async with AsyncSFNClient(region="us-east-1") as sfn:
      # sent to sync-states.us-east-1.amazonaws.com
      await sfn.start_sync_execution("arn:aws:states:us-east-1:123456789012:stateMachine:orders")

      # other operations still go to states.us-east-1.amazonaws.com
      await sfn.list_state_machines()
  ```

  The base hosts of Deadline Cloud, HealthOmics and Location do not exist, so these operations failed to connect before this change. A value that becomes part of the host, like the Neptune Analytics graph ID or the S3 Object Lambda request route, must be 1 to 63 letters, digits or hyphens; anything else raises an error before a request is sent. The prefix is also added in front of a custom `endpoint`.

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

## 0.15.0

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

## 0.14.0

### Minor Changes

- 8799af5: feat: update amp, customer-profiles, omics and timestream-influxdb to their current API models

## 0.13.0

### Minor Changes

- 862d88b: feat: add adaptive retry mode
- 7daf543: feat: sync smithy models for 10 services

## 0.12.0

### Minor Changes

- f2b74de: feat: public union variant types (`<Union><Variant>Member`)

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
- fc67135: regenerate services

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

- 3f69a13: feat add anonymous option to send unsigned requests

## 0.4.0

### Minor Changes

- f3c2061: fix: links in operation and type docs rendering as relative URLs because of escaped quotes in docstrings

## 0.3.0

### Minor Changes

- f6fe1c8: fix: 429, transient 5xx and responses not being retried unless the error is marked

## 0.2.0

### Minor Changes

- d14a26b: update the smithy spec
