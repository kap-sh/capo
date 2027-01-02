# aws-sdk-credentialbroker-control

## 0.8.0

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

## 0.7.0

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

## 0.6.0

### Minor Changes

- 508c071: fix: free the connection of a cancelled async request

  Cancelling an async request, with a timeout for example, could keep its connection slot taken. After 10 of those, every later request to the same host waited forever, most easily under trio. The clients now require `zapros` 0.30.0, which fixes this. Sync clients were not affected.

## 0.5.0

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

## 0.4.0

### Minor Changes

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

## 0.3.0

### Minor Changes

- 3f4e2f2: fix: keep web identity credentials working with the latest capo-sts

  STS no longer requires `RoleSessionName` on `AssumeRoleWithWebIdentity`, so in the latest capo-sts `role_session_name` became a keyword-only argument. The web identity credentials provider (`AWS_WEB_IDENTITY_TOKEN_FILE`, EKS IRSA) passed it positionally and would have failed with a `TypeError` once that capo-sts was installed. Every client now makes its internal STS, SSO and SSO OIDC calls, paginator and waiter calls, and S3 transfer manager calls with keyword arguments, so they work with both the earlier and the latest versions of those packages.

- 4dacd9c: fix: raise the modeled error when a JSON error response has an empty body

  Some services send an error with an empty body and the error code only in the `X-Amzn-Errortype` header. Such a response used to raise `UnknownServiceError` with no code; it now raises the matching modeled error, and is retried when the code is a throttling or transient one.

## 0.2.0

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

## 0.1.0

### Minor Changes

- 26e9f6f: feat: add 14 new services

  Fourteen AWS services announced around re:Invent 2026 get their own package, each with the same typed sync and async clients as the rest. Four of them, most notable first.

  **`capo-sagemaker-gateway-runtime`: OpenAI-compatible inference through a global gateway.** A Global Inference Gateway routes each request to the inference gateway that serves the model named in the body. The body is an ordinary OpenAI chat completion request, sent and returned as bytes.

  ```python
  import json

  from capo_sagemaker_gateway_runtime import AsyncSageMakerGatewayRuntimeClient

  request = {"model": "my-llm", "messages": [{"role": "user", "content": "Say hi"}]}

  async with AsyncSageMakerGatewayRuntimeClient(region="us-east-1") as gateway:
      response = await gateway.invoke_global_inference_gateway(
          gateway_id, "application/json", json.dumps(request).encode()
      )
      json.loads(response["body"])["choices"][0]["message"]["content"]  # "Hi!"
  ```

  `invoke_global_inference_gateway_with_response_stream` streams the same reply as events.

  **`capo-credentialbroker`: credentials for the non-AWS APIs your workload calls.** The broker holds the client secret, talks to the third party's authorization server and hands back a token, so the workload only ever presents its IAM credentials.

  ```python
  from capo_credentialbroker import AsyncCredentialBrokerClient

  async with AsyncCredentialBrokerClient(region="us-east-1") as broker:
      token = await broker.get_o_auth_token(provider_arn, "CLIENT_CREDENTIALS", scopes=["repo"])
      token["access_token"], token["expires_at"]
  ```

  `get_api_key` does the same for an API key kept in Secrets Manager, and `start_o_auth_session` begins a consent flow when an end user has to approve. Providers are managed with `capo-credentialbroker-control`.

  **`capo-context`: business context for AI agents.** An agent context maps your data where it already lives: what your terms mean, how your numbers are calculated and which rules apply. `agentic_retrieve` answers a question against it and returns the context it used.

  ```python
  from capo_context import AsyncContextClient

  async with AsyncContextClient(region="us-east-1") as context:
      response = await context.agentic_retrieve(
          agent_context_id, [{"role": "USER", "content": "How do we calculate net revenue?"}]
      )
      response["answer"]
      for item in response["retrieved_context"]:
          item["entity_type"], item.get("summary")
  ```

  **`capo-appmonetization`: billing and entitlements for apps you build on AWS.** Define plans and usage metrics, check whether a user may do something, and record the usage when they do.

  ```python
  from datetime import datetime, timezone

  from capo_appmonetization import AsyncAppMonetizationClient

  async with AsyncAppMonetizationClient(region="us-east-1") as monetization:
      check = await monetization.get_entitlement_decision(app_id, user_id, "image.generated", "live", "1")

      if check["decision"] == "ALLOW":
          await monetization.put_event(app_id, user_id, "image.generated", "1", datetime.now(timezone.utc), "live")
  ```

  The other ten:

  - `capo-amplifygen3`: AWS Amplify Gen 3 apps, environments, deployments and custom domains.
  - `capo-assurance`: AWS Assurance, compliance assessments against framework controls, with evidence and remediation tasks.
  - `capo-apiportal`: API Portal, which discovers the APIs in your accounts and publishes their documentation to developer portals.
  - `capo-elb-proxy`: Elastic Load Balancing for Envoy, a managed Envoy proxy that runs your Envoy configuration.
  - `capo-backup-external`: AWS Backup External, the appliances and resource providers behind local backup vaults.
  - `capo-cloudextensions`: AWS Cloud Extensions, WebAssembly extensions that AWS services publish and you run on your hosts.
  - `capo-appconfigcloudextension`: AppConfig Cloud Extension, which serves configurations and feature flags from a local cache on your host (`http://localhost:5333/appconfig` by default).
  - `capo-credentialbroker-control`: creates and configures CredentialBroker credential providers.
  - `capo-payments`: AWS Payments, the payment instruments you pay AWS with and receive money on.
  - `capo-agent-discovery`: Agent Discovery, a search over public records of AI agents, tools and skills.
