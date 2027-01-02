"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#SageMakerMetricsService``."""

import warnings
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_sagemaker_metrics._auth._signers
import capo_sagemaker_metrics._auth._sigv4
from capo_sagemaker_metrics._auth._identity import Credentials
from capo_sagemaker_metrics._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_sagemaker_metrics._auth._zapros_handler import AuthMiddleware
from capo_sagemaker_metrics._services._aws_config import aaws_config
from capo_sagemaker_metrics._services._pipeline import (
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
    import capo_sagemaker_metrics.types.batch_get_metrics_request
    import capo_sagemaker_metrics.types.batch_get_metrics_response
    import capo_sagemaker_metrics.types.batch_put_metrics_request
    import capo_sagemaker_metrics.types.batch_put_metrics_response
    import capo_sagemaker_metrics.types.experiment_entity_name
    import capo_sagemaker_metrics.types.metric_query_list
    import capo_sagemaker_metrics.types.raw_metric_data_list


class AsyncSageMakerMetricsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncSageMakerMetricsClient:
    """A client for the ``SageMakerMetrics`` service.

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
        self._config = AsyncSageMakerMetricsClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncSageMakerMetricsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncSageMakerMetricsClientConfig = config_overrides or {}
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

    async def batch_get_metrics(
        self,
        *,
        config_overrides: Optional[AsyncSageMakerMetricsClientConfig] = None,
        metric_queries: Optional[
            "capo_sagemaker_metrics.types.metric_query_list.MetricQueryList"
        ] = None,
    ) -> "capo_sagemaker_metrics.types.batch_get_metrics_response.BatchGetMetricsResponse":
        """<p>Used to retrieve training metrics from SageMaker.</p>

        Args:
            metric_queries (list[capo_sagemaker_metrics.types.metric_query.MetricQuery], optional): <p>Queries made to retrieve training metrics from SageMaker.</p>

        Raises:
            capo_sagemaker_metrics.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_metrics.types.batch_get_metrics_request.BatchGetMetricsRequest]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_metrics.types.batch_get_metrics_response.BatchGetMetricsResponse"
        ]:
            import capo_sagemaker_metrics._operations.sage_maker_metrics_service.batch_get_metrics

            (
                output,
                http_response,
            ) = await capo_sagemaker_metrics._operations.sage_maker_metrics_service.batch_get_metrics.async_batch_get_metrics(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetMetrics")
        )
        input_: capo_sagemaker_metrics.types.batch_get_metrics_request.BatchGetMetricsRequest = {}
        if metric_queries is not None:
            input_["metric_queries"] = metric_queries

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_put_metrics(
        self,
        *,
        config_overrides: Optional[AsyncSageMakerMetricsClientConfig] = None,
        trial_component_name: Optional[
            "capo_sagemaker_metrics.types.experiment_entity_name.ExperimentEntityName"
        ] = None,
        metric_data: Optional[
            "capo_sagemaker_metrics.types.raw_metric_data_list.RawMetricDataList"
        ] = None,
    ) -> "capo_sagemaker_metrics.types.batch_put_metrics_response.BatchPutMetricsResponse":
        """<p>Used to ingest training metrics into SageMaker. These metrics can be visualized in SageMaker Studio. </p>

        Args:
            trial_component_name (str, optional): <p>The name of the Trial Component to associate with the metrics. The Trial Component name must be entirely lowercase.</p>
            metric_data (list[capo_sagemaker_metrics.types.raw_metric_data.RawMetricData], optional): <p>A list of raw metric values to put.</p>

        Raises:
            capo_sagemaker_metrics.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sagemaker_metrics.types.batch_put_metrics_request.BatchPutMetricsRequest]",
        ) -> AsyncOperationResponse[
            "capo_sagemaker_metrics.types.batch_put_metrics_response.BatchPutMetricsResponse"
        ]:
            import capo_sagemaker_metrics._operations.sage_maker_metrics_service.batch_put_metrics

            (
                output,
                http_response,
            ) = await capo_sagemaker_metrics._operations.sage_maker_metrics_service.batch_put_metrics.async_batch_put_metrics(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchPutMetrics")
        )
        input_: capo_sagemaker_metrics.types.batch_put_metrics_request.BatchPutMetricsRequest = {}
        if trial_component_name is not None:
            input_["trial_component_name"] = trial_component_name
        if metric_data is not None:
            input_["metric_data"] = metric_data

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
