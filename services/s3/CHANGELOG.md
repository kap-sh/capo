# aws-sdk-s3

## 0.38.0

### Minor Changes

- 5c27351: feat(s3): send a CRC32 checksum with every upload by default

  Uploads used to carry a checksum only when you passed `checksum_algorithm`. Now `put_object`, `upload_part`, `put_object_annotation`, `restore_object`, `put_bucket_abac` and `put_bucket_accelerate_configuration` send a CRC32 when you choose nothing, as boto3 does. S3 checks the upload against it, and for `put_object` stores it with the object, so a later download can be validated quickly.

  ```python
  from capo_s3 import AsyncS3Client

  async with AsyncS3Client() as s3:
      out = await s3.put_object("my-bucket", "hello.txt", body=b"Hello, World!")
      out.get("checksum_crc32")  # "7ErD0A=="
  ```

  A streamed body now goes out in `aws-chunked` encoding with the checksum at the end, so an S3-compatible server has to support trailing checksums to accept one. Chunks smaller than 8 KiB are joined before they are sent: S3 used to reject a streamed upload with a checksum when the stream yielded smaller ones.

- d544aa9: feat: sync smithy models for 53 services

## 0.37.0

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

- e843500: refactor: add Content-MD5 support to the shared checksum module

## 0.36.0

### Minor Changes

- de350fd: fix: let a header argument win over a header map that sets the same header

  When an operation takes both a map of prefixed headers and a named header argument, the named argument now decides the value if both set the same header, as the protocol requires. In S3 and DataExchange the two never overlap, so the requests they send are unchanged.

- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.

## 0.35.0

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

- f2c91af: fix: stop paginating when the service repeats the token

  Some operations signal the last page by returning the token the request sent instead of leaving it out. An `iter_*` method then repeated that request forever: CloudWatch Logs `iter_get_log_events` never returned once it reached the end of a log stream. Every paginator now stops at a page whose token equals the one it was requested with.

## 0.34.0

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

## 0.33.0

### Minor Changes

- 5a3e5cb: feat: sign requests with SigV4A

  Some AWS endpoints are signed with Signature Version 4A, where one signature is valid in several regions: S3 Multi-Region Access Points, EventBridge global endpoints, SES multi-region endpoints, CloudFront KeyValueStore, and the Sustainability and Partner Central APIs. Calls to them used to fail before anything was sent, with "Endpoint requires an unsupported auth scheme: sigv4a" or `NotImplementedError`. The client now signs them with SigV4A on its own, with the same credentials it uses everywhere else.

  ```python
  from capo_s3 import AsyncS3Client

  MRAP = "arn:aws:s3::123456789012:accesspoint/mfzwi23gnjvgw.mrap"

  async with AsyncS3Client(region="us-east-1") as s3:
      # A Multi-Region Access Point takes the place of the bucket name
      await s3.put_object(MRAP, "report.csv", body=b"id,total\n1,42\n")
  ```

  Nothing new has to be installed: the signature is computed in pure Python, and the `cryptography` package is used instead when it is installed.

## 0.32.0

### Minor Changes

- 685d0f9: feat: sync smithy models for 106 services

## 0.31.0

### Minor Changes

- 862d88b: feat: add adaptive retry mode

## 0.30.0

### Minor Changes

- f2b74de: feat: public union variant types (`<Union><Variant>Member`)

## 0.29.0

### Minor Changes

- 741133f: feat!: represent unknown union variants and events as "$unknown" dicts

## 0.28.0

### Minor Changes

- 36f7363: docs: better pypi description for the packages

## 0.27.0

### Minor Changes

- 15fc422: feat(client): fill missing required members on deserialization
- f8933b0: fix: don't send @default values the caller didn't set
- 2a6dc74: feat: add UnknownUnionMember and UnknownEvent for forward compatibility

## 0.26.0

### Minor Changes

- 742ae0b: feat: resolve credentials from credential_process profiles

## 0.25.0

### Minor Changes

- e18bb0f: feat: attach the HTTP response to all service errors
- 8ff4d5f: feat: add basic logging
- d635b50: feat: add support for retry quotas
- eee4b04: fix: retry well-known AWS throttling and transient error codes

## 0.24.0

### Minor Changes

