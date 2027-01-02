"""Generated from Smithy shape ``com.amazonaws.sagemakerjobruntime#AgenticRFTRuntimeService``."""

import uuid
import warnings
from collections.abc import Generator
from contextlib import contextmanager
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import BaseHandler, Client

import capo_sagemakerjobruntime._auth._signers
import capo_sagemakerjobruntime._auth._sigv4
from capo_sagemakerjobruntime._auth._identity import Credentials
from capo_sagemakerjobruntime._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_sagemakerjobruntime._auth._zapros_handler import AuthMiddleware
from capo_sagemakerjobruntime._services._aws_config import aws_config
from capo_sagemakerjobruntime._services._pipeline import (
    Interceptor,
    OperationLogging,
    OperationOptions,
    OperationRequest,
    OperationResponse,
    ThreadSafeRateLimiter,
    ThreadSafeRetryQuota,
    execute_pipeline,
    log_operation,
    rate_limit,
    retry,
)

if TYPE_CHECKING:
    import capo_sagemakerjobruntime.types.complete_rollout_request
    import capo_sagemakerjobruntime.types.complete_rollout_response
    import capo_sagemakerjobruntime.types.completion_status
    import capo_sagemakerjobruntime.types.double_list
    import capo_sagemakerjobruntime.types.inference_request_body
    import capo_sagemakerjobruntime.types.job_arn
    import capo_sagemakerjobruntime.types.sample_request
    import capo_sagemakerjobruntime.types.sample_response
    import capo_sagemakerjobruntime.types.sample_with_response_stream_request
    import capo_sagemakerjobruntime.types.sample_with_response_stream_response
    import capo_sagemakerjobruntime.types.trajectory_id
    import capo_sagemakerjobruntime.types.update_reward_request
    import capo_sagemakerjobruntime.types.update_reward_response


class SagemakerJobRuntimeClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[Interceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class SagemakerJobRuntimeClient:
    """A client for the ``SagemakerJobRuntime`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        region: The value of the ``AWS::Region`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: BaseHandler | None = None,
        operation_interceptors: Iterable[Interceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        region: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = Client(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = ThreadSafeRetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = ThreadSafeRateLimiter()
        if credentials is not None and credentials_provider is not None:
            warnings.warn(
                "Both credentials and credentials_provider given; provider takes precedence"
            )
        resolved_credentials_provider: IdentityProvider[Credentials] | None = (
            credentials_provider
        )
        if resolved_credentials_provider is None and credentials is not None:
            resolved_credentials_provider = StaticAwsCredentialsProvider(credentials)
        if resolved_credentials_provider is None and credentials is None:
            resolved_credentials_provider = default_aws_credentials_chain(
                Client(raw_handler), region=region
            )
        self._config = SagemakerJobRuntimeClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[SagemakerJobRuntimeClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[Interceptor[Any, Any]], OperationOptions]:
        overrides: SagemakerJobRuntimeClientConfig = config_overrides or {}
        interceptors_: list[Interceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(log_operation(operation_logging))
        interceptors_.append(retry())
        interceptors_.append(rate_limit())
        options_: OperationOptions = OperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    def complete_rollout(
        self,
        *,
        job_arn: "capo_sagemakerjobruntime.types.job_arn.JobArn",
        trajectory_id: "capo_sagemakerjobruntime.types.trajectory_id.TrajectoryId",
        config_overrides: Optional[SagemakerJobRuntimeClientConfig] = None,
        status: Optional[
            "capo_sagemakerjobruntime.types.completion_status.CompletionStatus"
        ] = None,
        client_token: Optional[str] = None,
    ) -> "capo_sagemakerjobruntime.types.complete_rollout_response.CompleteRolloutResponse":
        """Marks a rollout as complete, indicating that no further turns will be appended to the trajectory. After calling this operation, the trajectory is sealed and eligible for reward submission via the UpdateReward operation.

        Args:
            job_arn (str): The job ARN.
            trajectory_id (str): The trajectory ID to mark as complete.
            status (capo_sagemakerjobruntime.types.completion_status.CompletionStatus, optional): The target status for the trajectory. Defaults to READY if not specified. Set to FAILED if the rollout encountered an error and the trajectory should not be used for processing.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.

        Raises:
            capo_sagemakerjobruntime.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_sagemakerjobruntime.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_sagemakerjobruntime.errors.internal_service_error.InternalServiceError: An internal service error occurred. Retry the request.
            capo_sagemakerjobruntime.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_sagemakerjobruntime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You have exceeded a service quota.
            capo_sagemakerjobruntime.errors.throttling_exception.ThrottlingException: The request was throttled. Retry the request after a brief wait.
            capo_sagemakerjobruntime.errors.validation_exception.ValidationException: The request is not valid. Check the request syntax and parameters
            capo_sagemakerjobruntime.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CompleteRollout
            Marks a rollout as complete so the trajectory is sealed and eligible for reward submission.

            >>> client.complete_rollout(job_arn='arn:aws:sagemaker:us-east-1:123456789012:job/AgentRFT/my-training-job', trajectory_id='trajectory-001', status='ready')
        """

        def _handler(
            req: "OperationRequest[capo_sagemakerjobruntime.types.complete_rollout_request.CompleteRolloutRequest]",
        ) -> OperationResponse[
            "capo_sagemakerjobruntime.types.complete_rollout_response.CompleteRolloutResponse"
        ]:
            import capo_sagemakerjobruntime._operations.agentic_rft_runtime_service.complete_rollout

            output, http_response = (
                capo_sagemakerjobruntime._operations.agentic_rft_runtime_service.complete_rollout.complete_rollout(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CompleteRollout")
        )
        input_: capo_sagemakerjobruntime.types.complete_rollout_request.CompleteRolloutRequest = {
            "job_arn": job_arn,
            "trajectory_id": trajectory_id,
        }
        if status is not None:
            input_["status"] = status
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def sample(
        self,
        *,
        job_arn: "capo_sagemakerjobruntime.types.job_arn.JobArn",
        trajectory_id: "capo_sagemakerjobruntime.types.trajectory_id.TrajectoryId",
        body: "capo_sagemakerjobruntime.types.inference_request_body.InferenceRequestBody",
        config_overrides: Optional[SagemakerJobRuntimeClientConfig] = None,
    ) -> "capo_sagemakerjobruntime.types.sample_response.SampleResponse":
        """Sends an inference request to the model during a job execution. The request and response bodies are forwarded to and from the model without modification. Each turn (prompt and response) is captured for later use.

        Args:
            job_arn (str): The job ARN that identifies which model session to route the inference request to.
            trajectory_id (str): The trajectory ID for grouping turns into a single rollout. Each turn (prompt and response) is captured for later use.
            body (bytes): The raw inference request body in OpenAI-compatible JSON format.

        Raises:
            capo_sagemakerjobruntime.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_sagemakerjobruntime.errors.internal_service_error.InternalServiceError: An internal service error occurred. Retry the request.
            capo_sagemakerjobruntime.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_sagemakerjobruntime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You have exceeded a service quota.
            capo_sagemakerjobruntime.errors.throttling_exception.ThrottlingException: The request was throttled. Retry the request after a brief wait.
            capo_sagemakerjobruntime.errors.validation_exception.ValidationException: The request is not valid. Check the request syntax and parameters
            capo_sagemakerjobruntime.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke Sample
            Sends an inference request to the model and receives the response.

            >>> client.sample(job_arn='arn:aws:sagemaker:us-east-1:123456789012:job/AgentRFT/my-training-job', trajectory_id='trajectory-001', body='eyJtb2RlbCI6Im15LW1vZGVsIiwibWVzc2FnZXMiOlt7InJvbGUiOiJ1c2VyIiwiY29udGVudCI6IkhlbGxvIn1dfQ==')
        """

        def _handler(
            req: "OperationRequest[capo_sagemakerjobruntime.types.sample_request.SampleRequest]",
        ) -> OperationResponse[
            "capo_sagemakerjobruntime.types.sample_response.SampleResponse"
        ]:
            import capo_sagemakerjobruntime._operations.agentic_rft_runtime_service.sample

            output, http_response = (
                capo_sagemakerjobruntime._operations.agentic_rft_runtime_service.sample.sample(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sagemakerjobruntime.types.sample_request.SampleRequest",
        ) -> dict[str, Any]:
            import capo_sagemakerjobruntime.types.sample_request

            return capo_sagemakerjobruntime.types.sample_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_sagemakerjobruntime.types.sample_response.SampleResponse",
        ) -> dict[str, Any]:
            import capo_sagemakerjobruntime.types.sample_response

            return capo_sagemakerjobruntime.types.sample_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "Sample", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_sagemakerjobruntime.types.sample_request.SampleRequest = {
            "job_arn": job_arn,
            "trajectory_id": trajectory_id,
            "body": body,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    @contextmanager
    def sample_with_response_stream(
        self,
        *,
        job_arn: "capo_sagemakerjobruntime.types.job_arn.JobArn",
        trajectory_id: "capo_sagemakerjobruntime.types.trajectory_id.TrajectoryId",
        body: "capo_sagemakerjobruntime.types.inference_request_body.InferenceRequestBody",
        config_overrides: Optional[SagemakerJobRuntimeClientConfig] = None,
    ) -> "Generator[capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse]":
        """Sends a streaming inference request to the model during a job execution. Returns the response as a stream of payload chunks. Each turn is captured for later use.

        Args:
            job_arn (str): The job ARN that identifies which model session to route the inference request to.
            trajectory_id (str): The trajectory ID for grouping turns into a single rollout. Each turn is captured for later use.
            body (bytes): The raw inference request body in OpenAI-compatible JSON format.

        Raises:
            capo_sagemakerjobruntime.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_sagemakerjobruntime.errors.internal_service_error.InternalServiceError: An internal service error occurred. Retry the request.
            capo_sagemakerjobruntime.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_sagemakerjobruntime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You have exceeded a service quota.
            capo_sagemakerjobruntime.errors.throttling_exception.ThrottlingException: The request was throttled. Retry the request after a brief wait.
            capo_sagemakerjobruntime.errors.validation_exception.ValidationException: The request is not valid. Check the request syntax and parameters
            capo_sagemakerjobruntime.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke SampleWithResponseStream
            Sends a streaming inference request and receives the response as a stream of payload chunks.

            >>> client.sample_with_response_stream(job_arn='arn:aws:sagemaker:us-east-1:123456789012:job/AgentRFT/my-training-job', trajectory_id='trajectory-001', body='eyJtb2RlbCI6Im15LW1vZGVsIiwibWVzc2FnZXMiOlt7InJvbGUiOiJ1c2VyIiwiY29udGVudCI6IkhlbGxvIn1dfQ==')
        """

        def _handler(
            req: "OperationRequest[capo_sagemakerjobruntime.types.sample_with_response_stream_request.SampleWithResponseStreamRequest]",
        ) -> OperationResponse[
            "capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse"
        ]:
            import capo_sagemakerjobruntime._operations.agentic_rft_runtime_service.sample_with_response_stream

            output, http_response = (
                capo_sagemakerjobruntime._operations.agentic_rft_runtime_service.sample_with_response_stream.sample_with_response_stream(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sagemakerjobruntime.types.sample_with_response_stream_request.SampleWithResponseStreamRequest",
        ) -> dict[str, Any]:
            import capo_sagemakerjobruntime.types.sample_with_response_stream_request

            return capo_sagemakerjobruntime.types.sample_with_response_stream_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_sagemakerjobruntime.types.sample_with_response_stream_response.SampleWithResponseStreamResponse",
        ) -> dict[str, Any]:
            import capo_sagemakerjobruntime.types.sample_with_response_stream_response

            return capo_sagemakerjobruntime.types.sample_with_response_stream_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "SampleWithResponseStream",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_sagemakerjobruntime.types.sample_with_response_stream_request.SampleWithResponseStreamRequest = {
            "job_arn": job_arn,
            "trajectory_id": trajectory_id,
            "body": body,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        try:
            yield response.output
        finally:
            response.response.close()

    def update_reward(
        self,
        *,
        job_arn: "capo_sagemakerjobruntime.types.job_arn.JobArn",
        trajectory_id: "capo_sagemakerjobruntime.types.trajectory_id.TrajectoryId",
        rewards: "capo_sagemakerjobruntime.types.double_list.DoubleList",
        config_overrides: Optional[SagemakerJobRuntimeClientConfig] = None,
        client_token: Optional[str] = None,
    ) -> "capo_sagemakerjobruntime.types.update_reward_response.UpdateRewardResponse":
        """Updates the reward values for a trajectory and transitions it to reward-received status, signaling that it is eligible for processing. Call this operation after CompleteRollout to provide the computed reward scores.

        Args:
            job_arn (str): The job ARN.
            trajectory_id (str): The trajectory ID to update with reward values.
            rewards (list[float]): The list of reward values to assign to this trajectory. Provide one reward value per turn in the trajectory.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.

        Raises:
            capo_sagemakerjobruntime.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_sagemakerjobruntime.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_sagemakerjobruntime.errors.internal_service_error.InternalServiceError: An internal service error occurred. Retry the request.
            capo_sagemakerjobruntime.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_sagemakerjobruntime.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: You have exceeded a service quota.
            capo_sagemakerjobruntime.errors.throttling_exception.ThrottlingException: The request was throttled. Retry the request after a brief wait.
            capo_sagemakerjobruntime.errors.validation_exception.ValidationException: The request is not valid. Check the request syntax and parameters
            capo_sagemakerjobruntime.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UpdateReward
            Updates the reward values for a completed trajectory.

            >>> client.update_reward(job_arn='arn:aws:sagemaker:us-east-1:123456789012:job/AgentRFT/my-training-job', trajectory_id='trajectory-001', rewards=[0.85, 0.92, 0.78])
        """

        def _handler(
            req: "OperationRequest[capo_sagemakerjobruntime.types.update_reward_request.UpdateRewardRequest]",
        ) -> OperationResponse[
            "capo_sagemakerjobruntime.types.update_reward_response.UpdateRewardResponse"
        ]:
            import capo_sagemakerjobruntime._operations.agentic_rft_runtime_service.update_reward

            output, http_response = (
                capo_sagemakerjobruntime._operations.agentic_rft_runtime_service.update_reward.update_reward(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateReward")
        )
        input_: capo_sagemakerjobruntime.types.update_reward_request.UpdateRewardRequest = {
            "job_arn": job_arn,
            "trajectory_id": trajectory_id,
            "rewards": rewards,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any):
        self._client.close()
