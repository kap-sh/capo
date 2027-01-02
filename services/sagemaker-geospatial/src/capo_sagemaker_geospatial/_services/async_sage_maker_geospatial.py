"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#SageMakerGeospatial``."""

import uuid
import warnings
from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_sagemaker_geospatial._auth._signers
import capo_sagemaker_geospatial._auth._sigv4
from capo_sagemaker_geospatial._auth._identity import Credentials
from capo_sagemaker_geospatial._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_sagemaker_geospatial._auth._zapros_handler import AuthMiddleware
from capo_sagemaker_geospatial._pagination import resolve_path as _resolve_path
from capo_sagemaker_geospatial._resources.sage_maker_geospatial.earth_observation_job import (
    AsyncEarthObservationJob,
)
from capo_sagemaker_geospatial._resources.sage_maker_geospatial.raster_data_collection import (
    AsyncRasterDataCollection,
)
from capo_sagemaker_geospatial._resources.sage_maker_geospatial.vector_enrichment_job import (
    AsyncVectorEnrichmentJob,
)
from capo_sagemaker_geospatial._services._aws_config import aaws_config
from capo_sagemaker_geospatial._services._pipeline import (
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
    import capo_sagemaker_geospatial.types.arn
    import capo_sagemaker_geospatial.types.data_collection_arn
    import capo_sagemaker_geospatial.types.delete_earth_observation_job_input
    import capo_sagemaker_geospatial.types.delete_earth_observation_job_output
    import capo_sagemaker_geospatial.types.delete_vector_enrichment_job_input
    import capo_sagemaker_geospatial.types.delete_vector_enrichment_job_output
    import capo_sagemaker_geospatial.types.earth_observation_job_arn
    import capo_sagemaker_geospatial.types.earth_observation_job_status
    import capo_sagemaker_geospatial.types.execution_role_arn
    import capo_sagemaker_geospatial.types.export_earth_observation_job_input
    import capo_sagemaker_geospatial.types.export_earth_observation_job_output
    import capo_sagemaker_geospatial.types.export_vector_enrichment_job_input
    import capo_sagemaker_geospatial.types.export_vector_enrichment_job_output
    import capo_sagemaker_geospatial.types.export_vector_enrichment_job_output_config
    import capo_sagemaker_geospatial.types.get_earth_observation_job_input
    import capo_sagemaker_geospatial.types.get_earth_observation_job_output
    import capo_sagemaker_geospatial.types.get_raster_data_collection_input
    import capo_sagemaker_geospatial.types.get_raster_data_collection_output
    import capo_sagemaker_geospatial.types.get_tile_input
    import capo_sagemaker_geospatial.types.get_tile_output
    import capo_sagemaker_geospatial.types.get_vector_enrichment_job_input
    import capo_sagemaker_geospatial.types.get_vector_enrichment_job_output
    import capo_sagemaker_geospatial.types.input_config_input
    import capo_sagemaker_geospatial.types.job_config_input
    import capo_sagemaker_geospatial.types.kms_key
    import capo_sagemaker_geospatial.types.list_earth_observation_job_input
    import capo_sagemaker_geospatial.types.list_earth_observation_job_output
    import capo_sagemaker_geospatial.types.list_earth_observation_job_output_config
    import capo_sagemaker_geospatial.types.list_raster_data_collections_input
    import capo_sagemaker_geospatial.types.list_raster_data_collections_output
    import capo_sagemaker_geospatial.types.list_tags_for_resource_request
    import capo_sagemaker_geospatial.types.list_tags_for_resource_response
    import capo_sagemaker_geospatial.types.list_vector_enrichment_job_input
    import capo_sagemaker_geospatial.types.list_vector_enrichment_job_output
    import capo_sagemaker_geospatial.types.list_vector_enrichment_job_output_config
    import capo_sagemaker_geospatial.types.next_token
    import capo_sagemaker_geospatial.types.output_config_input
    import capo_sagemaker_geospatial.types.output_type
    import capo_sagemaker_geospatial.types.raster_data_collection_metadata
    import capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input
    import capo_sagemaker_geospatial.types.search_raster_data_collection_input
    import capo_sagemaker_geospatial.types.search_raster_data_collection_output
    import capo_sagemaker_geospatial.types.sort_order
    import capo_sagemaker_geospatial.types.start_earth_observation_job_input
    import capo_sagemaker_geospatial.types.start_earth_observation_job_output
    import capo_sagemaker_geospatial.types.start_vector_enrichment_job_input
    import capo_sagemaker_geospatial.types.start_vector_enrichment_job_output
    import capo_sagemaker_geospatial.types.stop_earth_observation_job_input
    import capo_sagemaker_geospatial.types.stop_earth_observation_job_output
    import capo_sagemaker_geospatial.types.stop_vector_enrichment_job_input
    import capo_sagemaker_geospatial.types.stop_vector_enrichment_job_output
    import capo_sagemaker_geospatial.types.string_list_input
    import capo_sagemaker_geospatial.types.tag_key_list
    import capo_sagemaker_geospatial.types.tag_resource_request
    import capo_sagemaker_geospatial.types.tag_resource_response
    import capo_sagemaker_geospatial.types.tags
    import capo_sagemaker_geospatial.types.target_options
    import capo_sagemaker_geospatial.types.untag_resource_request
    import capo_sagemaker_geospatial.types.untag_resource_response
    import capo_sagemaker_geospatial.types.vector_enrichment_job_arn
    import capo_sagemaker_geospatial.types.vector_enrichment_job_config
    import capo_sagemaker_geospatial.types.vector_enrichment_job_input_config


class AsyncSageMakerGeospatialClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncSageMakerGeospatialClient:
    """A client for the ``SageMakerGeospatial`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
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
        self._config = AsyncSageMakerGeospatialClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.earth_observation_job = AsyncEarthObservationJob(self)
        self.raster_data_collection = AsyncRasterDataCollection(self)
        self.vector_enrichment_job = AsyncVectorEnrichmentJob(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncSageMakerGeospatialClientConfig = config_overrides or {}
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_sagemaker_geospatial.types.arn.Arn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists the tags attached to the resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource you want to tag.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_sagemaker_geospatial.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        *,
        resource_arn: "capo_sagemaker_geospatial.types.arn.Arn",
        tags: "capo_sagemaker_geospatial.types.tags.Tags",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.tag_resource_response.TagResourceResponse":
        """<p>The resource you want to tag.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource you want to tag.</p>
            tags (dict[str, str]): <p>Each tag consists of a key and a value.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.tag_resource

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_sagemaker_geospatial.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def untag_resource(
        self,
        *,
        resource_arn: "capo_sagemaker_geospatial.types.arn.Arn",
        tag_keys: "capo_sagemaker_geospatial.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> (
        "capo_sagemaker_geospatial.types.untag_resource_response.UntagResourceResponse"
    ):
        """<p>The resource you want to untag.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource you want to untag.</p>
            tag_keys (list[str]): <p>Keys of the tags you want to remove.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.untag_resource

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_sagemaker_geospatial.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_earth_observation_job(
        self,
        *,
        name: str,
        input_config: "capo_sagemaker_geospatial.types.input_config_input.InputConfigInput",
        job_config: "capo_sagemaker_geospatial.types.job_config_input.JobConfigInput",
        execution_role_arn: "capo_sagemaker_geospatial.types.execution_role_arn.ExecutionRoleArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        client_token: Optional[str] = None,
        kms_key_id: Optional["capo_sagemaker_geospatial.types.kms_key.KmsKey"] = None,
        tags: Optional["capo_sagemaker_geospatial.types.tags.Tags"] = None,
    ) -> "capo_sagemaker_geospatial.types.start_earth_observation_job_output.StartEarthObservationJobOutput":
        """<p>Use this operation to create an Earth observation job.</p>

        Args:
            name (str): <p>The name of the Earth Observation job.</p>
            client_token (str, optional): <p>A unique token that guarantees that the call to this API is idempotent.</p>
            kms_key_id (str, optional): <p>The Key Management Service key ID for server-side encryption.</p>
            input_config (capo_sagemaker_geospatial.types.input_config_input.InputConfigInput): <p>Input configuration information for the Earth Observation job.</p>
            job_config (capo_sagemaker_geospatial.types.job_config_input.JobConfigInput): <p>An object containing information about the job configuration.</p>
            execution_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role that you specified for the job.</p>
            tags (dict[str, str], optional): <p>Each tag consists of a key and a value.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>You have exceeded the service quota.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.start_earth_observation_job_input.StartEarthObservationJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.start_earth_observation_job_output.StartEarthObservationJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.start_earth_observation_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.start_earth_observation_job.async_start_earth_observation_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sagemaker_geospatial.types.start_earth_observation_job_input.StartEarthObservationJobInput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.start_earth_observation_job_input

            return capo_sagemaker_geospatial.types.start_earth_observation_job_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_sagemaker_geospatial.types.start_earth_observation_job_output.StartEarthObservationJobOutput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.start_earth_observation_job_output

            return capo_sagemaker_geospatial.types.start_earth_observation_job_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "StartEarthObservationJob",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_sagemaker_geospatial.types.start_earth_observation_job_input.StartEarthObservationJobInput = {
            "name": name,
            "input_config": input_config,
            "job_config": job_config,
            "execution_role_arn": execution_role_arn,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_earth_observation_job(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.earth_observation_job_arn.EarthObservationJobArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.get_earth_observation_job_output.GetEarthObservationJobOutput":
        """<p>Get the details for a previously initiated Earth Observation job.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the Earth Observation job.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.get_earth_observation_job_input.GetEarthObservationJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.get_earth_observation_job_output.GetEarthObservationJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.get_earth_observation_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.get_earth_observation_job.async_get_earth_observation_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_sagemaker_geospatial.types.get_earth_observation_job_output.GetEarthObservationJobOutput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.get_earth_observation_job_output

            return capo_sagemaker_geospatial.types.get_earth_observation_job_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetEarthObservationJob", redact_output=_redact_output),
        )
        input_: capo_sagemaker_geospatial.types.get_earth_observation_job_input.GetEarthObservationJobInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_earth_observation_job(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.earth_observation_job_arn.EarthObservationJobArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.delete_earth_observation_job_output.DeleteEarthObservationJobOutput":
        """<p>Use this operation to delete an Earth Observation job.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the Earth Observation job being deleted.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.delete_earth_observation_job_input.DeleteEarthObservationJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.delete_earth_observation_job_output.DeleteEarthObservationJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.delete_earth_observation_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.delete_earth_observation_job.async_delete_earth_observation_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEarthObservationJob")
        )
        input_: capo_sagemaker_geospatial.types.delete_earth_observation_job_input.DeleteEarthObservationJobInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_earth_observation_jobs(
        self,
        *,
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        status_equals: Optional[
            "capo_sagemaker_geospatial.types.earth_observation_job_status.EarthObservationJobStatus"
        ] = None,
        sort_order: Optional[
            "capo_sagemaker_geospatial.types.sort_order.SortOrder"
        ] = None,
        sort_by: Optional[str] = None,
        next_token: Optional[
            "capo_sagemaker_geospatial.types.next_token.NextToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_sagemaker_geospatial.types.list_earth_observation_job_output.ListEarthObservationJobOutput":
        """<p>Use this operation to get a list of the Earth Observation jobs associated with the calling Amazon Web Services account.</p>

        Args:
            status_equals (str, optional): <p>A filter that retrieves only jobs with a specific status.</p>
            sort_order (str, optional): <p>An optional value that specifies whether you want the results sorted in <code>Ascending</code> or <code>Descending</code> order.</p>
            sort_by (str, optional): <p>The parameter by which to sort the results.</p>
            next_token (str, optional): <p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>
            max_results (int, optional): <p>The total number of items to return.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.list_earth_observation_job_input.ListEarthObservationJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.list_earth_observation_job_output.ListEarthObservationJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.list_earth_observation_jobs

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.list_earth_observation_jobs.async_list_earth_observation_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sagemaker_geospatial.types.list_earth_observation_job_input.ListEarthObservationJobInput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.list_earth_observation_job_input

            return capo_sagemaker_geospatial.types.list_earth_observation_job_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_sagemaker_geospatial.types.list_earth_observation_job_output.ListEarthObservationJobOutput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.list_earth_observation_job_output

            return capo_sagemaker_geospatial.types.list_earth_observation_job_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListEarthObservationJobs",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_sagemaker_geospatial.types.list_earth_observation_job_input.ListEarthObservationJobInput = {}
        if status_equals is not None:
            input_["status_equals"] = status_equals
        if sort_order is not None:
            input_["sort_order"] = sort_order
        if sort_by is not None:
            input_["sort_by"] = sort_by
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

    async def iter_list_earth_observation_jobs(
        self,
        *,
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        status_equals: Optional[
            "capo_sagemaker_geospatial.types.earth_observation_job_status.EarthObservationJobStatus"
        ] = None,
        sort_order: Optional[
            "capo_sagemaker_geospatial.types.sort_order.SortOrder"
        ] = None,
        sort_by: Optional[str] = None,
        next_token: Optional[
            "capo_sagemaker_geospatial.types.next_token.NextToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_sagemaker_geospatial.types.list_earth_observation_job_output_config.ListEarthObservationJobOutputConfig]":
        _token = next_token
        while True:
            _response = await self.list_earth_observation_jobs(
                config_overrides=config_overrides,
                status_equals=status_equals,
                sort_order=sort_order,
                sort_by=sort_by,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("earth_observation_job_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def export_earth_observation_job(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.earth_observation_job_arn.EarthObservationJobArn",
        execution_role_arn: "capo_sagemaker_geospatial.types.execution_role_arn.ExecutionRoleArn",
        output_config: "capo_sagemaker_geospatial.types.output_config_input.OutputConfigInput",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        client_token: Optional[str] = None,
        export_source_images: Optional[bool] = None,
    ) -> "capo_sagemaker_geospatial.types.export_earth_observation_job_output.ExportEarthObservationJobOutput":
        """<p>Use this operation to export results of an Earth Observation job and optionally source images used as input to the EOJ to an Amazon S3 location.</p>

        Args:
            arn (str): <p>The input Amazon Resource Name (ARN) of the Earth Observation job being exported.</p>
            client_token (str, optional): <p>A unique token that guarantees that the call to this API is idempotent.</p>
            execution_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role that you specified for the job.</p>
            output_config (capo_sagemaker_geospatial.types.output_config_input.OutputConfigInput): <p>An object containing information about the output file.</p>
            export_source_images (bool, optional): <p>The source images provided to the Earth Observation job being exported.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>You have exceeded the service quota.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.export_earth_observation_job_input.ExportEarthObservationJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.export_earth_observation_job_output.ExportEarthObservationJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.export_earth_observation_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.export_earth_observation_job.async_export_earth_observation_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExportEarthObservationJob")
        )
        input_: capo_sagemaker_geospatial.types.export_earth_observation_job_input.ExportEarthObservationJobInput = {
            "arn": arn,
            "execution_role_arn": execution_role_arn,
            "output_config": output_config,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if export_source_images is not None:
            input_["export_source_images"] = export_source_images

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    @asynccontextmanager
    async def get_tile(
        self,
        *,
        x: int,
        y: int,
        z: int,
        image_assets: "capo_sagemaker_geospatial.types.string_list_input.StringListInput",
        target: "capo_sagemaker_geospatial.types.target_options.TargetOptions",
        arn: "capo_sagemaker_geospatial.types.earth_observation_job_arn.EarthObservationJobArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        image_mask: Optional[bool] = None,
        output_format: Optional[str] = None,
        time_range_filter: Optional[str] = None,
        property_filters: Optional[str] = None,
        output_data_type: Optional[
            "capo_sagemaker_geospatial.types.output_type.OutputType"
        ] = None,
        execution_role_arn: Optional[
            "capo_sagemaker_geospatial.types.execution_role_arn.ExecutionRoleArn"
        ] = None,
    ) -> (
        "AsyncGenerator[capo_sagemaker_geospatial.types.get_tile_output.GetTileOutput]"
    ):
        """<p>Gets a web mercator tile for the given Earth Observation job.</p>

        Args:
            x (int): <p>The x coordinate of the tile input.</p>
            y (int): <p>The y coordinate of the tile input.</p>
            z (int): <p>The z coordinate of the tile input.</p>
            image_assets (list[str]): <p>The particular assets or bands to tile.</p>
            target (str): <p>Determines what part of the Earth Observation job to tile. 'INPUT' or 'OUTPUT' are the valid options.</p>
            arn (str): <p>The Amazon Resource Name (ARN) of the tile operation.</p>
            image_mask (bool, optional): <p>Determines whether or not to return a valid data mask.</p>
            output_format (str, optional): <p>The data format of the output tile. The formats include .npy, .png and .jpg.</p>
            time_range_filter (str, optional): <p>Time range filter applied to imagery to find the images to tile.</p>
            property_filters (str, optional): <p>Property filters for the imagery to tile.</p>
            output_data_type (str, optional): <p>The output data type of the tile operation.</p>
            execution_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role that you specify.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.get_tile_input.GetTileInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.get_tile_output.GetTileOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.get_tile

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.get_tile.async_get_tile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_sagemaker_geospatial.types.get_tile_output.GetTileOutput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.get_tile_output

            return capo_sagemaker_geospatial.types.get_tile_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTile", redact_output=_redact_output)
        )
        input_: capo_sagemaker_geospatial.types.get_tile_input.GetTileInput = {
            "x": x,
            "y": y,
            "z": z,
            "image_assets": image_assets,
            "target": target,
            "arn": arn,
        }
        if image_mask is not None:
            input_["image_mask"] = image_mask
        if output_format is not None:
            input_["output_format"] = output_format
        if time_range_filter is not None:
            input_["time_range_filter"] = time_range_filter
        if property_filters is not None:
            input_["property_filters"] = property_filters
        if output_data_type is not None:
            input_["output_data_type"] = output_data_type
        if execution_role_arn is not None:
            input_["execution_role_arn"] = execution_role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        try:
            yield response.output
        finally:
            await response.response.aclose()

    async def stop_earth_observation_job(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.earth_observation_job_arn.EarthObservationJobArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.stop_earth_observation_job_output.StopEarthObservationJobOutput":
        """<p>Use this operation to stop an existing earth observation job.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the Earth Observation job being stopped.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.stop_earth_observation_job_input.StopEarthObservationJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.stop_earth_observation_job_output.StopEarthObservationJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.stop_earth_observation_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.stop_earth_observation_job.async_stop_earth_observation_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopEarthObservationJob")
        )
        input_: capo_sagemaker_geospatial.types.stop_earth_observation_job_input.StopEarthObservationJobInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_raster_data_collection(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.data_collection_arn.DataCollectionArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.get_raster_data_collection_output.GetRasterDataCollectionOutput":
        """<p>Use this operation to get details of a specific raster data collection.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the raster data collection.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.get_raster_data_collection_input.GetRasterDataCollectionInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.get_raster_data_collection_output.GetRasterDataCollectionOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.get_raster_data_collection

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.get_raster_data_collection.async_get_raster_data_collection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRasterDataCollection")
        )
        input_: capo_sagemaker_geospatial.types.get_raster_data_collection_input.GetRasterDataCollectionInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_raster_data_collections(
        self,
        *,
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        next_token: Optional[
            "capo_sagemaker_geospatial.types.next_token.NextToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_sagemaker_geospatial.types.list_raster_data_collections_output.ListRasterDataCollectionsOutput":
        """<p>Use this operation to get raster data collections.</p>

        Args:
            next_token (str, optional): <p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>
            max_results (int, optional): <p>The total number of items to return.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.list_raster_data_collections_input.ListRasterDataCollectionsInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.list_raster_data_collections_output.ListRasterDataCollectionsOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.list_raster_data_collections

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.list_raster_data_collections.async_list_raster_data_collections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sagemaker_geospatial.types.list_raster_data_collections_input.ListRasterDataCollectionsInput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.list_raster_data_collections_input

            return capo_sagemaker_geospatial.types.list_raster_data_collections_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_sagemaker_geospatial.types.list_raster_data_collections_output.ListRasterDataCollectionsOutput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.list_raster_data_collections_output

            return capo_sagemaker_geospatial.types.list_raster_data_collections_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListRasterDataCollections",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_sagemaker_geospatial.types.list_raster_data_collections_input.ListRasterDataCollectionsInput = {}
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

    async def iter_list_raster_data_collections(
        self,
        *,
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        next_token: Optional[
            "capo_sagemaker_geospatial.types.next_token.NextToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_sagemaker_geospatial.types.raster_data_collection_metadata.RasterDataCollectionMetadata]":
        _token = next_token
        while True:
            _response = await self.list_raster_data_collections(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("raster_data_collection_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def search_raster_data_collection(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.data_collection_arn.DataCollectionArn",
        raster_data_collection_query: "capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input.RasterDataCollectionQueryWithBandFilterInput",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        next_token: Optional[
            "capo_sagemaker_geospatial.types.next_token.NextToken"
        ] = None,
    ) -> "capo_sagemaker_geospatial.types.search_raster_data_collection_output.SearchRasterDataCollectionOutput":
        """<p>Allows you run image query on a specific raster data collection to get a list of the satellite imagery matching the selected filters.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the raster data collection.</p>
            raster_data_collection_query (capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input.RasterDataCollectionQueryWithBandFilterInput): <p>RasterDataCollectionQuery consisting of <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_AreaOfInterest.html">AreaOfInterest(AOI)</a>, <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_PropertyFilter.html">PropertyFilters</a> and <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_TimeRangeFilterInput.html">TimeRangeFilterInput</a> used in <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_SearchRasterDataCollection.html">SearchRasterDataCollection</a>.</p>
            next_token (str, optional): <p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.search_raster_data_collection_input.SearchRasterDataCollectionInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.search_raster_data_collection_output.SearchRasterDataCollectionOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.search_raster_data_collection

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.search_raster_data_collection.async_search_raster_data_collection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sagemaker_geospatial.types.search_raster_data_collection_input.SearchRasterDataCollectionInput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.search_raster_data_collection_input

            return capo_sagemaker_geospatial.types.search_raster_data_collection_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_sagemaker_geospatial.types.search_raster_data_collection_output.SearchRasterDataCollectionOutput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.search_raster_data_collection_output

            return capo_sagemaker_geospatial.types.search_raster_data_collection_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "SearchRasterDataCollection",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_sagemaker_geospatial.types.search_raster_data_collection_input.SearchRasterDataCollectionInput = {
            "arn": arn,
            "raster_data_collection_query": raster_data_collection_query,
        }
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_raster_data_collection(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.data_collection_arn.DataCollectionArn",
        raster_data_collection_query: "capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input.RasterDataCollectionQueryWithBandFilterInput",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        next_token: Optional[
            "capo_sagemaker_geospatial.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_sagemaker_geospatial.types.search_raster_data_collection_output.SearchRasterDataCollectionOutput]":
        _token = next_token
        while True:
            _response = await self.search_raster_data_collection(
                config_overrides=config_overrides,
                arn=arn,
                raster_data_collection_query=raster_data_collection_query,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_vector_enrichment_job(
        self,
        *,
        name: str,
        input_config: "capo_sagemaker_geospatial.types.vector_enrichment_job_input_config.VectorEnrichmentJobInputConfig",
        job_config: "capo_sagemaker_geospatial.types.vector_enrichment_job_config.VectorEnrichmentJobConfig",
        execution_role_arn: "capo_sagemaker_geospatial.types.execution_role_arn.ExecutionRoleArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        client_token: Optional[str] = None,
        kms_key_id: Optional["capo_sagemaker_geospatial.types.kms_key.KmsKey"] = None,
        tags: Optional["capo_sagemaker_geospatial.types.tags.Tags"] = None,
    ) -> "capo_sagemaker_geospatial.types.start_vector_enrichment_job_output.StartVectorEnrichmentJobOutput":
        """<p>Creates a Vector Enrichment job for the supplied job type. Currently, there are two supported job types: reverse geocoding and map matching.</p>

        Args:
            name (str): <p>The name of the Vector Enrichment job.</p>
            client_token (str, optional): <p>A unique token that guarantees that the call to this API is idempotent.</p>
            kms_key_id (str, optional): <p>The Key Management Service key ID for server-side encryption.</p>
            input_config (capo_sagemaker_geospatial.types.vector_enrichment_job_input_config.VectorEnrichmentJobInputConfig): <p>Input configuration information for the Vector Enrichment job.</p>
            job_config (capo_sagemaker_geospatial.types.vector_enrichment_job_config.VectorEnrichmentJobConfig): <p>An object containing information about the job configuration.</p>
            execution_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role that you specified for the job.</p>
            tags (dict[str, str], optional): <p>Each tag consists of a key and a value.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>You have exceeded the service quota.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.start_vector_enrichment_job_input.StartVectorEnrichmentJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.start_vector_enrichment_job_output.StartVectorEnrichmentJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.start_vector_enrichment_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.start_vector_enrichment_job.async_start_vector_enrichment_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartVectorEnrichmentJob")
        )
        input_: capo_sagemaker_geospatial.types.start_vector_enrichment_job_input.StartVectorEnrichmentJobInput = {
            "name": name,
            "input_config": input_config,
            "job_config": job_config,
            "execution_role_arn": execution_role_arn,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vector_enrichment_job(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.vector_enrichment_job_arn.VectorEnrichmentJobArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.get_vector_enrichment_job_output.GetVectorEnrichmentJobOutput":
        """<p>Retrieves details of a Vector Enrichment Job for a given job Amazon Resource Name (ARN).</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the Vector Enrichment job.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.get_vector_enrichment_job_input.GetVectorEnrichmentJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.get_vector_enrichment_job_output.GetVectorEnrichmentJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.get_vector_enrichment_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.get_vector_enrichment_job.async_get_vector_enrichment_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVectorEnrichmentJob")
        )
        input_: capo_sagemaker_geospatial.types.get_vector_enrichment_job_input.GetVectorEnrichmentJobInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vector_enrichment_job(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.vector_enrichment_job_arn.VectorEnrichmentJobArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.delete_vector_enrichment_job_output.DeleteVectorEnrichmentJobOutput":
        """<p>Use this operation to delete a Vector Enrichment job.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the Vector Enrichment job being deleted.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.delete_vector_enrichment_job_input.DeleteVectorEnrichmentJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.delete_vector_enrichment_job_output.DeleteVectorEnrichmentJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.delete_vector_enrichment_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.delete_vector_enrichment_job.async_delete_vector_enrichment_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVectorEnrichmentJob")
        )
        input_: capo_sagemaker_geospatial.types.delete_vector_enrichment_job_input.DeleteVectorEnrichmentJobInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_vector_enrichment_jobs(
        self,
        *,
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        status_equals: Optional[str] = None,
        sort_order: Optional[
            "capo_sagemaker_geospatial.types.sort_order.SortOrder"
        ] = None,
        sort_by: Optional[str] = None,
        next_token: Optional[
            "capo_sagemaker_geospatial.types.next_token.NextToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_sagemaker_geospatial.types.list_vector_enrichment_job_output.ListVectorEnrichmentJobOutput":
        """<p>Retrieves a list of vector enrichment jobs.</p>

        Args:
            status_equals (str, optional): <p>A filter that retrieves only jobs with a specific status.</p>
            sort_order (str, optional): <p>An optional value that specifies whether you want the results sorted in <code>Ascending</code> or <code>Descending</code> order.</p>
            sort_by (str, optional): <p>The parameter by which to sort the results.</p>
            next_token (str, optional): <p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>
            max_results (int, optional): <p>The maximum number of items to return.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.list_vector_enrichment_job_input.ListVectorEnrichmentJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.list_vector_enrichment_job_output.ListVectorEnrichmentJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.list_vector_enrichment_jobs

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.list_vector_enrichment_jobs.async_list_vector_enrichment_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sagemaker_geospatial.types.list_vector_enrichment_job_input.ListVectorEnrichmentJobInput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.list_vector_enrichment_job_input

            return capo_sagemaker_geospatial.types.list_vector_enrichment_job_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_sagemaker_geospatial.types.list_vector_enrichment_job_output.ListVectorEnrichmentJobOutput",
        ) -> dict[str, Any]:
            import capo_sagemaker_geospatial.types.list_vector_enrichment_job_output

            return capo_sagemaker_geospatial.types.list_vector_enrichment_job_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListVectorEnrichmentJobs",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_sagemaker_geospatial.types.list_vector_enrichment_job_input.ListVectorEnrichmentJobInput = {}
        if status_equals is not None:
            input_["status_equals"] = status_equals
        if sort_order is not None:
            input_["sort_order"] = sort_order
        if sort_by is not None:
            input_["sort_by"] = sort_by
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

    async def iter_list_vector_enrichment_jobs(
        self,
        *,
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        status_equals: Optional[str] = None,
        sort_order: Optional[
            "capo_sagemaker_geospatial.types.sort_order.SortOrder"
        ] = None,
        sort_by: Optional[str] = None,
        next_token: Optional[
            "capo_sagemaker_geospatial.types.next_token.NextToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_sagemaker_geospatial.types.list_vector_enrichment_job_output_config.ListVectorEnrichmentJobOutputConfig]":
        _token = next_token
        while True:
            _response = await self.list_vector_enrichment_jobs(
                config_overrides=config_overrides,
                status_equals=status_equals,
                sort_order=sort_order,
                sort_by=sort_by,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("vector_enrichment_job_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def export_vector_enrichment_job(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.vector_enrichment_job_arn.VectorEnrichmentJobArn",
        execution_role_arn: "capo_sagemaker_geospatial.types.execution_role_arn.ExecutionRoleArn",
        output_config: "capo_sagemaker_geospatial.types.export_vector_enrichment_job_output_config.ExportVectorEnrichmentJobOutputConfig",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
        client_token: Optional[str] = None,
    ) -> "capo_sagemaker_geospatial.types.export_vector_enrichment_job_output.ExportVectorEnrichmentJobOutput":
        """<p>Use this operation to copy results of a Vector Enrichment job to an Amazon S3 location.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the Vector Enrichment job.</p>
            client_token (str, optional): <p>A unique token that guarantees that the call to this API is idempotent.</p>
            execution_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM rolewith permission to upload to the location in OutputConfig.</p>
            output_config (capo_sagemaker_geospatial.types.export_vector_enrichment_job_output_config.ExportVectorEnrichmentJobOutputConfig): <p>Output location information for exporting Vector Enrichment Job results. </p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>You have exceeded the service quota.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.export_vector_enrichment_job_input.ExportVectorEnrichmentJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.export_vector_enrichment_job_output.ExportVectorEnrichmentJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.export_vector_enrichment_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.export_vector_enrichment_job.async_export_vector_enrichment_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExportVectorEnrichmentJob")
        )
        input_: capo_sagemaker_geospatial.types.export_vector_enrichment_job_input.ExportVectorEnrichmentJobInput = {
            "arn": arn,
            "execution_role_arn": execution_role_arn,
            "output_config": output_config,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_vector_enrichment_job(
        self,
        *,
        arn: "capo_sagemaker_geospatial.types.vector_enrichment_job_arn.VectorEnrichmentJobArn",
        config_overrides: Optional[AsyncSageMakerGeospatialClientConfig] = None,
    ) -> "capo_sagemaker_geospatial.types.stop_vector_enrichment_job_output.StopVectorEnrichmentJobOutput":
        """<p>Stops the Vector Enrichment job for a given job ARN.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the Vector Enrichment job.</p>

        Raises:
            capo_sagemaker_geospatial.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_sagemaker_geospatial.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_sagemaker_geospatial.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_sagemaker_geospatial.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource which does not exist.</p>
            capo_sagemaker_geospatial.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_sagemaker_geospatial.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_sagemaker_geospatial.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_geospatial.types.stop_vector_enrichment_job_input.StopVectorEnrichmentJobInput]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_geospatial.types.stop_vector_enrichment_job_output.StopVectorEnrichmentJobOutput"
        ]:
            import capo_sagemaker_geospatial._operations.sage_maker_geospatial.stop_vector_enrichment_job

            (
                output,
                http_response,
            ) = await capo_sagemaker_geospatial._operations.sage_maker_geospatial.stop_vector_enrichment_job.async_stop_vector_enrichment_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopVectorEnrichmentJob")
        )
        input_: capo_sagemaker_geospatial.types.stop_vector_enrichment_job_input.StopVectorEnrichmentJobInput = {
            "arn": arn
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
