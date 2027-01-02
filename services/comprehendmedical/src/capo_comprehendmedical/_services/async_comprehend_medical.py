"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#ComprehendMedical_20181030``."""

import uuid
import warnings
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_comprehendmedical._auth._signers
import capo_comprehendmedical._auth._sigv4
from capo_comprehendmedical._auth._identity import Credentials
from capo_comprehendmedical._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_comprehendmedical._auth._zapros_handler import AuthMiddleware
from capo_comprehendmedical._services._aws_config import aaws_config
from capo_comprehendmedical._services._pipeline import (
    AsyncInterceptor,
    AsyncOperationOptions,
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    RateLimiter,
    RetryQuota,
    aexecute_pipeline,
    alog_operation,
    arate_limit,
    aretry,
)

if TYPE_CHECKING:
    import capo_comprehendmedical.types.bounded_length_string
    import capo_comprehendmedical.types.client_request_token_string
    import capo_comprehendmedical.types.comprehend_medical_async_job_filter
    import capo_comprehendmedical.types.describe_entities_detection_v2_job_request
    import capo_comprehendmedical.types.describe_entities_detection_v2_job_response
    import capo_comprehendmedical.types.describe_icd10_cm_inference_job_request
    import capo_comprehendmedical.types.describe_icd10_cm_inference_job_response
    import capo_comprehendmedical.types.describe_phi_detection_job_request
    import capo_comprehendmedical.types.describe_phi_detection_job_response
    import capo_comprehendmedical.types.describe_rx_norm_inference_job_request
    import capo_comprehendmedical.types.describe_rx_norm_inference_job_response
    import capo_comprehendmedical.types.describe_snomedct_inference_job_request
    import capo_comprehendmedical.types.describe_snomedct_inference_job_response
    import capo_comprehendmedical.types.detect_entities_request
    import capo_comprehendmedical.types.detect_entities_response
    import capo_comprehendmedical.types.detect_entities_v2_request
    import capo_comprehendmedical.types.detect_entities_v2_response
    import capo_comprehendmedical.types.detect_phi_request
    import capo_comprehendmedical.types.detect_phi_response
    import capo_comprehendmedical.types.iam_role_arn
    import capo_comprehendmedical.types.infer_icd10_cm_request
    import capo_comprehendmedical.types.infer_icd10_cm_response
    import capo_comprehendmedical.types.infer_rx_norm_request
    import capo_comprehendmedical.types.infer_rx_norm_response
    import capo_comprehendmedical.types.infer_snomedct_request
    import capo_comprehendmedical.types.infer_snomedct_response
    import capo_comprehendmedical.types.input_data_config
    import capo_comprehendmedical.types.job_id
    import capo_comprehendmedical.types.job_name
    import capo_comprehendmedical.types.kms_key
    import capo_comprehendmedical.types.language_code
    import capo_comprehendmedical.types.list_entities_detection_v2_jobs_request
    import capo_comprehendmedical.types.list_entities_detection_v2_jobs_response
    import capo_comprehendmedical.types.list_icd10_cm_inference_jobs_request
    import capo_comprehendmedical.types.list_icd10_cm_inference_jobs_response
    import capo_comprehendmedical.types.list_phi_detection_jobs_request
    import capo_comprehendmedical.types.list_phi_detection_jobs_response
    import capo_comprehendmedical.types.list_rx_norm_inference_jobs_request
    import capo_comprehendmedical.types.list_rx_norm_inference_jobs_response
    import capo_comprehendmedical.types.list_snomedct_inference_jobs_request
    import capo_comprehendmedical.types.list_snomedct_inference_jobs_response
    import capo_comprehendmedical.types.max_results_integer
    import capo_comprehendmedical.types.ontology_linking_bounded_length_string
    import capo_comprehendmedical.types.output_data_config
    import capo_comprehendmedical.types.start_entities_detection_v2_job_request
    import capo_comprehendmedical.types.start_entities_detection_v2_job_response
    import capo_comprehendmedical.types.start_icd10_cm_inference_job_request
    import capo_comprehendmedical.types.start_icd10_cm_inference_job_response
    import capo_comprehendmedical.types.start_phi_detection_job_request
    import capo_comprehendmedical.types.start_phi_detection_job_response
    import capo_comprehendmedical.types.start_rx_norm_inference_job_request
    import capo_comprehendmedical.types.start_rx_norm_inference_job_response
    import capo_comprehendmedical.types.start_snomedct_inference_job_request
    import capo_comprehendmedical.types.start_snomedct_inference_job_response
    import capo_comprehendmedical.types.stop_entities_detection_v2_job_request
    import capo_comprehendmedical.types.stop_entities_detection_v2_job_response
    import capo_comprehendmedical.types.stop_icd10_cm_inference_job_request
    import capo_comprehendmedical.types.stop_icd10_cm_inference_job_response
    import capo_comprehendmedical.types.stop_phi_detection_job_request
    import capo_comprehendmedical.types.stop_phi_detection_job_response
    import capo_comprehendmedical.types.stop_rx_norm_inference_job_request
    import capo_comprehendmedical.types.stop_rx_norm_inference_job_response
    import capo_comprehendmedical.types.stop_snomedct_inference_job_request
    import capo_comprehendmedical.types.stop_snomedct_inference_job_response
    import capo_comprehendmedical.types.string


class AsyncComprehendMedicalClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_1", "rpcv2Cbor"]
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncComprehendMedicalClient:
    """A client for the ``ComprehendMedical`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
        region: The value of the ``AWS::Region`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        protocol: Literal["awsJson1_1", "rpcv2Cbor"] = "awsJson1_1",
        region: str | None = None,
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = AsyncClient(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = RetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = RateLimiter()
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
                AsyncClient(raw_handler), region=region
            )
        self._config = AsyncComprehendMedicalClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncComprehendMedicalClientConfig = config_overrides or {}
        interceptors_: list[AsyncInterceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aaws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(alog_operation(operation_logging))
        interceptors_.append(aretry())
        interceptors_.append(arate_limit())
        options_: AsyncOperationOptions = AsyncOperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            protocol=overrides.get(
                "protocol", self._config.get("protocol", "awsJson1_1")
            ),
            region=overrides.get("region", self._config.get("region")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def describe_entities_detection_v2_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.describe_entities_detection_v2_job_response.DescribeEntitiesDetectionV2JobResponse":
        """<p>Gets the properties associated with a medical entities detection job. Use this operation to get the status of a detection job.</p>

        Args:
            job_id (str): <p>The identifier that Amazon Comprehend Medical generated for the job. The <code>StartEntitiesDetectionV2Job</code> operation returns this identifier in its response.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.describe_entities_detection_v2_job_request.DescribeEntitiesDetectionV2JobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.describe_entities_detection_v2_job_response.DescribeEntitiesDetectionV2JobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_entities_detection_v2_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_entities_detection_v2_job.async_describe_entities_detection_v2_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_entities_detection_v2_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_entities_detection_v2_job.async_describe_entities_detection_v2_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEntitiesDetectionV2Job")
        )
        input_: capo_comprehendmedical.types.describe_entities_detection_v2_job_request.DescribeEntitiesDetectionV2JobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_icd10_cm_inference_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.describe_icd10_cm_inference_job_response.DescribeICD10CMInferenceJobResponse":
        """<p>Gets the properties associated with an InferICD10CM job. Use this operation to get the status of an inference job.</p>

        Args:
            job_id (str): <p>The identifier that Amazon Comprehend Medical generated for the job. <code>The StartICD10CMInferenceJob</code> operation returns this identifier in its response.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.describe_icd10_cm_inference_job_request.DescribeICD10CMInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.describe_icd10_cm_inference_job_response.DescribeICD10CMInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_icd10_cm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_icd10_cm_inference_job.async_describe_icd10_cm_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_icd10_cm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_icd10_cm_inference_job.async_describe_icd10_cm_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeICD10CMInferenceJob")
        )
        input_: capo_comprehendmedical.types.describe_icd10_cm_inference_job_request.DescribeICD10CMInferenceJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_phi_detection_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.describe_phi_detection_job_response.DescribePHIDetectionJobResponse":
        """<p>Gets the properties associated with a protected health information (PHI) detection job. Use this operation to get the status of a detection job.</p>

        Args:
            job_id (str): <p>The identifier that Amazon Comprehend Medical generated for the job. The <code>StartPHIDetectionJob</code> operation returns this identifier in its response.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.describe_phi_detection_job_request.DescribePHIDetectionJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.describe_phi_detection_job_response.DescribePHIDetectionJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_phi_detection_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_phi_detection_job.async_describe_phi_detection_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_phi_detection_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_phi_detection_job.async_describe_phi_detection_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePHIDetectionJob")
        )
        input_: capo_comprehendmedical.types.describe_phi_detection_job_request.DescribePHIDetectionJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_rx_norm_inference_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.describe_rx_norm_inference_job_response.DescribeRxNormInferenceJobResponse":
        """<p>Gets the properties associated with an InferRxNorm job. Use this operation to get the status of an inference job.</p>

        Args:
            job_id (str): <p>The identifier that Amazon Comprehend Medical generated for the job. The StartRxNormInferenceJob operation returns this identifier in its response.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.describe_rx_norm_inference_job_request.DescribeRxNormInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.describe_rx_norm_inference_job_response.DescribeRxNormInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_rx_norm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_rx_norm_inference_job.async_describe_rx_norm_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_rx_norm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_rx_norm_inference_job.async_describe_rx_norm_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeRxNormInferenceJob")
        )
        input_: capo_comprehendmedical.types.describe_rx_norm_inference_job_request.DescribeRxNormInferenceJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_snomedct_inference_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.describe_snomedct_inference_job_response.DescribeSNOMEDCTInferenceJobResponse":
        """<p> Gets the properties associated with an InferSNOMEDCT job. Use this operation to get the status of an inference job. </p>

        Args:
            job_id (str): <p> The identifier that Amazon Comprehend Medical generated for the job. The StartSNOMEDCTInferenceJob operation returns this identifier in its response. </p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.describe_snomedct_inference_job_request.DescribeSNOMEDCTInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.describe_snomedct_inference_job_response.DescribeSNOMEDCTInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_snomedct_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.describe_snomedct_inference_job.async_describe_snomedct_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_snomedct_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.describe_snomedct_inference_job.async_describe_snomedct_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSNOMEDCTInferenceJob")
        )
        input_: capo_comprehendmedical.types.describe_snomedct_inference_job_request.DescribeSNOMEDCTInferenceJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def detect_entities(
        self,
        *,
        text: "capo_comprehendmedical.types.bounded_length_string.BoundedLengthString",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.detect_entities_response.DetectEntitiesResponse":
        """<p>The <code>DetectEntities</code> operation is deprecated. You should use the <a>DetectEntitiesV2</a> operation instead.</p> <p>Inspects the clinical text for a variety of medical entities and returns specific information about them such as entity category, location, and confidence score on that information.</p>

        Args:
            text (str): <p> A UTF-8 text string containing the clinical content being examined for entities.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_encoding_exception.InvalidEncodingException: <p> The input text was not in valid UTF-8 character encoding. Check your text then retry your request.</p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.service_unavailable_exception.ServiceUnavailableException: <p> The Amazon Comprehend Medical service is temporarily unavailable. Please wait and then retry your request. </p>
            capo_comprehendmedical.errors.text_size_limit_exceeded_exception.TextSizeLimitExceededException: <p> The size of the text you submitted exceeds the size limit. Reduce the size of the text or use a smaller document and then retry your request. </p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.detect_entities_request.DetectEntitiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.detect_entities_response.DetectEntitiesResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.detect_entities

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.detect_entities.async_detect_entities(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.detect_entities

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.detect_entities.async_detect_entities(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DetectEntities")
        )
        input_: capo_comprehendmedical.types.detect_entities_request.DetectEntitiesRequest = {
            "text": text
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def detect_entities_v2(
        self,
        *,
        text: "capo_comprehendmedical.types.bounded_length_string.BoundedLengthString",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.detect_entities_v2_response.DetectEntitiesV2Response":
        """<p>Inspects the clinical text for a variety of medical entities and returns specific information about them such as entity category, location, and confidence score on that information. Amazon Comprehend Medical only detects medical entities in English language texts.</p> <p>The <code>DetectEntitiesV2</code> operation replaces the <a>DetectEntities</a> operation. This new action uses a different model for determining the entities in your medical text and changes the way that some entities are returned in the output. You should use the <code>DetectEntitiesV2</code> operation in all new applications.</p> <p>The <code>DetectEntitiesV2</code> operation returns the <code>Acuity</code> and <code>Direction</code> entities as attributes instead of types. </p>

        Args:
            text (str): <p>A UTF-8 string containing the clinical content being examined for entities.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_encoding_exception.InvalidEncodingException: <p> The input text was not in valid UTF-8 character encoding. Check your text then retry your request.</p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.service_unavailable_exception.ServiceUnavailableException: <p> The Amazon Comprehend Medical service is temporarily unavailable. Please wait and then retry your request. </p>
            capo_comprehendmedical.errors.text_size_limit_exceeded_exception.TextSizeLimitExceededException: <p> The size of the text you submitted exceeds the size limit. Reduce the size of the text or use a smaller document and then retry your request. </p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.detect_entities_v2_request.DetectEntitiesV2Request]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.detect_entities_v2_response.DetectEntitiesV2Response"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.detect_entities_v2

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.detect_entities_v2.async_detect_entities_v2(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.detect_entities_v2

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.detect_entities_v2.async_detect_entities_v2(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DetectEntitiesV2")
        )
        input_: capo_comprehendmedical.types.detect_entities_v2_request.DetectEntitiesV2Request = {
            "text": text
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def detect_phi(
        self,
        *,
        text: "capo_comprehendmedical.types.bounded_length_string.BoundedLengthString",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.detect_phi_response.DetectPHIResponse":
        """<p>Inspects the clinical text for protected health information (PHI) entities and returns the entity category, location, and confidence score for each entity. Amazon Comprehend Medical only detects entities in English language texts.</p>

        Args:
            text (str): <p>A UTF-8 text string containing the clinical content being examined for PHI entities.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_encoding_exception.InvalidEncodingException: <p> The input text was not in valid UTF-8 character encoding. Check your text then retry your request.</p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.service_unavailable_exception.ServiceUnavailableException: <p> The Amazon Comprehend Medical service is temporarily unavailable. Please wait and then retry your request. </p>
            capo_comprehendmedical.errors.text_size_limit_exceeded_exception.TextSizeLimitExceededException: <p> The size of the text you submitted exceeds the size limit. Reduce the size of the text or use a smaller document and then retry your request. </p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.detect_phi_request.DetectPHIRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.detect_phi_response.DetectPHIResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.detect_phi

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.detect_phi.async_detect_phi(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.detect_phi

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.detect_phi.async_detect_phi(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DetectPHI")
        )
        input_: capo_comprehendmedical.types.detect_phi_request.DetectPHIRequest = {
            "text": text
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def infer_icd10_cm(
        self,
        *,
        text: "capo_comprehendmedical.types.ontology_linking_bounded_length_string.OntologyLinkingBoundedLengthString",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.infer_icd10_cm_response.InferICD10CMResponse":
        """<p>InferICD10CM detects medical conditions as entities listed in a patient record and links those entities to normalized concept identifiers in the ICD-10-CM knowledge base from the Centers for Disease Control. Amazon Comprehend Medical only detects medical entities in English language texts. </p>

        Args:
            text (str): <p>The input text used for analysis.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_encoding_exception.InvalidEncodingException: <p> The input text was not in valid UTF-8 character encoding. Check your text then retry your request.</p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.service_unavailable_exception.ServiceUnavailableException: <p> The Amazon Comprehend Medical service is temporarily unavailable. Please wait and then retry your request. </p>
            capo_comprehendmedical.errors.text_size_limit_exceeded_exception.TextSizeLimitExceededException: <p> The size of the text you submitted exceeds the size limit. Reduce the size of the text or use a smaller document and then retry your request. </p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.infer_icd10_cm_request.InferICD10CMRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.infer_icd10_cm_response.InferICD10CMResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.infer_icd10_cm

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.infer_icd10_cm.async_infer_icd10_cm(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.infer_icd10_cm

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.infer_icd10_cm.async_infer_icd10_cm(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("InferICD10CM")
        )
        input_: capo_comprehendmedical.types.infer_icd10_cm_request.InferICD10CMRequest = {
            "text": text
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def infer_rx_norm(
        self,
        *,
        text: "capo_comprehendmedical.types.ontology_linking_bounded_length_string.OntologyLinkingBoundedLengthString",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.infer_rx_norm_response.InferRxNormResponse":
        """<p>InferRxNorm detects medications as entities listed in a patient record and links to the normalized concept identifiers in the RxNorm database from the National Library of Medicine. Amazon Comprehend Medical only detects medical entities in English language texts. </p>

        Args:
            text (str): <p>The input text used for analysis.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_encoding_exception.InvalidEncodingException: <p> The input text was not in valid UTF-8 character encoding. Check your text then retry your request.</p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.service_unavailable_exception.ServiceUnavailableException: <p> The Amazon Comprehend Medical service is temporarily unavailable. Please wait and then retry your request. </p>
            capo_comprehendmedical.errors.text_size_limit_exceeded_exception.TextSizeLimitExceededException: <p> The size of the text you submitted exceeds the size limit. Reduce the size of the text or use a smaller document and then retry your request. </p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.infer_rx_norm_request.InferRxNormRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.infer_rx_norm_response.InferRxNormResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.infer_rx_norm

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.infer_rx_norm.async_infer_rx_norm(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.infer_rx_norm

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.infer_rx_norm.async_infer_rx_norm(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("InferRxNorm")
        )
        input_: capo_comprehendmedical.types.infer_rx_norm_request.InferRxNormRequest = {
            "text": text
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def infer_snomedct(
        self,
        *,
        text: "capo_comprehendmedical.types.ontology_linking_bounded_length_string.OntologyLinkingBoundedLengthString",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.infer_snomedct_response.InferSNOMEDCTResponse":
        """<p> InferSNOMEDCT detects possible medical concepts as entities and links them to codes from the Systematized Nomenclature of Medicine, Clinical Terms (SNOMED-CT) ontology</p>

        Args:
            text (str): <p>The input text to be analyzed using InferSNOMEDCT.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_encoding_exception.InvalidEncodingException: <p> The input text was not in valid UTF-8 character encoding. Check your text then retry your request.</p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.service_unavailable_exception.ServiceUnavailableException: <p> The Amazon Comprehend Medical service is temporarily unavailable. Please wait and then retry your request. </p>
            capo_comprehendmedical.errors.text_size_limit_exceeded_exception.TextSizeLimitExceededException: <p> The size of the text you submitted exceeds the size limit. Reduce the size of the text or use a smaller document and then retry your request. </p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.infer_snomedct_request.InferSNOMEDCTRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.infer_snomedct_response.InferSNOMEDCTResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.infer_snomedct

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.infer_snomedct.async_infer_snomedct(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.infer_snomedct

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.infer_snomedct.async_infer_snomedct(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("InferSNOMEDCT")
        )
        input_: capo_comprehendmedical.types.infer_snomedct_request.InferSNOMEDCTRequest = {
            "text": text
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_entities_detection_v2_jobs(
        self,
        *,
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        filter: Optional[
            "capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter"
        ] = None,
        next_token: Optional["capo_comprehendmedical.types.string.String"] = None,
        max_results: Optional[
            "capo_comprehendmedical.types.max_results_integer.MaxResultsInteger"
        ] = None,
    ) -> "capo_comprehendmedical.types.list_entities_detection_v2_jobs_response.ListEntitiesDetectionV2JobsResponse":
        """<p>Gets a list of medical entity detection jobs that you have submitted.</p>

        Args:
            filter (capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter, optional): <p>Filters the jobs that are returned. You can filter jobs based on their names, status, or the date and time that they were submitted. You can only set one filter at a time.</p>
            next_token (str, optional): <p>Identifies the next page of results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return in each page. The default is 100.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.validation_exception.ValidationException: <p>The filter that you specified for the operation is invalid. Check the filter values that you entered and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.list_entities_detection_v2_jobs_request.ListEntitiesDetectionV2JobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.list_entities_detection_v2_jobs_response.ListEntitiesDetectionV2JobsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_entities_detection_v2_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_entities_detection_v2_jobs.async_list_entities_detection_v2_jobs(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_entities_detection_v2_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_entities_detection_v2_jobs.async_list_entities_detection_v2_jobs(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEntitiesDetectionV2Jobs")
        )
        input_: capo_comprehendmedical.types.list_entities_detection_v2_jobs_request.ListEntitiesDetectionV2JobsRequest = {}
        if filter is not None:
            input_["filter"] = filter
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_icd10_cm_inference_jobs(
        self,
        *,
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        filter: Optional[
            "capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter"
        ] = None,
        next_token: Optional["capo_comprehendmedical.types.string.String"] = None,
        max_results: Optional[
            "capo_comprehendmedical.types.max_results_integer.MaxResultsInteger"
        ] = None,
    ) -> "capo_comprehendmedical.types.list_icd10_cm_inference_jobs_response.ListICD10CMInferenceJobsResponse":
        """<p>Gets a list of InferICD10CM jobs that you have submitted.</p>

        Args:
            filter (capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter, optional): <p>Filters the jobs that are returned. You can filter jobs based on their names, status, or the date and time that they were submitted. You can only set one filter at a time.</p>
            next_token (str, optional): <p>Identifies the next page of results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return in each page. The default is 100.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.validation_exception.ValidationException: <p>The filter that you specified for the operation is invalid. Check the filter values that you entered and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.list_icd10_cm_inference_jobs_request.ListICD10CMInferenceJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.list_icd10_cm_inference_jobs_response.ListICD10CMInferenceJobsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_icd10_cm_inference_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_icd10_cm_inference_jobs.async_list_icd10_cm_inference_jobs(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_icd10_cm_inference_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_icd10_cm_inference_jobs.async_list_icd10_cm_inference_jobs(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListICD10CMInferenceJobs")
        )
        input_: capo_comprehendmedical.types.list_icd10_cm_inference_jobs_request.ListICD10CMInferenceJobsRequest = {}
        if filter is not None:
            input_["filter"] = filter
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_phi_detection_jobs(
        self,
        *,
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        filter: Optional[
            "capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter"
        ] = None,
        next_token: Optional["capo_comprehendmedical.types.string.String"] = None,
        max_results: Optional[
            "capo_comprehendmedical.types.max_results_integer.MaxResultsInteger"
        ] = None,
    ) -> "capo_comprehendmedical.types.list_phi_detection_jobs_response.ListPHIDetectionJobsResponse":
        """<p>Gets a list of protected health information (PHI) detection jobs you have submitted.</p>

        Args:
            filter (capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter, optional): <p>Filters the jobs that are returned. You can filter jobs based on their names, status, or the date and time that they were submitted. You can only set one filter at a time.</p>
            next_token (str, optional): <p>Identifies the next page of results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return in each page. The default is 100.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.validation_exception.ValidationException: <p>The filter that you specified for the operation is invalid. Check the filter values that you entered and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.list_phi_detection_jobs_request.ListPHIDetectionJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.list_phi_detection_jobs_response.ListPHIDetectionJobsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_phi_detection_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_phi_detection_jobs.async_list_phi_detection_jobs(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_phi_detection_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_phi_detection_jobs.async_list_phi_detection_jobs(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPHIDetectionJobs")
        )
        input_: capo_comprehendmedical.types.list_phi_detection_jobs_request.ListPHIDetectionJobsRequest = {}
        if filter is not None:
            input_["filter"] = filter
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_rx_norm_inference_jobs(
        self,
        *,
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        filter: Optional[
            "capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter"
        ] = None,
        next_token: Optional["capo_comprehendmedical.types.string.String"] = None,
        max_results: Optional[
            "capo_comprehendmedical.types.max_results_integer.MaxResultsInteger"
        ] = None,
    ) -> "capo_comprehendmedical.types.list_rx_norm_inference_jobs_response.ListRxNormInferenceJobsResponse":
        """<p>Gets a list of InferRxNorm jobs that you have submitted.</p>

        Args:
            filter (capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter, optional): <p>Filters the jobs that are returned. You can filter jobs based on their names, status, or the date and time that they were submitted. You can only set one filter at a time.</p>
            next_token (str, optional): <p>Identifies the next page of results to return.</p>
            max_results (int, optional): <p>Identifies the next page of results to return.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.validation_exception.ValidationException: <p>The filter that you specified for the operation is invalid. Check the filter values that you entered and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.list_rx_norm_inference_jobs_request.ListRxNormInferenceJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.list_rx_norm_inference_jobs_response.ListRxNormInferenceJobsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_rx_norm_inference_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_rx_norm_inference_jobs.async_list_rx_norm_inference_jobs(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_rx_norm_inference_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_rx_norm_inference_jobs.async_list_rx_norm_inference_jobs(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRxNormInferenceJobs")
        )
        input_: capo_comprehendmedical.types.list_rx_norm_inference_jobs_request.ListRxNormInferenceJobsRequest = {}
        if filter is not None:
            input_["filter"] = filter
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_snomedct_inference_jobs(
        self,
        *,
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        filter: Optional[
            "capo_comprehendmedical.types.comprehend_medical_async_job_filter.ComprehendMedicalAsyncJobFilter"
        ] = None,
        next_token: Optional["capo_comprehendmedical.types.string.String"] = None,
        max_results: Optional[
            "capo_comprehendmedical.types.max_results_integer.MaxResultsInteger"
        ] = None,
    ) -> "capo_comprehendmedical.types.list_snomedct_inference_jobs_response.ListSNOMEDCTInferenceJobsResponse":
        """<p> Gets a list of InferSNOMEDCT jobs a user has submitted. </p>

        Args:
            next_token (str, optional): <p> Identifies the next page of InferSNOMEDCT results to return. </p>
            max_results (int, optional): <p> The maximum number of results to return in each page. The default is 100. </p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.validation_exception.ValidationException: <p>The filter that you specified for the operation is invalid. Check the filter values that you entered and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.list_snomedct_inference_jobs_request.ListSNOMEDCTInferenceJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.list_snomedct_inference_jobs_response.ListSNOMEDCTInferenceJobsResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_snomedct_inference_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.list_snomedct_inference_jobs.async_list_snomedct_inference_jobs(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_snomedct_inference_jobs

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.list_snomedct_inference_jobs.async_list_snomedct_inference_jobs(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSNOMEDCTInferenceJobs")
        )
        input_: capo_comprehendmedical.types.list_snomedct_inference_jobs_request.ListSNOMEDCTInferenceJobsRequest = {}
        if filter is not None:
            input_["filter"] = filter
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_entities_detection_v2_job(
        self,
        *,
        input_data_config: "capo_comprehendmedical.types.input_data_config.InputDataConfig",
        output_data_config: "capo_comprehendmedical.types.output_data_config.OutputDataConfig",
        data_access_role_arn: "capo_comprehendmedical.types.iam_role_arn.IamRoleArn",
        language_code: "capo_comprehendmedical.types.language_code.LanguageCode",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        job_name: Optional["capo_comprehendmedical.types.job_name.JobName"] = None,
        client_request_token: Optional[
            "capo_comprehendmedical.types.client_request_token_string.ClientRequestTokenString"
        ] = None,
        kms_key: Optional["capo_comprehendmedical.types.kms_key.KMSKey"] = None,
    ) -> "capo_comprehendmedical.types.start_entities_detection_v2_job_response.StartEntitiesDetectionV2JobResponse":
        """<p>Starts an asynchronous medical entity detection job for a collection of documents. Use the <code>DescribeEntitiesDetectionV2Job</code> operation to track the status of a job.</p>

        Args:
            input_data_config (capo_comprehendmedical.types.input_data_config.InputDataConfig): <p>The input configuration that specifies the format and location of the input data for the job.</p>
            output_data_config (capo_comprehendmedical.types.output_data_config.OutputDataConfig): <p>The output configuration that specifies where to send the output files.</p>
            data_access_role_arn (str): <p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that grants Amazon Comprehend Medical read access to your input data. For more information, see <a href="https://docs.aws.amazon.com/comprehend/latest/dg/access-control-managing-permissions-med.html#auth-role-permissions-med">Role-Based Permissions Required for Asynchronous Operations</a>.</p>
            job_name (str, optional): <p>The identifier of the job.</p>
            client_request_token (str, optional): <p>A unique identifier for the request. If you don't set the client request token, Amazon Comprehend Medical generates one for you.</p>
            kms_key (str, optional): <p>An AWS Key Management Service key to encrypt your output files. If you do not specify a key, the files are written in plain text.</p>
            language_code (capo_comprehendmedical.types.language_code.LanguageCode): <p>The language of the input documents. All documents must be in the same language. Amazon Comprehend Medical processes files in US English (en).</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.start_entities_detection_v2_job_request.StartEntitiesDetectionV2JobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.start_entities_detection_v2_job_response.StartEntitiesDetectionV2JobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_entities_detection_v2_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_entities_detection_v2_job.async_start_entities_detection_v2_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_entities_detection_v2_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_entities_detection_v2_job.async_start_entities_detection_v2_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartEntitiesDetectionV2Job")
        )
        input_: capo_comprehendmedical.types.start_entities_detection_v2_job_request.StartEntitiesDetectionV2JobRequest = {
            "input_data_config": input_data_config,
            "output_data_config": output_data_config,
            "data_access_role_arn": data_access_role_arn,
            "language_code": language_code,
        }
        if job_name is not None:
            input_["job_name"] = job_name
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if kms_key is not None:
            input_["kms_key"] = kms_key

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_icd10_cm_inference_job(
        self,
        *,
        input_data_config: "capo_comprehendmedical.types.input_data_config.InputDataConfig",
        output_data_config: "capo_comprehendmedical.types.output_data_config.OutputDataConfig",
        data_access_role_arn: "capo_comprehendmedical.types.iam_role_arn.IamRoleArn",
        language_code: "capo_comprehendmedical.types.language_code.LanguageCode",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        job_name: Optional["capo_comprehendmedical.types.job_name.JobName"] = None,
        client_request_token: Optional[
            "capo_comprehendmedical.types.client_request_token_string.ClientRequestTokenString"
        ] = None,
        kms_key: Optional["capo_comprehendmedical.types.kms_key.KMSKey"] = None,
    ) -> "capo_comprehendmedical.types.start_icd10_cm_inference_job_response.StartICD10CMInferenceJobResponse":
        """<p>Starts an asynchronous job to detect medical conditions and link them to the ICD-10-CM ontology. Use the <code>DescribeICD10CMInferenceJob</code> operation to track the status of a job.</p>

        Args:
            input_data_config (capo_comprehendmedical.types.input_data_config.InputDataConfig): <p>Specifies the format and location of the input data for the job.</p>
            output_data_config (capo_comprehendmedical.types.output_data_config.OutputDataConfig): <p>Specifies where to send the output files.</p>
            data_access_role_arn (str): <p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that grants Amazon Comprehend Medical read access to your input data. For more information, see <a href="https://docs.aws.amazon.com/comprehend/latest/dg/access-control-managing-permissions-med.html#auth-role-permissions-med"> Role-Based Permissions Required for Asynchronous Operations</a>.</p>
            job_name (str, optional): <p>The identifier of the job.</p>
            client_request_token (str, optional): <p>A unique identifier for the request. If you don't set the client request token, Amazon Comprehend Medical generates one.</p>
            kms_key (str, optional): <p>An AWS Key Management Service key to encrypt your output files. If you do not specify a key, the files are written in plain text.</p>
            language_code (capo_comprehendmedical.types.language_code.LanguageCode): <p>The language of the input documents. All documents must be in the same language.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.start_icd10_cm_inference_job_request.StartICD10CMInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.start_icd10_cm_inference_job_response.StartICD10CMInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_icd10_cm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_icd10_cm_inference_job.async_start_icd10_cm_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_icd10_cm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_icd10_cm_inference_job.async_start_icd10_cm_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartICD10CMInferenceJob")
        )
        input_: capo_comprehendmedical.types.start_icd10_cm_inference_job_request.StartICD10CMInferenceJobRequest = {
            "input_data_config": input_data_config,
            "output_data_config": output_data_config,
            "data_access_role_arn": data_access_role_arn,
            "language_code": language_code,
        }
        if job_name is not None:
            input_["job_name"] = job_name
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if kms_key is not None:
            input_["kms_key"] = kms_key

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_phi_detection_job(
        self,
        *,
        input_data_config: "capo_comprehendmedical.types.input_data_config.InputDataConfig",
        output_data_config: "capo_comprehendmedical.types.output_data_config.OutputDataConfig",
        data_access_role_arn: "capo_comprehendmedical.types.iam_role_arn.IamRoleArn",
        language_code: "capo_comprehendmedical.types.language_code.LanguageCode",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        job_name: Optional["capo_comprehendmedical.types.job_name.JobName"] = None,
        client_request_token: Optional[
            "capo_comprehendmedical.types.client_request_token_string.ClientRequestTokenString"
        ] = None,
        kms_key: Optional["capo_comprehendmedical.types.kms_key.KMSKey"] = None,
    ) -> "capo_comprehendmedical.types.start_phi_detection_job_response.StartPHIDetectionJobResponse":
        """<p>Starts an asynchronous job to detect protected health information (PHI). Use the <code>DescribePHIDetectionJob</code> operation to track the status of a job.</p>

        Args:
            input_data_config (capo_comprehendmedical.types.input_data_config.InputDataConfig): <p>Specifies the format and location of the input data for the job.</p>
            output_data_config (capo_comprehendmedical.types.output_data_config.OutputDataConfig): <p>Specifies where to send the output files.</p>
            data_access_role_arn (str): <p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that grants Amazon Comprehend Medical read access to your input data. For more information, see <a href="https://docs.aws.amazon.com/comprehend/latest/dg/access-control-managing-permissions-med.html#auth-role-permissions-med"> Role-Based Permissions Required for Asynchronous Operations</a>.</p>
            job_name (str, optional): <p>The identifier of the job.</p>
            client_request_token (str, optional): <p>A unique identifier for the request. If you don't set the client request token, Amazon Comprehend Medical generates one.</p>
            kms_key (str, optional): <p>An AWS Key Management Service key to encrypt your output files. If you do not specify a key, the files are written in plain text.</p>
            language_code (capo_comprehendmedical.types.language_code.LanguageCode): <p>The language of the input documents. All documents must be in the same language.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.start_phi_detection_job_request.StartPHIDetectionJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.start_phi_detection_job_response.StartPHIDetectionJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_phi_detection_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_phi_detection_job.async_start_phi_detection_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_phi_detection_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_phi_detection_job.async_start_phi_detection_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartPHIDetectionJob")
        )
        input_: capo_comprehendmedical.types.start_phi_detection_job_request.StartPHIDetectionJobRequest = {
            "input_data_config": input_data_config,
            "output_data_config": output_data_config,
            "data_access_role_arn": data_access_role_arn,
            "language_code": language_code,
        }
        if job_name is not None:
            input_["job_name"] = job_name
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if kms_key is not None:
            input_["kms_key"] = kms_key

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_rx_norm_inference_job(
        self,
        *,
        input_data_config: "capo_comprehendmedical.types.input_data_config.InputDataConfig",
        output_data_config: "capo_comprehendmedical.types.output_data_config.OutputDataConfig",
        data_access_role_arn: "capo_comprehendmedical.types.iam_role_arn.IamRoleArn",
        language_code: "capo_comprehendmedical.types.language_code.LanguageCode",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        job_name: Optional["capo_comprehendmedical.types.job_name.JobName"] = None,
        client_request_token: Optional[
            "capo_comprehendmedical.types.client_request_token_string.ClientRequestTokenString"
        ] = None,
        kms_key: Optional["capo_comprehendmedical.types.kms_key.KMSKey"] = None,
    ) -> "capo_comprehendmedical.types.start_rx_norm_inference_job_response.StartRxNormInferenceJobResponse":
        """<p>Starts an asynchronous job to detect medication entities and link them to the RxNorm ontology. Use the <code>DescribeRxNormInferenceJob</code> operation to track the status of a job.</p>

        Args:
            input_data_config (capo_comprehendmedical.types.input_data_config.InputDataConfig): <p>Specifies the format and location of the input data for the job.</p>
            output_data_config (capo_comprehendmedical.types.output_data_config.OutputDataConfig): <p>Specifies where to send the output files.</p>
            data_access_role_arn (str): <p>The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that grants Amazon Comprehend Medical read access to your input data. For more information, see <a href="https://docs.aws.amazon.com/comprehend/latest/dg/access-control-managing-permissions-med.html#auth-role-permissions-med"> Role-Based Permissions Required for Asynchronous Operations</a>.</p>
            job_name (str, optional): <p>The identifier of the job.</p>
            client_request_token (str, optional): <p>A unique identifier for the request. If you don't set the client request token, Amazon Comprehend Medical generates one.</p>
            kms_key (str, optional): <p>An AWS Key Management Service key to encrypt your output files. If you do not specify a key, the files are written in plain text.</p>
            language_code (capo_comprehendmedical.types.language_code.LanguageCode): <p>The language of the input documents. All documents must be in the same language.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.start_rx_norm_inference_job_request.StartRxNormInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.start_rx_norm_inference_job_response.StartRxNormInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_rx_norm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_rx_norm_inference_job.async_start_rx_norm_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_rx_norm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_rx_norm_inference_job.async_start_rx_norm_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartRxNormInferenceJob")
        )
        input_: capo_comprehendmedical.types.start_rx_norm_inference_job_request.StartRxNormInferenceJobRequest = {
            "input_data_config": input_data_config,
            "output_data_config": output_data_config,
            "data_access_role_arn": data_access_role_arn,
            "language_code": language_code,
        }
        if job_name is not None:
            input_["job_name"] = job_name
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if kms_key is not None:
            input_["kms_key"] = kms_key

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_snomedct_inference_job(
        self,
        *,
        input_data_config: "capo_comprehendmedical.types.input_data_config.InputDataConfig",
        output_data_config: "capo_comprehendmedical.types.output_data_config.OutputDataConfig",
        data_access_role_arn: "capo_comprehendmedical.types.iam_role_arn.IamRoleArn",
        language_code: "capo_comprehendmedical.types.language_code.LanguageCode",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
        job_name: Optional["capo_comprehendmedical.types.job_name.JobName"] = None,
        client_request_token: Optional[
            "capo_comprehendmedical.types.client_request_token_string.ClientRequestTokenString"
        ] = None,
        kms_key: Optional["capo_comprehendmedical.types.kms_key.KMSKey"] = None,
    ) -> "capo_comprehendmedical.types.start_snomedct_inference_job_response.StartSNOMEDCTInferenceJobResponse":
        """<p> Starts an asynchronous job to detect medical concepts and link them to the SNOMED-CT ontology. Use the DescribeSNOMEDCTInferenceJob operation to track the status of a job. </p>

        Args:
            data_access_role_arn (str): <p> The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role that grants Amazon Comprehend Medical read access to your input data. </p>
            job_name (str, optional): <p> The user generated name the asynchronous InferSNOMEDCT job. </p>
            client_request_token (str, optional): <p> A unique identifier for the request. If you don't set the client request token, Amazon Comprehend Medical generates one. </p>
            kms_key (str, optional): <p> An AWS Key Management Service key used to encrypt your output files. If you do not specify a key, the files are written in plain text. </p>
            language_code (capo_comprehendmedical.types.language_code.LanguageCode): <p> The language of the input documents. All documents must be in the same language. </p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.start_snomedct_inference_job_request.StartSNOMEDCTInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.start_snomedct_inference_job_response.StartSNOMEDCTInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_snomedct_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.start_snomedct_inference_job.async_start_snomedct_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_snomedct_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.start_snomedct_inference_job.async_start_snomedct_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartSNOMEDCTInferenceJob")
        )
        input_: capo_comprehendmedical.types.start_snomedct_inference_job_request.StartSNOMEDCTInferenceJobRequest = {
            "input_data_config": input_data_config,
            "output_data_config": output_data_config,
            "data_access_role_arn": data_access_role_arn,
            "language_code": language_code,
        }
        if job_name is not None:
            input_["job_name"] = job_name
        if client_request_token is None:
            client_request_token = str(uuid.uuid4())
        input_["client_request_token"] = client_request_token
        if kms_key is not None:
            input_["kms_key"] = kms_key

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_entities_detection_v2_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.stop_entities_detection_v2_job_response.StopEntitiesDetectionV2JobResponse":
        """<p>Stops a medical entities detection job in progress.</p>

        Args:
            job_id (str): <p>The identifier of the medical entities job to stop.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.stop_entities_detection_v2_job_request.StopEntitiesDetectionV2JobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.stop_entities_detection_v2_job_response.StopEntitiesDetectionV2JobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_entities_detection_v2_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_entities_detection_v2_job.async_stop_entities_detection_v2_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_entities_detection_v2_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_entities_detection_v2_job.async_stop_entities_detection_v2_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopEntitiesDetectionV2Job")
        )
        input_: capo_comprehendmedical.types.stop_entities_detection_v2_job_request.StopEntitiesDetectionV2JobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_icd10_cm_inference_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.stop_icd10_cm_inference_job_response.StopICD10CMInferenceJobResponse":
        """<p>Stops an InferICD10CM inference job in progress.</p>

        Args:
            job_id (str): <p>The identifier of the job.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.stop_icd10_cm_inference_job_request.StopICD10CMInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.stop_icd10_cm_inference_job_response.StopICD10CMInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_icd10_cm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_icd10_cm_inference_job.async_stop_icd10_cm_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_icd10_cm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_icd10_cm_inference_job.async_stop_icd10_cm_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopICD10CMInferenceJob")
        )
        input_: capo_comprehendmedical.types.stop_icd10_cm_inference_job_request.StopICD10CMInferenceJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_phi_detection_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.stop_phi_detection_job_response.StopPHIDetectionJobResponse":
        """<p>Stops a protected health information (PHI) detection job in progress.</p>

        Args:
            job_id (str): <p>The identifier of the PHI detection job to stop.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.stop_phi_detection_job_request.StopPHIDetectionJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.stop_phi_detection_job_response.StopPHIDetectionJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_phi_detection_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_phi_detection_job.async_stop_phi_detection_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_phi_detection_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_phi_detection_job.async_stop_phi_detection_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopPHIDetectionJob")
        )
        input_: capo_comprehendmedical.types.stop_phi_detection_job_request.StopPHIDetectionJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_rx_norm_inference_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.stop_rx_norm_inference_job_response.StopRxNormInferenceJobResponse":
        """<p>Stops an InferRxNorm inference job in progress.</p>

        Args:
            job_id (str): <p>The identifier of the job.</p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.stop_rx_norm_inference_job_request.StopRxNormInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.stop_rx_norm_inference_job_response.StopRxNormInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_rx_norm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_rx_norm_inference_job.async_stop_rx_norm_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_rx_norm_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_rx_norm_inference_job.async_stop_rx_norm_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopRxNormInferenceJob")
        )
        input_: capo_comprehendmedical.types.stop_rx_norm_inference_job_request.StopRxNormInferenceJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_snomedct_inference_job(
        self,
        *,
        job_id: "capo_comprehendmedical.types.job_id.JobId",
        config_overrides: Optional[AsyncComprehendMedicalClientConfig] = None,
    ) -> "capo_comprehendmedical.types.stop_snomedct_inference_job_response.StopSNOMEDCTInferenceJobResponse":
        """<p> Stops an InferSNOMEDCT inference job in progress. </p>

        Args:
            job_id (str): <p> The job id of the asynchronous InferSNOMEDCT job to be stopped. </p>

        Raises:
            capo_comprehendmedical.errors.internal_server_exception.InternalServerException: <p> An internal server error occurred. Retry your request. </p>
            capo_comprehendmedical.errors.invalid_request_exception.InvalidRequestException: <p> The request that you made is invalid. Check your request to determine why it's invalid and then retry the request.</p>
            capo_comprehendmedical.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource identified by the specified Amazon Resource Name (ARN) was not found. Check the ARN and try your request again.</p>
            capo_comprehendmedical.errors.too_many_requests_exception.TooManyRequestsException: <p> You have made too many requests within a short period of time. Wait for a short time and then try your request again. Contact customer support for more information about a service limit increase. </p>
            capo_comprehendmedical.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_comprehendmedical.types.stop_snomedct_inference_job_request.StopSNOMEDCTInferenceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_comprehendmedical.types.stop_snomedct_inference_job_response.StopSNOMEDCTInferenceJobResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_snomedct_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.aws_json1_1.stop_snomedct_inference_job.async_stop_snomedct_inference_job(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_snomedct_inference_job

                (
                    output,
                    http_response,
                ) = await capo_comprehendmedical._operations.comprehend_medical_20181030.rpcv2_cbor.stop_snomedct_inference_job.async_stop_snomedct_inference_job(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopSNOMEDCTInferenceJob")
        )
        input_: capo_comprehendmedical.types.stop_snomedct_inference_job_request.StopSNOMEDCTInferenceJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
