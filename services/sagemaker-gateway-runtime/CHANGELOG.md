# aws-sdk-sagemaker-gateway-runtime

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
