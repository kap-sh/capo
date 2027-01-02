# aws-sdk-s3

## 0.42.0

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

- f0085dd: docs(s3): say which fields of a transfer checkpoint are meant to be read

  Treat an `UploadCheckpoint` or a `DownloadCheckpoint` as opaque: save it, load it and pass it back to resume. Only `request`, `upload_id`, `destination` and `temporary_file` are meant to be read, for example to abort an upload or to delete a partial download. The other fields are how a resume works, and can change in any release. Nothing about the checkpoints themselves changed.

## 0.41.0

### Minor Changes

- 03559ef: feat(s3): check downloads by default

  `get_object` now checks the object against the checksum S3 stored for it, and raises `ChecksumMismatch` if they differ. Before, it did so only with `checksum_mode="ENABLED"`. `get_part`, `get_object_annotation` and the parts that `TransferManager` downloads are checked the same way. The error comes when the body has been read to the end, so don't rely on streamed data before that.

  The output now also has the checksum S3 sent, such as `checksum_crc32`.

  Some downloads are still not checked, and don't raise anything:

  - Objects that only have a CRC64NVME checksum, which S3 adds when an upload comes without one. Python is slow at it, about 20 MB/s. The same goes for CRC32C, unless you install `capo-s3[crc32c]`. Pass `checksum_mode="ENABLED"` to check them anyway.
  - Byte ranges, and whole objects that were uploaded in parts with a checksum per part. S3 has no checksum of exactly those bytes.

  To check only the calls that ask for it, as before, use the new setting on the client, or for one call in `config_overrides`:

  ```python
  from capo_s3 import S3Client

  s3 = S3Client(region="us-east-1", response_checksum_validation="when_required")
  ```

  The environment variable `AWS_RESPONSE_CHECKSUM_VALIDATION` and `response_checksum_validation` in your AWS profile work too, as in the other AWS SDKs.

- 0d0a4e4: feat(s3): ask S3 which parts it has when an upload resumes

  `resume_upload` and `resume_upload_iter` now ask S3 which parts it already has, as the Java SDK does. Before, they went by the checkpoint alone, so any part sent after you last saved it was sent again. You don't need to change your code, and checkpoints you have already saved still work.

  This needs the `s3:ListMultipartUploadParts` permission. Without it, or if S3 can't list the parts for another reason, the upload resumes from the checkpoint alone, as before.

  Some S3-compatible stores, such as RustFS, don't list the checksums of the parts. There, an upload with a `checksum_algorithm` still sends the parts again that are missing from the checkpoint.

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

## 0.40.0

### Minor Changes

- 508c071: feat(s3): transfer the parts and files of `TransferManager` in parallel

  Uploads, copies, downloads to a file and directory transfers now run up to 10 S3 requests at once by default, instead of one after another. `max_concurrency` changes that number. It covers all transfers of one manager together, and 1 moves one part at a time, as before. The other settings now have defaults too, so `AsyncTransferManager(s3)` is enough.

  `download_iter` still gives the chunks in order when you iterate it. Enter it with `async with` to fetch the parts in parallel. The chunks then come in any order, and `event.offset` says where each belongs.

  ```python
  from capo_s3 import AsyncS3Client, AsyncTransferManager

  async with AsyncS3Client(region="us-east-1") as s3, AsyncTransferManager(s3) as manager:
      await manager.upload("video.mp4", "my-bucket", "video.mp4")
      await manager.download("my-bucket", "video.mp4", "copy.mp4")

      with open("chunks.mp4", "wb") as f:
          async with manager.download_iter("my-bucket", "video.mp4") as events:
              async for event in events:
                  f.seek(event.offset)
                  f.write(event.data)
  ```

  Don't use the same client inside the loop over an entered `download_iter`, through a manager or directly: the parts may hold all its connections, and the call could wait forever. A download from `download_directory_iter` still fetches one part at a time, in order, unless you pass `max_concurrency` in `transfer_config_overrides`. Above 1 its loop has the same rule.

  A client opens at most 10 connections to a host by default, so `max_concurrency` above 10 also needs a client that allows more: `AsyncS3Client(http_handler=AsyncStdNetworkHandler(http1={"max_connections_per_host": 36}))`, with the handler from `zapros`.

  Both managers are now context managers. Use them as one, or call the new `aclose()` or `close()` when you are done: the sync `TransferManager` keeps threads now, and that ends them.

  The progress events of an upload or a copy now come in the order the parts finish. An upload holds up to `max_concurrency` parts in memory. By default an object is downloaded in the parts it was uploaded in, so one uploaded in a single request is still downloaded in one. Set `multipart_download_type="range"` to split it.

  A `DownloadCheckpoint` saved by 0.39.0 can still be resumed. New ones no longer have `prefix_crc32`, `file_device` and `file_modified_ns`: a resume checks only that the partial file is the same file and has not become shorter.

  `upload_directory` now also reports files that a `transform` gives the same key: only the first is uploaded, the others are in the returned failures.