- 66c56b4: fix: sign requests whose path contains an ARN or a literal "@"/"$"
- 3445285: chore: bump minimal zapros version to 0.21.0
- 5facfed: fix: reuse the client's handler for the default credentials chain

## 0.23.0

### Minor Changes

- 9609bdd: feat: add support for presign_post

## 0.22.0

### Minor Changes

- 64d5d1a: fix: fail waiters on unmatched errors and add jitter to polling delay
- 3f69a13: feat add anonymous option to send unsigned requests

## 0.21.0

### Minor Changes

- 06bc1c4: feat(s3): add support for TransferManager

## 0.20.0

### Minor Changes

- f3c2061: fix: links in operation and type docs rendering as relative URLs because of escaped quotes in docstrings
- 5f29843: feat: add two more services, update smithy for 44 services

## 0.19.0

### Minor Changes

- f6fe1c8: fix: 429, transient 5xx and responses not being retried unless the error is marked

## 0.18.0

### Minor Changes

- d14a26b: update the smithy spec

## 0.17.0

### Minor Changes

- ee9fd83: fix(auth): honor aws.auth#unsignedPayload when signing
- 86ce12c: eventstream: include message CRC in total_length
- be3f0d5: fix: use STREAMING-AWS4-HMAC-SHA256-EVENTS for signing event stream requests
- 30428e8: fix(eventstream): dispatch modelled errors on :exception-type
- d8d1219: feat(eventstream): full event headers and implicit payloads

## 0.16.0

### Minor Changes

- 4ddb736: add Body helper back

## 0.15.0

### Minor Changes

- 0f1b0c8: detect errors in 200 responses of CopyObject, UploadPartCopy and CompleteMultipartUpload
- 50a001f: honor disableDoubleEncoding and sign all S3-family services as S3
- a330d6a: do not decompress streaming blob responses
- 6f6c8ee: add iter_list_objects_v2
- 2e3d7fb: declare xmlns:xsi on Grantee so ACL/logging/restore bodies are well-formed XML
- 74bb9ab: add Body, a replayable streaming request body that survives retries
- 0b4bd53: set the trailing chunk with the checksum for streaming requests
- 0ff41e5: overlay endpoint authSchemes on the default sigv4 scheme
- 7ea0e66: more robust pagination termination

### Patch Changes

- 3b57055: fix: respect `aws.customizations#s3UnwrappedXmlOutput` so `get_bucket_location` returns `location_constraint` instead of `{}`

## 0.14.0

### Minor Changes

- aa2cb1f: cache signing key calculation

## 0.13.0

### Minor Changes

- 65c88ab: raise typed NotFound for S3 HeadObject/HeadBucket empty-body 404s
- 4849b09: respect smithy checksum trait

## 0.12.0

### Minor Changes

- ae570f9: resolve errors from status code when response has no body
- c397a47: get rid of some type ignores, improve typing

## 0.11.0

### Minor Changes

- 454ecc9: fix the memory leak

## 0.10.0

### Minor Changes

- 5d8c6ad: fix XML deserialization of namespace-prefixed @xmlName
- 70a7337: properly handle timezones

## 0.9.0

### Minor Changes

- efc5cc0: regenerate with new smithy files
- cef709a: respect idempotency token trait

## 0.8.0

### Minor Changes

- 314162f: fix error handling

## 0.7.0

### Minor Changes

- 80d1393: regenerate services
- 2784007: add IAM Identity Center (SSO), assume-role and web-identity support to the default credentials chain

## 0.6.0

### Minor Changes

- f64f8a4: fix streaming blob requests with static body
- 6f43445: load the client config from the providers chain
- ab1d012: expose interceptor related classes
- de1a15c: feat: add ecs and ec2 credential providers to the default chain
- 8e3f19a: list possible errors in the operation's docstring
- 1d8a08c: regenerate all the services
- 02d9689: regenerate all the services
- d06898d: fix: import Never type from typing_extensions for older versions compat
- cb488d3: migrate from pyright to ty
- 283fe68: relax enum validation
- f8da526: change the waiter prefix to wait_until
- e666883: Move ensure_async_iterator to \_iter helper file
- 96aafd6: get rid of redundant imports

### Patch Changes

- a716c38: Regenerate SDK services