- 508c071: fix: free the connection of a cancelled async request

  Cancelling an async request, with a timeout for example, could keep its connection slot taken. After 10 of those, every later request to the same host waited forever, most easily under trio. The clients now require `zapros` 0.30.0, which fixes this. Sync clients were not affected.

## 0.39.0

### Minor Changes

- 65745d7: feat(s3): upload and download whole directories with `TransferManager`

  `upload_directory` sends every file under a local folder to keys under a prefix, and `download_directory` writes every object under a prefix into a folder. As in the Java SDK's transfer manager, a file that fails does not stop the others, and each method returns the failures. `transform` changes the arguments a file or object is transferred with, and `download_directory` also takes `filter`, which picks the objects.

  ```python
  from capo_s3 import AsyncS3Client, AsyncTransferManager

  async with AsyncS3Client(region="us-east-1") as s3:
      manager = AsyncTransferManager(
          s3,
          target_part_size_bytes=8 * 1024 * 1024,
          multipart_upload_threshold_bytes=16 * 1024 * 1024,
          multipart_download_type="part",
      )
      failed = await manager.upload_directory("photos", "my-bucket", prefix="backup")
      for failure in failed:
          print(failure.request["source"], failure.error)

      await manager.download_directory("my-bucket", "restored", prefix="backup/")

      # Or run each file yourself, with its own progress events
      async for upload in manager.upload_directory_iter("photos", "my-bucket"):
          async with upload:
              async for event in upload:
                  print(upload.request["key"], event.transferred_bytes, event.total_bytes)
  ```

  Files go one after another. Symbolic links are skipped unless `follow_symbolic_links=True`, keys ending in `/` are taken for folders and not downloaded, and a key that would land outside the destination folder fails. A download that fails leaves no file behind. With a `delimiter` other than `/`, two files can end up with the same key: only the first is uploaded, and the others are returned as failed. `Upload` now carries the arguments it was made with as `request`.

- 9463a54: feat!: require Python 3.11, drop Python 3.10

  Python 3.10 reached its end of life in October 2026, so every package now declares `requires-python = ">=3.11"`. On Python 3.10, `pip` and `uv` keep resolving to the last release that supported it; upgrade to Python 3.11 or newer to get this release and the ones after it.

- 08db8b6: feat(s3): resume a failed or interrupted transfer from a checkpoint

  A large upload or download that fails partway no longer has to start over. Pass an empty `UploadCheckpoint` or `DownloadCheckpoint` as `checkpoint` to `upload`, `upload_iter`, `download` or `download_iter`. The checkpoint records the transfer's arguments and each part as it is done. `resume_upload` and `resume_download` then finish the transfer from the checkpoint alone, sending or fetching only the missing parts, and `resume_upload_iter` and `resume_download_iter` do the same with progress. The checkpoint holds plain values, so it can be saved as JSON and resumed by another process.

  ```python
  import json

  from capo_s3 import AsyncS3Client, AsyncTransferManager, UploadCheckpoint

  async with AsyncS3Client(region="us-east-1") as s3:
      manager = AsyncTransferManager(
          s3,
          target_part_size_bytes=8 * 1024 * 1024,
          multipart_upload_threshold_bytes=16 * 1024 * 1024,
          multipart_download_type="part",
      )

      checkpoint: UploadCheckpoint = {}
      try:
          await manager.upload("video.mp4", "my-bucket", "video.mp4", content_type="video/mp4", checkpoint=checkpoint)
      except Exception:
          with open("upload.json", "w") as f:
              json.dump(checkpoint, f)
          raise

      # later, maybe in another process: only the missing parts go up. A resume
      # records into the checkpoint too, so save it again if this one fails
      with open("upload.json") as f:
          checkpoint = json.load(f)
      await manager.resume_upload(checkpoint)
  ```

  With a checkpoint, an upload that fails or is left early keeps its multipart upload open instead of aborting it. S3 keeps, and bills for, its parts until `resume_upload` completes it or the client's `abort_multipart_upload` gives up the checkpoint's `upload_id`. A bucket lifecycle rule that aborts incomplete multipart uploads catches the ones a crash leaves behind. Without a checkpoint, a failed upload is still aborted as before. The SSE-C key is never saved, so pass `sse_customer_key` to the resume again, along with any `config_overrides`. An upload whose source file changed since starts over with its saved arguments. With a checkpoint, a download that fails keeps what arrived in a hidden file next to the destination, until `resume_download` finishes it. The checkpoint names that file as `temporary_file`. A download's requests are pinned to the object's ETag, so if the object changed in between S3 refuses them with `PreconditionFailed`: delete `temporary_file`, then start over with an empty checkpoint. A checkpoint is emptied once its transfer completes.

- e6d1408: feat(s3): copy objects of any size with `TransferManager.copy`

  `copy_object` stops at 5 GiB. `TransferManager.copy` copies an object inside S3 at any size: below `multipart_upload_threshold_bytes` it sends one `copy_object`, above it a multipart upload whose parts are copied with `upload_part_copy`. It takes the same keywords as `copy_object`. `copy_iter` gives the same copy as a context manager you iterate for progress, as `upload_iter` does for uploads.

  ```python
  from capo_s3 import AsyncS3Client, AsyncTransferManager

  async with AsyncS3Client(region="us-east-1") as s3:
      manager = AsyncTransferManager(
          s3,
          target_part_size_bytes=8 * 1024 * 1024,
          multipart_upload_threshold_bytes=16 * 1024 * 1024,
          multipart_download_type="part",
      )

      await manager.copy("my-bucket", "video.mp4", "other-bucket", "video.mp4")

      async with manager.copy_iter("my-bucket", "video.mp4", "other-bucket", "video.mp4") as copy:
          async for event in copy:
              print(f"{event.transferred_bytes} of {event.total_bytes} bytes copied")
  ```

  A copy in parts keeps the source's content type, other content headers and metadata, unless you pass `metadata_directive="REPLACE"`, and its tags, unless you pass `tagging_directive="REPLACE"`, so it needs `s3:GetObjectTagging` on the source. Every part is pinned to the source's ETag, so the copy fails rather than mixing two versions if the source changes partway, and a failed or abandoned copy aborts its multipart upload. An object that fits in one part is copied with a single `copy_object` whatever the threshold. Parts are copied one after another, and the source must be in the client's region.

- efc44cf: fix(s3): harden TransferManager against failures, cancellation and changed files

  A transfer that failed, was cancelled, or raced with a change to its file could leave broken data behind: a half-written destination file, an object made of two versions of a file, or a multipart upload nobody aborted. `download` now writes to a hidden file next to the destination and moves it into place once the whole object has arrived, an upload whose file changes while it is sent fails with the new `SourceFileChangedError`, and a cancelled async upload aborts its multipart upload.

  ```python
  from capo_s3 import AsyncS3Client, AsyncTransferManager
  from capo_s3.errors import SourceFileChangedError

  async with AsyncS3Client(region="us-east-1") as s3:
      manager = AsyncTransferManager(
          s3,
          target_part_size_bytes=8 * 1024 * 1024,
          multipart_upload_threshold_bytes=16 * 1024 * 1024,
          multipart_download_type="part",
      )

      try:
          await manager.upload("video.mp4", "my-bucket", "video.mp4")
      except SourceFileChangedError:
          ...  # video.mp4 changed while it was being sent, and nothing was stored

      # copy.mp4 is replaced once the whole object has arrived. If the download
      # fails, the file is as it was before, or still missing
      await manager.download("my-bucket", "video.mp4", "copy.mp4")
  ```

  Uploads raise `target_part_size_bytes` to S3's minimum of 5 MiB, and to what keeps a file within 10,000 parts. An empty file always goes up in one `put_object`, and a file over 5 GiB always in parts. An empty object now downloads in `"range"` mode too, where S3 answered `InvalidRange` before. A failed abort no longer replaces the error that failed the upload. `SourceFileChangedError` is a `TransferError`, the base of the errors the transfer manager raises itself; both are in `capo_s3.errors`. A destination that is not a regular file, such as `/dev/stdout`, is still written to directly.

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

- e36fc20: feat(s3): presign `ListObjectVersions`

  `presigned_list_object_versions` returns a URL that lists the versions of the objects in a bucket, usable without AWS credentials. It takes the same arguments as `list_object_versions`, plus `expire_in`, the number of seconds the URL stays valid (3600 by default).

  ```python
  from capo_s3 import AsyncS3Client

  async with AsyncS3Client(region="us-east-1") as s3:
      url = await s3.presigned_list_object_versions("my-bucket", prefix="logs/", expire_in=900)
      # https://my-bucket.s3.us-east-1.amazonaws.com/?...&prefix=logs%2F&versions=&X-Amz-Signature=...
  ```

  A GET to the URL returns the XML that S3 sends, not a parsed response. `request_payer`, `expected_bucket_owner` and `optional_object_attributes` are signed as headers, so whoever uses the URL has to send the same headers with it.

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
