"""Generated from Smithy shape ``com.amazonaws.mediatailor#MediaTailor``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_mediatailor._auth._signers
import capo_mediatailor._auth._sigv4
from capo_mediatailor._auth._identity import Credentials
from capo_mediatailor._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_mediatailor._auth._zapros_handler import AuthMiddleware
from capo_mediatailor._pagination import resolve_path as _resolve_path
from capo_mediatailor._resources.media_tailor.channel_resource import (
    AsyncChannelResource,
)
from capo_mediatailor._resources.media_tailor.function_resource import (
    AsyncFunctionResource,
)
from capo_mediatailor._resources.media_tailor.live_source_resource import (
    AsyncLiveSourceResource,
)
from capo_mediatailor._resources.media_tailor.playback_configuration_resource import (
    AsyncPlaybackConfigurationResource,
)
from capo_mediatailor._resources.media_tailor.prefetch_schedule_resource import (
    AsyncPrefetchScheduleResource,
)
from capo_mediatailor._resources.media_tailor.source_location_resource import (
    AsyncSourceLocationResource,
)
from capo_mediatailor._resources.media_tailor.vod_source_resource import (
    AsyncVodSourceResource,
)
from capo_mediatailor._services._aws_config import aaws_config
from capo_mediatailor._services._pipeline import (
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
    import capo_mediatailor.types.__integer
    import capo_mediatailor.types.__integer_min1
    import capo_mediatailor.types.__integer_min1_max100
    import capo_mediatailor.types.__list_of__string
    import capo_mediatailor.types.__list_of_ad_break
    import capo_mediatailor.types.__list_of_audience_media
    import capo_mediatailor.types.__list_of_logging_strategies
    import capo_mediatailor.types.__list_of_segment_delivery_configuration
    import capo_mediatailor.types.__map_of__string
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.access_configuration
    import capo_mediatailor.types.ad_conditioning_configuration
    import capo_mediatailor.types.ad_decision_server_configuration
    import capo_mediatailor.types.ads_interaction_log
    import capo_mediatailor.types.ads_personalization_concurrency
    import capo_mediatailor.types.ads_personalization_timeouts
    import capo_mediatailor.types.alert
    import capo_mediatailor.types.audiences
    import capo_mediatailor.types.avail_suppression
    import capo_mediatailor.types.aws_service_request_configuration
    import capo_mediatailor.types.beaconing_configuration
    import capo_mediatailor.types.bumper
    import capo_mediatailor.types.cdn_configuration
    import capo_mediatailor.types.channel
    import capo_mediatailor.types.concurrent_executor_configuration
    import capo_mediatailor.types.configuration_aliases_request
    import capo_mediatailor.types.configure_logs_for_channel_request
    import capo_mediatailor.types.configure_logs_for_channel_response
    import capo_mediatailor.types.configure_logs_for_playback_configuration_request
    import capo_mediatailor.types.configure_logs_for_playback_configuration_response
    import capo_mediatailor.types.create_channel_request
    import capo_mediatailor.types.create_channel_response
    import capo_mediatailor.types.create_live_source_request
    import capo_mediatailor.types.create_live_source_response
    import capo_mediatailor.types.create_prefetch_schedule_request
    import capo_mediatailor.types.create_prefetch_schedule_response
    import capo_mediatailor.types.create_program_request
    import capo_mediatailor.types.create_program_response
    import capo_mediatailor.types.create_source_location_request
    import capo_mediatailor.types.create_source_location_response
    import capo_mediatailor.types.create_vod_source_request
    import capo_mediatailor.types.create_vod_source_response
    import capo_mediatailor.types.custom_output_configuration
    import capo_mediatailor.types.dash_configuration_for_put
    import capo_mediatailor.types.dash_node_processor_configuration
    import capo_mediatailor.types.default_segment_delivery_configuration
    import capo_mediatailor.types.delete_channel_policy_request
    import capo_mediatailor.types.delete_channel_policy_response
    import capo_mediatailor.types.delete_channel_request
    import capo_mediatailor.types.delete_channel_response
    import capo_mediatailor.types.delete_function_request
    import capo_mediatailor.types.delete_function_response
    import capo_mediatailor.types.delete_live_source_request
    import capo_mediatailor.types.delete_live_source_response
    import capo_mediatailor.types.delete_playback_configuration_request
    import capo_mediatailor.types.delete_playback_configuration_response
    import capo_mediatailor.types.delete_prefetch_schedule_request
    import capo_mediatailor.types.delete_prefetch_schedule_response
    import capo_mediatailor.types.delete_program_request
    import capo_mediatailor.types.delete_program_response
    import capo_mediatailor.types.delete_source_location_request
    import capo_mediatailor.types.delete_source_location_response
    import capo_mediatailor.types.delete_vod_source_request
    import capo_mediatailor.types.delete_vod_source_response
    import capo_mediatailor.types.describe_channel_request
    import capo_mediatailor.types.describe_channel_response
    import capo_mediatailor.types.describe_live_source_request
    import capo_mediatailor.types.describe_live_source_response
    import capo_mediatailor.types.describe_program_request
    import capo_mediatailor.types.describe_program_response
    import capo_mediatailor.types.describe_source_location_request
    import capo_mediatailor.types.describe_source_location_response
    import capo_mediatailor.types.describe_vod_source_request
    import capo_mediatailor.types.describe_vod_source_response
    import capo_mediatailor.types.function
    import capo_mediatailor.types.function_mapping
    import capo_mediatailor.types.function_type
    import capo_mediatailor.types.get_channel_policy_request
    import capo_mediatailor.types.get_channel_policy_response
    import capo_mediatailor.types.get_channel_schedule_request
    import capo_mediatailor.types.get_channel_schedule_response
    import capo_mediatailor.types.get_function_request
    import capo_mediatailor.types.get_function_response
    import capo_mediatailor.types.get_playback_configuration_request
    import capo_mediatailor.types.get_playback_configuration_response
    import capo_mediatailor.types.get_prefetch_schedule_request
    import capo_mediatailor.types.get_prefetch_schedule_response
    import capo_mediatailor.types.hls_tag_processor_configuration
    import capo_mediatailor.types.http_configuration
    import capo_mediatailor.types.http_package_configurations
    import capo_mediatailor.types.http_request_configuration
    import capo_mediatailor.types.insertion_mode
    import capo_mediatailor.types.list_alerts_request
    import capo_mediatailor.types.list_alerts_response
    import capo_mediatailor.types.list_channels_request
    import capo_mediatailor.types.list_channels_response
    import capo_mediatailor.types.list_functions_request
    import capo_mediatailor.types.list_functions_response
    import capo_mediatailor.types.list_live_sources_request
    import capo_mediatailor.types.list_live_sources_response
    import capo_mediatailor.types.list_playback_configurations_request
    import capo_mediatailor.types.list_playback_configurations_response
    import capo_mediatailor.types.list_prefetch_schedule_type
    import capo_mediatailor.types.list_prefetch_schedules_request
    import capo_mediatailor.types.list_prefetch_schedules_response
    import capo_mediatailor.types.list_source_locations_request
    import capo_mediatailor.types.list_source_locations_response
    import capo_mediatailor.types.list_tags_for_resource_request
    import capo_mediatailor.types.list_tags_for_resource_response
    import capo_mediatailor.types.list_vod_sources_request
    import capo_mediatailor.types.list_vod_sources_response
    import capo_mediatailor.types.live_pre_roll_configuration
    import capo_mediatailor.types.live_source
    import capo_mediatailor.types.log_types
    import capo_mediatailor.types.manifest_processing_rules
    import capo_mediatailor.types.manifest_service_interaction_log
    import capo_mediatailor.types.max_results
    import capo_mediatailor.types.playback_configuration
    import capo_mediatailor.types.playback_mode
    import capo_mediatailor.types.prefetch_consumption
    import capo_mediatailor.types.prefetch_retrieval
    import capo_mediatailor.types.prefetch_schedule
    import capo_mediatailor.types.prefetch_schedule_type
    import capo_mediatailor.types.put_channel_policy_request
    import capo_mediatailor.types.put_channel_policy_response
    import capo_mediatailor.types.put_function_request
    import capo_mediatailor.types.put_function_response
    import capo_mediatailor.types.put_playback_configuration_request
    import capo_mediatailor.types.put_playback_configuration_response
    import capo_mediatailor.types.recurring_prefetch_configuration
    import capo_mediatailor.types.request_outputs
    import capo_mediatailor.types.schedule_configuration
    import capo_mediatailor.types.schedule_entry
    import capo_mediatailor.types.scte35_markers
    import capo_mediatailor.types.sequential_executor_configuration
    import capo_mediatailor.types.slate_source
    import capo_mediatailor.types.source_location
    import capo_mediatailor.types.start_channel_request
    import capo_mediatailor.types.start_channel_response
    import capo_mediatailor.types.stop_channel_request
    import capo_mediatailor.types.stop_channel_response
    import capo_mediatailor.types.tag_resource_request
    import capo_mediatailor.types.tier
    import capo_mediatailor.types.time_shift_configuration
    import capo_mediatailor.types.untag_resource_request
    import capo_mediatailor.types.update_channel_request
    import capo_mediatailor.types.update_channel_response
    import capo_mediatailor.types.update_live_source_request
    import capo_mediatailor.types.update_live_source_response
    import capo_mediatailor.types.update_program_request
    import capo_mediatailor.types.update_program_response
    import capo_mediatailor.types.update_program_schedule_configuration
    import capo_mediatailor.types.update_source_location_request
    import capo_mediatailor.types.update_source_location_response
    import capo_mediatailor.types.update_vod_source_request
    import capo_mediatailor.types.update_vod_source_response
    import capo_mediatailor.types.vast_request_configuration
    import capo_mediatailor.types.vod_source
    import capo_mediatailor.types.yield_optimization_configuration


class AsyncMediaTailorClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncMediaTailorClient:
    """A client for the ``MediaTailor`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        region: The value of the ``AWS::Region`` endpoint parameter.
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
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        region: str | None = None,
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
        self._config = AsyncMediaTailorClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.channel_resource = AsyncChannelResource(self)
        self.function_resource = AsyncFunctionResource(self)
        self.live_source_resource = AsyncLiveSourceResource(self)
        self.playback_configuration_resource = AsyncPlaybackConfigurationResource(self)
        self.prefetch_schedule_resource = AsyncPrefetchScheduleResource(self)
        self.source_location_resource = AsyncSourceLocationResource(self)
        self.vod_source_resource = AsyncVodSourceResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncMediaTailorClientConfig = config_overrides or {}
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
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def configure_logs_for_playback_configuration(
        self,
        *,
        percent_enabled: "capo_mediatailor.types.__integer.__integer",
        playback_configuration_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        enabled_logging_strategies: Optional[
            "capo_mediatailor.types.__list_of_logging_strategies.__listOfLoggingStrategies"
        ] = None,
        ads_interaction_log: Optional[
            "capo_mediatailor.types.ads_interaction_log.AdsInteractionLog"
        ] = None,
        manifest_service_interaction_log: Optional[
            "capo_mediatailor.types.manifest_service_interaction_log.ManifestServiceInteractionLog"
        ] = None,
    ) -> "capo_mediatailor.types.configure_logs_for_playback_configuration_response.ConfigureLogsForPlaybackConfigurationResponse":
        """<p>Defines where AWS Elemental MediaTailor sends logs for the playback configuration.</p>

        Args:
            percent_enabled (int): <p>The percentage of session logs that MediaTailor sends to your CloudWatch Logs account. For example, if your playback configuration has 1000 sessions and percentEnabled is set to <code>60</code>, MediaTailor sends logs for 600 of the sessions to CloudWatch Logs. MediaTailor decides at random which of the playback configuration sessions to send logs for. If you want to view logs for a specific session, you can use the <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/debug-log-mode.html">debug log mode</a>.</p> <p>Valid values: <code>0</code> - <code>100</code> </p>
            playback_configuration_name (str): <p>The name of the playback configuration.</p>
            enabled_logging_strategies (list[capo_mediatailor.types.logging_strategy.LoggingStrategy], optional): <p>The method used for collecting logs from AWS Elemental MediaTailor. To configure MediaTailor to send logs directly to Amazon CloudWatch Logs, choose <code>LEGACY_CLOUDWATCH</code>. To configure MediaTailor to send logs to CloudWatch, which then vends the logs to your destination of choice, choose <code>VENDED_LOGS</code>. Supported destinations are CloudWatch Logs log group, Amazon S3 bucket, and Amazon Data Firehose stream.</p> <p>To use vended logs, you must configure the delivery destination in Amazon CloudWatch, as described in <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html#AWS-vended-logs-permissions-V2">Enable logging from AWS services, Logging that requires additional permissions [V2]</a>.</p>
            ads_interaction_log (capo_mediatailor.types.ads_interaction_log.AdsInteractionLog, optional): <p>The event types that MediaTailor emits in logs for interactions with the ADS.</p>
            manifest_service_interaction_log (capo_mediatailor.types.manifest_service_interaction_log.ManifestServiceInteractionLog, optional): <p>The event types that MediaTailor emits in logs for interactions with the origin server.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.configure_logs_for_playback_configuration_request.ConfigureLogsForPlaybackConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.configure_logs_for_playback_configuration_response.ConfigureLogsForPlaybackConfigurationResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.configure_logs_for_playback_configuration

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.configure_logs_for_playback_configuration.async_configure_logs_for_playback_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ConfigureLogsForPlaybackConfiguration")
        )
        input_: capo_mediatailor.types.configure_logs_for_playback_configuration_request.ConfigureLogsForPlaybackConfigurationRequest = {
            "percent_enabled": percent_enabled,
            "playback_configuration_name": playback_configuration_name,
        }
        if enabled_logging_strategies is not None:
            input_["enabled_logging_strategies"] = enabled_logging_strategies
        if ads_interaction_log is not None:
            input_["ads_interaction_log"] = ads_interaction_log
        if manifest_service_interaction_log is not None:
            input_["manifest_service_interaction_log"] = (
                manifest_service_interaction_log
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_alerts(
        self,
        *,
        resource_arn: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.list_alerts_response.ListAlertsResponse":
        """<p>Lists the alerts that are associated with a MediaTailor channel assembly resource.</p>

        Args:
            max_results (int, optional): <p>The maximum number of alerts that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> alerts, use the value of <code>NextToken</code> in the response to get the next page of results.</p> <p>The default value is 100. MediaTailor uses DynamoDB-based pagination, which means that a response might contain fewer than <code>MaxResults</code> items, including 0 items, even when more results are available. To retrieve all results, you must continue making requests using the <code>NextToken</code> value from each response until the response no longer includes a <code>NextToken</code> value.</p>
            next_token (str, optional): <p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p> <p>For the first <code>ListAlerts</code> request, omit this value. For subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request. Continue making requests until the response no longer includes a <code>NextToken</code> value, which indicates that all results have been retrieved.</p>
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_alerts_request.ListAlertsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_alerts_response.ListAlertsResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_alerts

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_alerts.async_list_alerts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAlerts")
        )
        input_: capo_mediatailor.types.list_alerts_request.ListAlertsRequest = {
            "resource_arn": resource_arn
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_alerts(
        self,
        *,
        resource_arn: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.alert.Alert]":
        _token = next_token
        while True:
            _response = await self.list_alerts(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                resource_arn=resource_arn,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>A list of tags that are associated with this resource. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) associated with this resource.</p>

        Raises:
            capo_mediatailor.errors.bad_request_exception.BadRequestException: <p>A request contains unexpected data.</p>
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_mediatailor.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: "capo_mediatailor.types.__string.__string",
        tags: "capo_mediatailor.types.__map_of__string.__mapOf__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> None:
        """<p>The resource to tag. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) associated with the resource.</p>
            tags (dict[str, str]): <p>The tags to assign to the resource. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>

        Raises:
            capo_mediatailor.errors.bad_request_exception.BadRequestException: <p>A request contains unexpected data.</p>
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_mediatailor._operations.media_tailor.tag_resource

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_mediatailor.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_mediatailor.types.__string.__string",
        tag_keys: "capo_mediatailor.types.__list_of__string.__listOf__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> None:
        """<p>The resource to untag.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to untag.</p>
            tag_keys (list[str]): <p>The tag keys associated with the resource.</p>

        Raises:
            capo_mediatailor.errors.bad_request_exception.BadRequestException: <p>A request contains unexpected data.</p>
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_mediatailor._operations.media_tailor.untag_resource

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_mediatailor.types.untag_resource_request.UntagResourceRequest = {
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

    async def create_channel(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        outputs: "capo_mediatailor.types.request_outputs.RequestOutputs",
        playback_mode: "capo_mediatailor.types.playback_mode.PlaybackMode",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        filler_slate: Optional[
            "capo_mediatailor.types.slate_source.SlateSource"
        ] = None,
        tags: Optional[
            "capo_mediatailor.types.__map_of__string.__mapOf__string"
        ] = None,
        tier: Optional["capo_mediatailor.types.tier.Tier"] = None,
        time_shift_configuration: Optional[
            "capo_mediatailor.types.time_shift_configuration.TimeShiftConfiguration"
        ] = None,
        audiences: Optional["capo_mediatailor.types.audiences.Audiences"] = None,
    ) -> "capo_mediatailor.types.create_channel_response.CreateChannelResponse":
        """<p>Creates a channel. For information about MediaTailor channels, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-channels.html">Working with channels</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            channel_name (str): <p>The name of the channel.</p>
            filler_slate (capo_mediatailor.types.slate_source.SlateSource, optional): <p>The slate used to fill gaps between programs in the schedule. You must configure filler slate if your channel uses the <code>LINEAR</code> <code>PlaybackMode</code>. MediaTailor doesn't support filler slate for channels using the <code>LOOP</code> <code>PlaybackMode</code>.</p>
            outputs (list[capo_mediatailor.types.request_output_item.RequestOutputItem]): <p>The channel's output properties.</p>
            playback_mode (capo_mediatailor.types.playback_mode.PlaybackMode): <p>The type of playback mode to use for this channel.</p> <p> <code>LINEAR</code> - The programs in the schedule play once back-to-back in the schedule.</p> <p> <code>LOOP</code> - The programs in the schedule play back-to-back in an endless loop. When the last program in the schedule stops playing, playback loops back to the first program in the schedule.</p>
            tags (dict[str, str], optional): <p>The tags to assign to the channel. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>
            tier (capo_mediatailor.types.tier.Tier, optional): <p>The tier of the channel.</p>
            time_shift_configuration (capo_mediatailor.types.time_shift_configuration.TimeShiftConfiguration, optional): <p> The time-shifted viewing configuration you want to associate to the channel. </p>
            audiences (list[str], optional): <p>The list of audiences defined in channel.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.create_channel_request.CreateChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.create_channel_response.CreateChannelResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.create_channel

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.create_channel.async_create_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateChannel")
        )
        input_: capo_mediatailor.types.create_channel_request.CreateChannelRequest = {
            "channel_name": channel_name,
            "outputs": outputs,
            "playback_mode": playback_mode,
        }
        if filler_slate is not None:
            input_["filler_slate"] = filler_slate
        if tags is not None:
            input_["tags"] = tags
        if tier is not None:
            input_["tier"] = tier
        if time_shift_configuration is not None:
            input_["time_shift_configuration"] = time_shift_configuration
        if audiences is not None:
            input_["audiences"] = audiences

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_channel(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.describe_channel_response.DescribeChannelResponse":
        """<p>Describes a channel. For information about MediaTailor channels, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-channels.html">Working with channels</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            channel_name (str): <p>The name of the channel.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.describe_channel_request.DescribeChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.describe_channel_response.DescribeChannelResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.describe_channel

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.describe_channel.async_describe_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeChannel")
        )
        input_: capo_mediatailor.types.describe_channel_request.DescribeChannelRequest = {
            "channel_name": channel_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_channel(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        outputs: "capo_mediatailor.types.request_outputs.RequestOutputs",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        filler_slate: Optional[
            "capo_mediatailor.types.slate_source.SlateSource"
        ] = None,
        time_shift_configuration: Optional[
            "capo_mediatailor.types.time_shift_configuration.TimeShiftConfiguration"
        ] = None,
        audiences: Optional["capo_mediatailor.types.audiences.Audiences"] = None,
    ) -> "capo_mediatailor.types.update_channel_response.UpdateChannelResponse":
        """<p>Updates a channel. For information about MediaTailor channels, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-channels.html">Working with channels</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            channel_name (str): <p>The name of the channel.</p>
            filler_slate (capo_mediatailor.types.slate_source.SlateSource, optional): <p>The slate used to fill gaps between programs in the schedule. You must configure filler slate if your channel uses the <code>LINEAR</code> <code>PlaybackMode</code>. MediaTailor doesn't support filler slate for channels using the <code>LOOP</code> <code>PlaybackMode</code>.</p>
            outputs (list[capo_mediatailor.types.request_output_item.RequestOutputItem]): <p>The channel's output properties.</p>
            time_shift_configuration (capo_mediatailor.types.time_shift_configuration.TimeShiftConfiguration, optional): <p> The time-shifted viewing configuration you want to associate to the channel. </p>
            audiences (list[str], optional): <p>The list of audiences defined in channel.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.update_channel_request.UpdateChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.update_channel_response.UpdateChannelResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.update_channel

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.update_channel.async_update_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateChannel")
        )
        input_: capo_mediatailor.types.update_channel_request.UpdateChannelRequest = {
            "channel_name": channel_name,
            "outputs": outputs,
        }
        if filler_slate is not None:
            input_["filler_slate"] = filler_slate
        if time_shift_configuration is not None:
            input_["time_shift_configuration"] = time_shift_configuration
        if audiences is not None:
            input_["audiences"] = audiences

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_channel(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_channel_response.DeleteChannelResponse":
        """<p>Deletes a channel. For information about MediaTailor channels, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-channels.html">Working with channels</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            channel_name (str): <p>The name of the channel.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_channel_request.DeleteChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_channel_response.DeleteChannelResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_channel

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_channel.async_delete_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteChannel")
        )
        input_: capo_mediatailor.types.delete_channel_request.DeleteChannelRequest = {
            "channel_name": channel_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_channels(
        self,
        *,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.list_channels_response.ListChannelsResponse":
        """<p>Retrieves information about the channels that are associated with the current AWS account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of channels that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> channels, use the value of <code>NextToken</code> in the response to get the next page of results.</p> <p>The default value is 100. MediaTailor uses DynamoDB-based pagination, which means that a response might contain fewer than <code>MaxResults</code> items, including 0 items, even when more results are available. To retrieve all results, you must continue making requests using the <code>NextToken</code> value from each response until the response no longer includes a <code>NextToken</code> value.</p>
            next_token (str, optional): <p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p> <p>For the first <code>ListChannels</code> request, omit this value. For subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request. Continue making requests until the response no longer includes a <code>NextToken</code> value, which indicates that all results have been retrieved.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_channels_request.ListChannelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_channels_response.ListChannelsResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_channels

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_channels.async_list_channels(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListChannels")
        )
        input_: capo_mediatailor.types.list_channels_request.ListChannelsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_channels(
        self,
        *,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.channel.Channel]":
        _token = next_token
        while True:
            _response = await self.list_channels(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def configure_logs_for_channel(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        log_types: "capo_mediatailor.types.log_types.LogTypes",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.configure_logs_for_channel_response.ConfigureLogsForChannelResponse":
        """<p>Configures Amazon CloudWatch log settings for a channel.</p>

        Args:
            channel_name (str): <p>The name of the channel.</p>
            log_types (list[capo_mediatailor.types.log_type.LogType]): <p>The types of logs to collect.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.configure_logs_for_channel_request.ConfigureLogsForChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.configure_logs_for_channel_response.ConfigureLogsForChannelResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.configure_logs_for_channel

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.configure_logs_for_channel.async_configure_logs_for_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ConfigureLogsForChannel")
        )
        input_: capo_mediatailor.types.configure_logs_for_channel_request.ConfigureLogsForChannelRequest = {
            "channel_name": channel_name,
            "log_types": log_types,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_channel_schedule(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        duration_minutes: Optional["capo_mediatailor.types.__string.__string"] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
        audience: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.get_channel_schedule_response.GetChannelScheduleResponse":
        """<p>Retrieves information about your channel's schedule.</p>

        Args:
            channel_name (str): <p>The name of the channel associated with this Channel Schedule.</p>
            duration_minutes (str, optional): <p>The duration in minutes of the channel schedule.</p>
            max_results (int, optional): <p>The maximum number of channel schedules that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> channel schedules, use the value of <code>NextToken</code> in the response to get the next page of results.</p>
            next_token (str, optional): <p>(Optional) If the playback configuration has more than <code>MaxResults</code> channel schedules, use <code>NextToken</code> to get the second and subsequent pages of results.</p> <p>For the first <code>GetChannelScheduleRequest</code> request, omit this value.</p> <p>For the second and subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request.</p> <p>If the previous response didn't include a <code>NextToken</code> element, there are no more channel schedules to get.</p>
            audience (str, optional): <p>The single audience for GetChannelScheduleRequest.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.get_channel_schedule_request.GetChannelScheduleRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.get_channel_schedule_response.GetChannelScheduleResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.get_channel_schedule

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.get_channel_schedule.async_get_channel_schedule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetChannelSchedule")
        )
        input_: capo_mediatailor.types.get_channel_schedule_request.GetChannelScheduleRequest = {
            "channel_name": channel_name
        }
        if duration_minutes is not None:
            input_["duration_minutes"] = duration_minutes
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if audience is not None:
            input_["audience"] = audience

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_channel_schedule(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        duration_minutes: Optional["capo_mediatailor.types.__string.__string"] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
        audience: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.schedule_entry.ScheduleEntry]":
        _token = next_token
        while True:
            _response = await self.get_channel_schedule(
                config_overrides=config_overrides,
                channel_name=channel_name,
                duration_minutes=duration_minutes,
                max_results=max_results,
                next_token=_token,
                audience=audience,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_channel(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.start_channel_response.StartChannelResponse":
        """<p>Starts a channel. For information about MediaTailor channels, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-channels.html">Working with channels</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            channel_name (str): <p>The name of the channel.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.start_channel_request.StartChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.start_channel_response.StartChannelResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.start_channel

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.start_channel.async_start_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartChannel")
        )
        input_: capo_mediatailor.types.start_channel_request.StartChannelRequest = {
            "channel_name": channel_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_channel(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.stop_channel_response.StopChannelResponse":
        """<p>Stops a channel. For information about MediaTailor channels, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-channels.html">Working with channels</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            channel_name (str): <p>The name of the channel.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.stop_channel_request.StopChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.stop_channel_response.StopChannelResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.stop_channel

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.stop_channel.async_stop_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopChannel")
        )
        input_: capo_mediatailor.types.stop_channel_request.StopChannelRequest = {
            "channel_name": channel_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_channel_policy(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        policy: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.put_channel_policy_response.PutChannelPolicyResponse":
        """<p>Creates an IAM policy for the channel. IAM policies are used to control access to your channel.</p>

        Args:
            channel_name (str): <p>The channel name associated with this Channel Policy.</p>
            policy (str): <p>Adds an IAM role that determines the permissions of your channel.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.put_channel_policy_request.PutChannelPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.put_channel_policy_response.PutChannelPolicyResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.put_channel_policy

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.put_channel_policy.async_put_channel_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutChannelPolicy")
        )
        input_: capo_mediatailor.types.put_channel_policy_request.PutChannelPolicyRequest = {
            "channel_name": channel_name,
            "policy": policy,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_channel_policy(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.get_channel_policy_response.GetChannelPolicyResponse":
        """<p>Returns the channel's IAM policy. IAM policies are used to control access to your channel.</p>

        Args:
            channel_name (str): <p>The name of the channel associated with this Channel Policy.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.get_channel_policy_request.GetChannelPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.get_channel_policy_response.GetChannelPolicyResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.get_channel_policy

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.get_channel_policy.async_get_channel_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetChannelPolicy")
        )
        input_: capo_mediatailor.types.get_channel_policy_request.GetChannelPolicyRequest = {
            "channel_name": channel_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_channel_policy(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_channel_policy_response.DeleteChannelPolicyResponse":
        """<p>The channel policy to delete.</p>

        Args:
            channel_name (str): <p>The name of the channel associated with this channel policy.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_channel_policy_request.DeleteChannelPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_channel_policy_response.DeleteChannelPolicyResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_channel_policy

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_channel_policy.async_delete_channel_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteChannelPolicy")
        )
        input_: capo_mediatailor.types.delete_channel_policy_request.DeleteChannelPolicyRequest = {
            "channel_name": channel_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_program(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        program_name: "capo_mediatailor.types.__string.__string",
        schedule_configuration: "capo_mediatailor.types.schedule_configuration.ScheduleConfiguration",
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        ad_breaks: Optional[
            "capo_mediatailor.types.__list_of_ad_break.__listOfAdBreak"
        ] = None,
        live_source_name: Optional["capo_mediatailor.types.__string.__string"] = None,
        vod_source_name: Optional["capo_mediatailor.types.__string.__string"] = None,
        audience_media: Optional[
            "capo_mediatailor.types.__list_of_audience_media.__listOfAudienceMedia"
        ] = None,
        scte35_markers: Optional[
            "capo_mediatailor.types.scte35_markers.Scte35Markers"
        ] = None,
        tags: Optional[
            "capo_mediatailor.types.__map_of__string.__mapOf__string"
        ] = None,
    ) -> "capo_mediatailor.types.create_program_response.CreateProgramResponse":
        """<p>Creates a program within a channel. For information about programs, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-programs.html">Working with programs</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            ad_breaks (list[capo_mediatailor.types.ad_break.AdBreak], optional): <p>The ad break configuration settings.</p>
            channel_name (str): <p>The name of the channel for this Program.</p>
            live_source_name (str, optional): <p>The name of the LiveSource for this Program.</p>
            program_name (str): <p>The name of the Program.</p>
            schedule_configuration (capo_mediatailor.types.schedule_configuration.ScheduleConfiguration): <p>The schedule configuration settings.</p>
            source_location_name (str): <p>The name of the source location.</p>
            vod_source_name (str, optional): <p>The name that's used to refer to a VOD source.</p>
            audience_media (list[capo_mediatailor.types.audience_media.AudienceMedia], optional): <p>The list of AudienceMedia defined in program.</p>
            scte35_markers (capo_mediatailor.types.scte35_markers.Scte35Markers, optional): <p>The SCTE-35 marker configuration for the program. To emit program start and end boundary markers in the output manifests, specify <code>ProgramStartEndMarkers</code>. To disable markers, omit <code>Scte35Markers</code> or include it without <code>ProgramStartEndMarkers</code>.</p>
            tags (dict[str, str], optional): <p>The tags to assign to the program. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.create_program_request.CreateProgramRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.create_program_response.CreateProgramResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.create_program

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.create_program.async_create_program(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProgram")
        )
        input_: capo_mediatailor.types.create_program_request.CreateProgramRequest = {
            "channel_name": channel_name,
            "program_name": program_name,
            "schedule_configuration": schedule_configuration,
            "source_location_name": source_location_name,
        }
        if ad_breaks is not None:
            input_["ad_breaks"] = ad_breaks
        if live_source_name is not None:
            input_["live_source_name"] = live_source_name
        if vod_source_name is not None:
            input_["vod_source_name"] = vod_source_name
        if audience_media is not None:
            input_["audience_media"] = audience_media
        if scte35_markers is not None:
            input_["scte35_markers"] = scte35_markers
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_program(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        program_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.describe_program_response.DescribeProgramResponse":
        """<p>Describes a program within a channel. For information about programs, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-programs.html">Working with programs</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            channel_name (str): <p>The name of the channel associated with this Program.</p>
            program_name (str): <p>The name of the program.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.describe_program_request.DescribeProgramRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.describe_program_response.DescribeProgramResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.describe_program

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.describe_program.async_describe_program(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeProgram")
        )
        input_: capo_mediatailor.types.describe_program_request.DescribeProgramRequest = {
            "channel_name": channel_name,
            "program_name": program_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_program(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        program_name: "capo_mediatailor.types.__string.__string",
        schedule_configuration: "capo_mediatailor.types.update_program_schedule_configuration.UpdateProgramScheduleConfiguration",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        ad_breaks: Optional[
            "capo_mediatailor.types.__list_of_ad_break.__listOfAdBreak"
        ] = None,
        audience_media: Optional[
            "capo_mediatailor.types.__list_of_audience_media.__listOfAudienceMedia"
        ] = None,
        scte35_markers: Optional[
            "capo_mediatailor.types.scte35_markers.Scte35Markers"
        ] = None,
    ) -> "capo_mediatailor.types.update_program_response.UpdateProgramResponse":
        """<p>Updates a program within a channel.</p>

        Args:
            ad_breaks (list[capo_mediatailor.types.ad_break.AdBreak], optional): <p>The ad break configuration settings.</p>
            channel_name (str): <p>The name of the channel for this Program.</p>
            program_name (str): <p>The name of the Program.</p>
            schedule_configuration (capo_mediatailor.types.update_program_schedule_configuration.UpdateProgramScheduleConfiguration): <p>The schedule configuration settings.</p>
            audience_media (list[capo_mediatailor.types.audience_media.AudienceMedia], optional): <p>The list of AudienceMedia defined in program.</p>
            scte35_markers (capo_mediatailor.types.scte35_markers.Scte35Markers, optional): <p>The SCTE-35 marker configuration for the program. To emit program start and end boundary markers in the output manifests, specify <code>ProgramStartEndMarkers</code>. Omitting <code>Scte35Markers</code> removes any existing marker configuration from the program.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.update_program_request.UpdateProgramRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.update_program_response.UpdateProgramResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.update_program

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.update_program.async_update_program(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProgram")
        )
        input_: capo_mediatailor.types.update_program_request.UpdateProgramRequest = {
            "channel_name": channel_name,
            "program_name": program_name,
            "schedule_configuration": schedule_configuration,
        }
        if ad_breaks is not None:
            input_["ad_breaks"] = ad_breaks
        if audience_media is not None:
            input_["audience_media"] = audience_media
        if scte35_markers is not None:
            input_["scte35_markers"] = scte35_markers

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_program(
        self,
        *,
        channel_name: "capo_mediatailor.types.__string.__string",
        program_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_program_response.DeleteProgramResponse":
        """<p>Deletes a program within a channel. For information about programs, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-programs.html">Working with programs</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            channel_name (str): <p>The name of the channel.</p>
            program_name (str): <p>The name of the program.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_program_request.DeleteProgramRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_program_response.DeleteProgramResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_program

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_program.async_delete_program(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProgram")
        )
        input_: capo_mediatailor.types.delete_program_request.DeleteProgramRequest = {
            "channel_name": channel_name,
            "program_name": program_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_function(
        self,
        *,
        function_id: "capo_mediatailor.types.__string.__string",
        function_type: "capo_mediatailor.types.function_type.FunctionType",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        description: Optional["capo_mediatailor.types.__string.__string"] = None,
        http_request_configuration: Optional[
            "capo_mediatailor.types.http_request_configuration.HttpRequestConfiguration"
        ] = None,
        aws_service_request_configuration: Optional[
            "capo_mediatailor.types.aws_service_request_configuration.AwsServiceRequestConfiguration"
        ] = None,
        custom_output_configuration: Optional[
            "capo_mediatailor.types.custom_output_configuration.CustomOutputConfiguration"
        ] = None,
        concurrent_executor_configuration: Optional[
            "capo_mediatailor.types.concurrent_executor_configuration.ConcurrentExecutorConfiguration"
        ] = None,
        sequential_executor_configuration: Optional[
            "capo_mediatailor.types.sequential_executor_configuration.SequentialExecutorConfiguration"
        ] = None,
        vast_request_configuration: Optional[
            "capo_mediatailor.types.vast_request_configuration.VastRequestConfiguration"
        ] = None,
        hls_tag_processor_configuration: Optional[
            "capo_mediatailor.types.hls_tag_processor_configuration.HlsTagProcessorConfiguration"
        ] = None,
        dash_node_processor_configuration: Optional[
            "capo_mediatailor.types.dash_node_processor_configuration.DashNodeProcessorConfiguration"
        ] = None,
        tags: Optional[
            "capo_mediatailor.types.__map_of__string.__mapOf__string"
        ] = None,
    ) -> "capo_mediatailor.types.put_function_response.PutFunctionResponse":
        """<p>Creates or updates a function. A function defines reusable logic that MediaTailor executes at lifecycle hooks during ad insertion. For more information about functions, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/monetization-functions.html">Working with functions</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            function_id (str): <p>The identifier of the function. The identifier must be unique within your account.</p>
            function_type (capo_mediatailor.types.function_type.FunctionType): <p>The type of the function, which determines what the function can do at runtime. Valid values:</p> <ul> <li> <p> <code>CUSTOM_OUTPUT</code> evaluates expressions and produces output bindings with no external calls.</p> </li> <li> <p> <code>HTTP_REQUEST</code> makes an HTTP call to an external service and evaluates output expressions that can reference the response.</p> </li> <li> <p> <code>AWS_SERVICE_REQUEST</code> makes an authenticated request to a supported AWS service API and evaluates output expressions that can reference the response.</p> </li> <li> <p> <code>HLS_TAG_PROCESSOR</code> reads and changes HLS tags in the origin manifest at the <code>POST_ORIGIN_RESPONSE</code> lifecycle hook.</p> </li> <li> <p> <code>DASH_NODE_PROCESSOR</code> reads and changes nodes in a DASH origin manifest at the <code>POST_ORIGIN_RESPONSE</code> lifecycle hook.</p> </li> <li> <p> <code>VAST_REQUEST</code> calls a VAST endpoint, parses the response as VAST, and makes the parsed ads available to output expressions.</p> </li> <li> <p> <code>SEQUENTIAL_EXECUTOR</code> runs a sequence of child functions in order, passing data between steps through temporary data.</p> </li> <li> <p> <code>CONCURRENT_EXECUTOR</code> runs a set of child functions in parallel, up to a maximum concurrency, and combines their output when all functions complete.</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/monetization-functions-types.html">Function types and composition</a> in the <i>MediaTailor User Guide</i>.</p>
            description (str, optional): <p>A description of the function.</p>
            http_request_configuration (capo_mediatailor.types.http_request_configuration.HttpRequestConfiguration, optional): <p>The configuration for an <code>HTTP_REQUEST</code> function. Specifies the HTTP method, URL, headers, body, timeout, and output expressions. Required when <code>FunctionType</code> is <code>HTTP_REQUEST</code>.</p>
            aws_service_request_configuration (capo_mediatailor.types.aws_service_request_configuration.AwsServiceRequestConfiguration, optional): <p>The configuration for an <code>AWS_SERVICE_REQUEST</code> function. You must specify this parameter when <code>FunctionType</code> is <code>AWS_SERVICE_REQUEST</code>.</p>
            custom_output_configuration (capo_mediatailor.types.custom_output_configuration.CustomOutputConfiguration, optional): <p>The configuration for a <code>CUSTOM_OUTPUT</code> function. Specifies the runtime and output expressions. Required when <code>FunctionType</code> is <code>CUSTOM_OUTPUT</code>.</p>
            concurrent_executor_configuration (capo_mediatailor.types.concurrent_executor_configuration.ConcurrentExecutorConfiguration, optional): <p>The configuration for a <code>CONCURRENT_EXECUTOR</code> function. Specifies the list of child functions to run in parallel, the maximum concurrency, an optional output block, and a timeout. Required when <code>FunctionType</code> is <code>CONCURRENT_EXECUTOR</code>.</p>
            sequential_executor_configuration (capo_mediatailor.types.sequential_executor_configuration.SequentialExecutorConfiguration, optional): <p>The configuration for a <code>SEQUENTIAL_EXECUTOR</code> function. Specifies the ordered list of child functions to execute, an optional output block, and a timeout. Required when <code>FunctionType</code> is <code>SEQUENTIAL_EXECUTOR</code>.</p>
            vast_request_configuration (capo_mediatailor.types.vast_request_configuration.VastRequestConfiguration, optional): <p>The configuration for a <code>VAST_REQUEST</code> function. Specifies the HTTP method, URL, headers, body, timeout, and output expressions. Required when <code>FunctionType</code> is <code>VAST_REQUEST</code>.</p>
            hls_tag_processor_configuration (capo_mediatailor.types.hls_tag_processor_configuration.HlsTagProcessorConfiguration, optional): <p>The configuration for an <code>HLS_TAG_PROCESSOR</code> function. Specifies the runtime, tag filter, optional run condition, and output expressions. Required when <code>FunctionType</code> is <code>HLS_TAG_PROCESSOR</code>.</p>
            dash_node_processor_configuration (capo_mediatailor.types.dash_node_processor_configuration.DashNodeProcessorConfiguration, optional): <p>The runtime, node filter, optional run condition, and output expressions that define how this <code>DASH_NODE_PROCESSOR</code> function evaluates nodes. You need to configure this when <code>FunctionType</code> is <code>DASH_NODE_PROCESSOR</code>.</p>
            tags (dict[str, str], optional): <p>The tags to assign to the function. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.put_function_request.PutFunctionRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.put_function_response.PutFunctionResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.put_function

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.put_function.async_put_function(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutFunction")
        )
        input_: capo_mediatailor.types.put_function_request.PutFunctionRequest = {
            "function_id": function_id,
            "function_type": function_type,
        }
        if description is not None:
            input_["description"] = description
        if http_request_configuration is not None:
            input_["http_request_configuration"] = http_request_configuration
        if aws_service_request_configuration is not None:
            input_["aws_service_request_configuration"] = (
                aws_service_request_configuration
            )
        if custom_output_configuration is not None:
            input_["custom_output_configuration"] = custom_output_configuration
        if concurrent_executor_configuration is not None:
            input_["concurrent_executor_configuration"] = (
                concurrent_executor_configuration
            )
        if sequential_executor_configuration is not None:
            input_["sequential_executor_configuration"] = (
                sequential_executor_configuration
            )
        if vast_request_configuration is not None:
            input_["vast_request_configuration"] = vast_request_configuration
        if hls_tag_processor_configuration is not None:
            input_["hls_tag_processor_configuration"] = hls_tag_processor_configuration
        if dash_node_processor_configuration is not None:
            input_["dash_node_processor_configuration"] = (
                dash_node_processor_configuration
            )
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_function(
        self,
        *,
        function_id: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.get_function_response.GetFunctionResponse":
        """<p>Retrieves the configuration and metadata for a function. For more information about functions, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/monetization-functions.html">Working with functions</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            function_id (str): <p>The identifier of the function.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.get_function_request.GetFunctionRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.get_function_response.GetFunctionResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.get_function

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.get_function.async_get_function(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFunction")
        )
        input_: capo_mediatailor.types.get_function_request.GetFunctionRequest = {
            "function_id": function_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_function(
        self,
        *,
        function_id: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_function_response.DeleteFunctionResponse":
        """<p>Deletes a function. MediaTailor prevents deletion of a function that is still referenced by a playback configuration or by another function. Remove all references before deleting. For more information about functions, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/monetization-functions.html">Working with functions</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            function_id (str): <p>The identifier of the function to delete.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_function_request.DeleteFunctionRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_function_response.DeleteFunctionResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_function

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_function.async_delete_function(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteFunction")
        )
        input_: capo_mediatailor.types.delete_function_request.DeleteFunctionRequest = {
            "function_id": function_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_functions(
        self,
        *,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.list_functions_response.ListFunctionsResponse":
        """<p>Retrieves all functions associated with your AWS account in the current Region. For more information about functions, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/monetization-functions.html">Working with functions</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            max_results (int, optional): <p>The maximum number of functions that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> functions, use the value of <code>NextToken</code> in the response to get the next page of results.</p> <p>The default value is 100. MediaTailor uses token-based pagination, which means that a response might contain fewer than <code>MaxResults</code> items, including 0 items, even when more results are available. To retrieve all results, you must continue making requests using the <code>NextToken</code> value from each response until the response no longer includes a <code>NextToken</code> value.</p>
            next_token (str, optional): <p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p> <p>For the first <code>ListFunctions</code> request, omit this value. For subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request. Continue making requests until the response no longer includes a <code>NextToken</code> value, which indicates that all results have been retrieved.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_functions_request.ListFunctionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_functions_response.ListFunctionsResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_functions

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_functions.async_list_functions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFunctions")
        )
        input_: capo_mediatailor.types.list_functions_request.ListFunctionsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_functions(
        self,
        *,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.function.Function]":
        _token = next_token
        while True:
            _response = await self.list_functions(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_live_source(
        self,
        *,
        http_package_configurations: "capo_mediatailor.types.http_package_configurations.HttpPackageConfigurations",
        live_source_name: "capo_mediatailor.types.__string.__string",
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        tags: Optional[
            "capo_mediatailor.types.__map_of__string.__mapOf__string"
        ] = None,
    ) -> "capo_mediatailor.types.create_live_source_response.CreateLiveSourceResponse":
        """<p>The live source configuration.</p>

        Args:
            http_package_configurations (list[capo_mediatailor.types.http_package_configuration.HttpPackageConfiguration]): <p>A list of HTTP package configuration parameters for this live source.</p>
            live_source_name (str): <p>The name of the live source.</p>
            source_location_name (str): <p>The name of the source location.</p>
            tags (dict[str, str], optional): <p>The tags to assign to the live source. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.create_live_source_request.CreateLiveSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.create_live_source_response.CreateLiveSourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.create_live_source

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.create_live_source.async_create_live_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateLiveSource")
        )
        input_: capo_mediatailor.types.create_live_source_request.CreateLiveSourceRequest = {
            "http_package_configurations": http_package_configurations,
            "live_source_name": live_source_name,
            "source_location_name": source_location_name,
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_live_source(
        self,
        *,
        live_source_name: "capo_mediatailor.types.__string.__string",
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.describe_live_source_response.DescribeLiveSourceResponse":
        """<p>The live source to describe.</p>

        Args:
            live_source_name (str): <p>The name of the live source.</p>
            source_location_name (str): <p>The name of the source location associated with this Live Source.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.describe_live_source_request.DescribeLiveSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.describe_live_source_response.DescribeLiveSourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.describe_live_source

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.describe_live_source.async_describe_live_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeLiveSource")
        )
        input_: capo_mediatailor.types.describe_live_source_request.DescribeLiveSourceRequest = {
            "live_source_name": live_source_name,
            "source_location_name": source_location_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_live_source(
        self,
        *,
        http_package_configurations: "capo_mediatailor.types.http_package_configurations.HttpPackageConfigurations",
        live_source_name: "capo_mediatailor.types.__string.__string",
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.update_live_source_response.UpdateLiveSourceResponse":
        """<p>Updates a live source's configuration.</p>

        Args:
            http_package_configurations (list[capo_mediatailor.types.http_package_configuration.HttpPackageConfiguration]): <p>A list of HTTP package configurations for the live source on this account.</p>
            live_source_name (str): <p>The name of the live source.</p>
            source_location_name (str): <p>The name of the source location associated with this Live Source.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.update_live_source_request.UpdateLiveSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.update_live_source_response.UpdateLiveSourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.update_live_source

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.update_live_source.async_update_live_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateLiveSource")
        )
        input_: capo_mediatailor.types.update_live_source_request.UpdateLiveSourceRequest = {
            "http_package_configurations": http_package_configurations,
            "live_source_name": live_source_name,
            "source_location_name": source_location_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_live_source(
        self,
        *,
        live_source_name: "capo_mediatailor.types.__string.__string",
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_live_source_response.DeleteLiveSourceResponse":
        """<p>The live source to delete.</p>

        Args:
            live_source_name (str): <p>The name of the live source.</p>
            source_location_name (str): <p>The name of the source location associated with this Live Source.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_live_source_request.DeleteLiveSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_live_source_response.DeleteLiveSourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_live_source

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_live_source.async_delete_live_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLiveSource")
        )
        input_: capo_mediatailor.types.delete_live_source_request.DeleteLiveSourceRequest = {
            "live_source_name": live_source_name,
            "source_location_name": source_location_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_live_sources(
        self,
        *,
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.list_live_sources_response.ListLiveSourcesResponse":
        """<p>Lists the live sources contained in a source location. A source represents a piece of content.</p>

        Args:
            max_results (int, optional): <p>The maximum number of live sources that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> live sources, use the value of <code>NextToken</code> in the response to get the next page of results.</p> <p>The default value is 100. MediaTailor uses DynamoDB-based pagination, which means that a response might contain fewer than <code>MaxResults</code> items, including 0 items, even when more results are available. To retrieve all results, you must continue making requests using the <code>NextToken</code> value from each response until the response no longer includes a <code>NextToken</code> value.</p>
            next_token (str, optional): <p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p> <p>For the first <code>ListLiveSources</code> request, omit this value. For subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request. Continue making requests until the response no longer includes a <code>NextToken</code> value, which indicates that all results have been retrieved.</p>
            source_location_name (str): <p>The name of the source location associated with this Live Sources list.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_live_sources_request.ListLiveSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_live_sources_response.ListLiveSourcesResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_live_sources

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_live_sources.async_list_live_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLiveSources")
        )
        input_: capo_mediatailor.types.list_live_sources_request.ListLiveSourcesRequest = {
            "source_location_name": source_location_name
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_live_sources(
        self,
        *,
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.live_source.LiveSource]":
        _token = next_token
        while True:
            _response = await self.list_live_sources(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                source_location_name=source_location_name,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_playback_configuration(
        self,
        *,
        name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        ad_decision_server_url: Optional[
            "capo_mediatailor.types.__string.__string"
        ] = None,
        avail_suppression: Optional[
            "capo_mediatailor.types.avail_suppression.AvailSuppression"
        ] = None,
        bumper: Optional["capo_mediatailor.types.bumper.Bumper"] = None,
        cdn_configuration: Optional[
            "capo_mediatailor.types.cdn_configuration.CdnConfiguration"
        ] = None,
        configuration_aliases: Optional[
            "capo_mediatailor.types.configuration_aliases_request.ConfigurationAliasesRequest"
        ] = None,
        dash_configuration: Optional[
            "capo_mediatailor.types.dash_configuration_for_put.DashConfigurationForPut"
        ] = None,
        insertion_mode: Optional[
            "capo_mediatailor.types.insertion_mode.InsertionMode"
        ] = None,
        live_pre_roll_configuration: Optional[
            "capo_mediatailor.types.live_pre_roll_configuration.LivePreRollConfiguration"
        ] = None,
        manifest_processing_rules: Optional[
            "capo_mediatailor.types.manifest_processing_rules.ManifestProcessingRules"
        ] = None,
        personalization_threshold_seconds: Optional[
            "capo_mediatailor.types.__integer_min1.__integerMin1"
        ] = None,
        slate_ad_url: Optional["capo_mediatailor.types.__string.__string"] = None,
        tags: Optional[
            "capo_mediatailor.types.__map_of__string.__mapOf__string"
        ] = None,
        transcode_profile_name: Optional[
            "capo_mediatailor.types.__string.__string"
        ] = None,
        video_content_source_url: Optional[
            "capo_mediatailor.types.__string.__string"
        ] = None,
        ad_conditioning_configuration: Optional[
            "capo_mediatailor.types.ad_conditioning_configuration.AdConditioningConfiguration"
        ] = None,
        ad_decision_server_configuration: Optional[
            "capo_mediatailor.types.ad_decision_server_configuration.AdDecisionServerConfiguration"
        ] = None,
        yield_optimization_configuration: Optional[
            "capo_mediatailor.types.yield_optimization_configuration.YieldOptimizationConfiguration"
        ] = None,
        function_mapping: Optional[
            "capo_mediatailor.types.function_mapping.FunctionMapping"
        ] = None,
        ads_personalization_timeouts: Optional[
            "capo_mediatailor.types.ads_personalization_timeouts.AdsPersonalizationTimeouts"
        ] = None,
        ads_personalization_concurrency: Optional[
            "capo_mediatailor.types.ads_personalization_concurrency.AdsPersonalizationConcurrency"
        ] = None,
        beaconing_configuration: Optional[
            "capo_mediatailor.types.beaconing_configuration.BeaconingConfiguration"
        ] = None,
    ) -> "capo_mediatailor.types.put_playback_configuration_response.PutPlaybackConfigurationResponse":
        """<p>Creates a playback configuration. For information about MediaTailor configurations, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/configurations.html">Working with configurations in AWS Elemental MediaTailor</a>.</p>

        Args:
            ad_decision_server_url (str, optional): <p>The URL for the ad decision server (ADS). This includes the specification of static parameters and placeholders for dynamic parameters. AWS Elemental MediaTailor substitutes player-specific and session-specific parameters as needed when calling the ADS. Alternately, for testing you can provide a static VAST URL. The maximum length is 25,000 characters.</p>
            avail_suppression (capo_mediatailor.types.avail_suppression.AvailSuppression, optional): <p>The configuration for avail suppression, also known as ad suppression. For more information about ad suppression, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/ad-behavior.html">Ad Suppression</a>.</p>
            bumper (capo_mediatailor.types.bumper.Bumper, optional): <p>The configuration for bumpers. Bumpers are short audio or video clips that play at the start or before the end of an ad break. To learn more about bumpers, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/bumpers.html">Bumpers</a>.</p>
            cdn_configuration (capo_mediatailor.types.cdn_configuration.CdnConfiguration, optional): <p>The configuration for using a content delivery network (CDN), like Amazon CloudFront, for content and ad segment management.</p>
            configuration_aliases (dict[str, dict[str, str]], optional): <p>The player parameters and aliases used as dynamic variables during session initialization. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/variables-domains.html">Domain Variables</a>.</p>
            dash_configuration (capo_mediatailor.types.dash_configuration_for_put.DashConfigurationForPut, optional): <p>The configuration for DASH content.</p>
            insertion_mode (capo_mediatailor.types.insertion_mode.InsertionMode, optional): <p>The setting that controls whether players can use stitched or guided ad insertion. The default, <code>STITCHED_ONLY</code>, forces all player sessions to use stitched (server-side) ad insertion. Choosing <code>PLAYER_SELECT</code> allows players to select either stitched or guided ad insertion at session-initialization time. The default for players that do not specify an insertion mode is stitched.</p>
            live_pre_roll_configuration (capo_mediatailor.types.live_pre_roll_configuration.LivePreRollConfiguration, optional): <p>The configuration for pre-roll ad insertion.</p>
            manifest_processing_rules (capo_mediatailor.types.manifest_processing_rules.ManifestProcessingRules, optional): <p>The configuration for manifest processing rules. Manifest processing rules enable customization of the personalized manifests created by MediaTailor.</p>
            name (str): <p>The identifier for the playback configuration.</p>
            personalization_threshold_seconds (int, optional): <p>Defines the maximum duration of underfilled ad time (in seconds) allowed in an ad break. If the duration of underfilled ad time exceeds the personalization threshold, then the personalization of the ad break is abandoned and the underlying content is shown. This feature applies to <i>ad replacement</i> in live and VOD streams, rather than ad insertion, because it relies on an underlying content stream. For more information about ad break behavior, including ad replacement and insertion, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/ad-behavior.html">Ad Behavior in AWS Elemental MediaTailor</a>.</p>
            slate_ad_url (str, optional): <p>The URL for a high-quality video asset to transcode and use to fill in time that's not used by ads. AWS Elemental MediaTailor shows the slate to fill in gaps in media content. Configuring the slate is optional for non-VPAID configurations. For VPAID, the slate is required because MediaTailor provides it in the slots that are designated for dynamic ad content. The slate must be a high-quality asset that contains both audio and video.</p>
            tags (dict[str, str], optional): <p>The tags to assign to the playback configuration. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>
            transcode_profile_name (str, optional): <p>The name that is used to associate this playback configuration with a custom transcode profile. This overrides the dynamic transcoding defaults of MediaTailor. Use this only if you have already set up custom profiles with the help of AWS Support.</p>
            video_content_source_url (str, optional): <p>The URL prefix for the parent manifest for the stream, minus the asset ID. The maximum length is 512 characters.</p>
            ad_conditioning_configuration (capo_mediatailor.types.ad_conditioning_configuration.AdConditioningConfiguration, optional): <p>The setting that indicates what conditioning MediaTailor will perform on ads that the ad decision server (ADS) returns, and what priority MediaTailor uses when inserting ads. </p>
            ad_decision_server_configuration (capo_mediatailor.types.ad_decision_server_configuration.AdDecisionServerConfiguration, optional): <p>The configuration for customizing HTTP requests to the ad decision server (ADS). This includes settings for request method, headers, body content, and compression options.</p>
            yield_optimization_configuration (capo_mediatailor.types.yield_optimization_configuration.YieldOptimizationConfiguration, optional): <p>Configuration for Yield Optimization, which fills unsold ad inventory in ad breaks with programmatic ads from Amazon Publisher Services (APS).</p>
            function_mapping (dict[capo_mediatailor.types.event_name.EventName, str], optional): <p>A map of lifecycle hook event names to function identifiers. The function mapping specifies which function MediaTailor executes at each lifecycle hook during ad insertion. Valid keys are <code>PRE_SESSION_INITIALIZATION</code>, <code>POST_ORIGIN_RESPONSE</code>, <code>PRE_ADS_REQUEST</code>, <code>POST_ADS_RESPONSE</code>, and <code>PRE_MANIFEST_INSERTION</code>. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/monetization-functions-hooks.html">Functions lifecycle hooks</a> in the <i>MediaTailor User Guide</i>.</p>
            ads_personalization_timeouts (capo_mediatailor.types.ads_personalization_timeouts.AdsPersonalizationTimeouts, optional): <p>The timeout settings for ad decision server interactions. These settings control how long MediaTailor waits for ADS responses and the total time budget for ad personalization across live, VOD, and prefetch workflows.</p>
            ads_personalization_concurrency (capo_mediatailor.types.ads_personalization_concurrency.AdsPersonalizationConcurrency, optional): <p>The concurrency settings for ad decision server interactions. These settings control how many simultaneous ADS requests MediaTailor makes per manifest request.</p>
            beaconing_configuration (capo_mediatailor.types.beaconing_configuration.BeaconingConfiguration, optional): <p>The beaconing configuration for this playback configuration, which controls whether MediaTailor includes beacons of its own in the ad tracking response. If you omit this setting, MediaTailor uses <code>INSIGHTS</code>.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.put_playback_configuration_request.PutPlaybackConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.put_playback_configuration_response.PutPlaybackConfigurationResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.put_playback_configuration

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.put_playback_configuration.async_put_playback_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutPlaybackConfiguration")
        )
        input_: capo_mediatailor.types.put_playback_configuration_request.PutPlaybackConfigurationRequest = {
            "name": name
        }
        if ad_decision_server_url is not None:
            input_["ad_decision_server_url"] = ad_decision_server_url
        if avail_suppression is not None:
            input_["avail_suppression"] = avail_suppression
        if bumper is not None:
            input_["bumper"] = bumper
        if cdn_configuration is not None:
            input_["cdn_configuration"] = cdn_configuration
        if configuration_aliases is not None:
            input_["configuration_aliases"] = configuration_aliases
        if dash_configuration is not None:
            input_["dash_configuration"] = dash_configuration
        if insertion_mode is not None:
            input_["insertion_mode"] = insertion_mode
        if live_pre_roll_configuration is not None:
            input_["live_pre_roll_configuration"] = live_pre_roll_configuration
        if manifest_processing_rules is not None:
            input_["manifest_processing_rules"] = manifest_processing_rules
        if personalization_threshold_seconds is not None:
            input_["personalization_threshold_seconds"] = (
                personalization_threshold_seconds
            )
        if slate_ad_url is not None:
            input_["slate_ad_url"] = slate_ad_url
        if tags is not None:
            input_["tags"] = tags
        if transcode_profile_name is not None:
            input_["transcode_profile_name"] = transcode_profile_name
        if video_content_source_url is not None:
            input_["video_content_source_url"] = video_content_source_url
        if ad_conditioning_configuration is not None:
            input_["ad_conditioning_configuration"] = ad_conditioning_configuration
        if ad_decision_server_configuration is not None:
            input_["ad_decision_server_configuration"] = (
                ad_decision_server_configuration
            )
        if yield_optimization_configuration is not None:
            input_["yield_optimization_configuration"] = (
                yield_optimization_configuration
            )
        if function_mapping is not None:
            input_["function_mapping"] = function_mapping
        if ads_personalization_timeouts is not None:
            input_["ads_personalization_timeouts"] = ads_personalization_timeouts
        if ads_personalization_concurrency is not None:
            input_["ads_personalization_concurrency"] = ads_personalization_concurrency
        if beaconing_configuration is not None:
            input_["beaconing_configuration"] = beaconing_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_playback_configuration(
        self,
        *,
        name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.get_playback_configuration_response.GetPlaybackConfigurationResponse":
        """<p>Retrieves a playback configuration. For information about MediaTailor configurations, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/configurations.html">Working with configurations in AWS Elemental MediaTailor</a>.</p>

        Args:
            name (str): <p>The identifier for the playback configuration.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.get_playback_configuration_request.GetPlaybackConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.get_playback_configuration_response.GetPlaybackConfigurationResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.get_playback_configuration

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.get_playback_configuration.async_get_playback_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPlaybackConfiguration")
        )
        input_: capo_mediatailor.types.get_playback_configuration_request.GetPlaybackConfigurationRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_playback_configuration(
        self,
        *,
        name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_playback_configuration_response.DeletePlaybackConfigurationResponse":
        """<p>Deletes a playback configuration. For information about MediaTailor configurations, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/configurations.html">Working with configurations in AWS Elemental MediaTailor</a>.</p>

        Args:
            name (str): <p>The name of the playback configuration.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_playback_configuration_request.DeletePlaybackConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_playback_configuration_response.DeletePlaybackConfigurationResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_playback_configuration

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_playback_configuration.async_delete_playback_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePlaybackConfiguration")
        )
        input_: capo_mediatailor.types.delete_playback_configuration_request.DeletePlaybackConfigurationRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_playback_configurations(
        self,
        *,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.list_playback_configurations_response.ListPlaybackConfigurationsResponse":
        """<p>Retrieves existing playback configurations. For information about MediaTailor configurations, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/configurations.html">Working with Configurations in AWS Elemental MediaTailor</a>.</p>

        Args:
            max_results (int, optional): <p>The maximum number of playback configurations that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> playback configurations, use the value of <code>NextToken</code> in the response to get the next page of results.</p> <p>The default value is 100. MediaTailor uses DynamoDB-based pagination, which means that a response might contain fewer than <code>MaxResults</code> items, including 0 items, even when more results are available. To retrieve all results, you must continue making requests using the <code>NextToken</code> value from each response until the response no longer includes a <code>NextToken</code> value.</p>
            next_token (str, optional): <p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p> <p>For the first <code>ListPlaybackConfigurations</code> request, omit this value. For subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request. Continue making requests until the response no longer includes a <code>NextToken</code> value, which indicates that all results have been retrieved.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_playback_configurations_request.ListPlaybackConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_playback_configurations_response.ListPlaybackConfigurationsResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_playback_configurations

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_playback_configurations.async_list_playback_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPlaybackConfigurations")
        )
        input_: capo_mediatailor.types.list_playback_configurations_request.ListPlaybackConfigurationsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_playback_configurations(
        self,
        *,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.playback_configuration.PlaybackConfiguration]":
        _token = next_token
        while True:
            _response = await self.list_playback_configurations(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_prefetch_schedule(
        self,
        *,
        name: "capo_mediatailor.types.__string.__string",
        playback_configuration_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        consumption: Optional[
            "capo_mediatailor.types.prefetch_consumption.PrefetchConsumption"
        ] = None,
        retrieval: Optional[
            "capo_mediatailor.types.prefetch_retrieval.PrefetchRetrieval"
        ] = None,
        recurring_prefetch_configuration: Optional[
            "capo_mediatailor.types.recurring_prefetch_configuration.RecurringPrefetchConfiguration"
        ] = None,
        schedule_type: Optional[
            "capo_mediatailor.types.prefetch_schedule_type.PrefetchScheduleType"
        ] = None,
        stream_id: Optional["capo_mediatailor.types.__string.__string"] = None,
        tags: Optional[
            "capo_mediatailor.types.__map_of__string.__mapOf__string"
        ] = None,
    ) -> "capo_mediatailor.types.create_prefetch_schedule_response.CreatePrefetchScheduleResponse":
        """<p>Creates a prefetch schedule for a playback configuration. A prefetch schedule allows you to tell MediaTailor to fetch and prepare certain ads before an ad break happens. For more information about ad prefetching, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/prefetching-ads.html">Using ad prefetching</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            consumption (capo_mediatailor.types.prefetch_consumption.PrefetchConsumption, optional): <p>The configuration settings for how and when MediaTailor consumes prefetched ads from the ad decision server for single prefetch schedules. Each consumption configuration contains an end time and an optional start time that define the <i>consumption window</i>. Prefetch schedules automatically expire no earlier than seven days after the end time.</p>
            name (str): <p>The name to assign to the schedule request.</p>
            playback_configuration_name (str): <p>The name to assign to the playback configuration.</p>
            retrieval (capo_mediatailor.types.prefetch_retrieval.PrefetchRetrieval, optional): <p>The configuration settings for retrieval of prefetched ads from the ad decision server. Only one set of prefetched ads will be retrieved and subsequently consumed for each ad break.</p>
            recurring_prefetch_configuration (capo_mediatailor.types.recurring_prefetch_configuration.RecurringPrefetchConfiguration, optional): <p>The configuration that defines how and when MediaTailor performs ad prefetching in a live event.</p>
            schedule_type (capo_mediatailor.types.prefetch_schedule_type.PrefetchScheduleType, optional): <p>The frequency that MediaTailor creates prefetch schedules. <code>SINGLE</code> indicates that this schedule applies to one ad break. <code>RECURRING</code> indicates that MediaTailor automatically creates a schedule for each ad avail in a live event.</p> <p>For more information about the prefetch types and when you might use each, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/prefetching-ads.html">Prefetching ads in Elemental MediaTailor.</a> </p>
            stream_id (str, optional): <p>An optional stream identifier that MediaTailor uses to prefetch ads for multiple streams that use the same playback configuration. If <code>StreamId</code> is specified, MediaTailor returns all of the prefetch schedules with an exact match on <code>StreamId</code>. If not specified, MediaTailor returns all of the prefetch schedules for the playback configuration, regardless of <code>StreamId</code>.</p>
            tags (dict[str, str], optional): <p>The tags to assign to the prefetch schedule. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.create_prefetch_schedule_request.CreatePrefetchScheduleRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.create_prefetch_schedule_response.CreatePrefetchScheduleResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.create_prefetch_schedule

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.create_prefetch_schedule.async_create_prefetch_schedule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePrefetchSchedule")
        )
        input_: capo_mediatailor.types.create_prefetch_schedule_request.CreatePrefetchScheduleRequest = {
            "name": name,
            "playback_configuration_name": playback_configuration_name,
        }
        if consumption is not None:
            input_["consumption"] = consumption
        if retrieval is not None:
            input_["retrieval"] = retrieval
        if recurring_prefetch_configuration is not None:
            input_["recurring_prefetch_configuration"] = (
                recurring_prefetch_configuration
            )
        if schedule_type is not None:
            input_["schedule_type"] = schedule_type
        if stream_id is not None:
            input_["stream_id"] = stream_id
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_prefetch_schedule(
        self,
        *,
        name: "capo_mediatailor.types.__string.__string",
        playback_configuration_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.get_prefetch_schedule_response.GetPrefetchScheduleResponse":
        """<p>Retrieves a prefetch schedule for a playback configuration. A prefetch schedule allows you to tell MediaTailor to fetch and prepare certain ads before an ad break happens. For more information about ad prefetching, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/prefetching-ads.html">Using ad prefetching</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            name (str): <p>The name of the prefetch schedule. The name must be unique among all prefetch schedules that are associated with the specified playback configuration.</p>
            playback_configuration_name (str): <p>Returns information about the prefetch schedule for a specific playback configuration. If you call <code>GetPrefetchSchedule</code> on an expired prefetch schedule, MediaTailor returns an HTTP 404 status code.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.get_prefetch_schedule_request.GetPrefetchScheduleRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.get_prefetch_schedule_response.GetPrefetchScheduleResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.get_prefetch_schedule

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.get_prefetch_schedule.async_get_prefetch_schedule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPrefetchSchedule")
        )
        input_: capo_mediatailor.types.get_prefetch_schedule_request.GetPrefetchScheduleRequest = {
            "name": name,
            "playback_configuration_name": playback_configuration_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_prefetch_schedule(
        self,
        *,
        name: "capo_mediatailor.types.__string.__string",
        playback_configuration_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_prefetch_schedule_response.DeletePrefetchScheduleResponse":
        """<p>Deletes a prefetch schedule for a specific playback configuration. If you call <code>DeletePrefetchSchedule</code> on an expired prefetch schedule, MediaTailor returns an HTTP 404 status code. For more information about ad prefetching, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/prefetching-ads.html">Using ad prefetching</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            name (str): <p>The name of the prefetch schedule. If the action is successful, the service sends back an HTTP 204 response with an empty HTTP body.</p>
            playback_configuration_name (str): <p>The name of the playback configuration for this prefetch schedule.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_prefetch_schedule_request.DeletePrefetchScheduleRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_prefetch_schedule_response.DeletePrefetchScheduleResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_prefetch_schedule

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_prefetch_schedule.async_delete_prefetch_schedule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePrefetchSchedule")
        )
        input_: capo_mediatailor.types.delete_prefetch_schedule_request.DeletePrefetchScheduleRequest = {
            "name": name,
            "playback_configuration_name": playback_configuration_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_prefetch_schedules(
        self,
        *,
        playback_configuration_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional[
            "capo_mediatailor.types.__integer_min1_max100.__integerMin1Max100"
        ] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
        schedule_type: Optional[
            "capo_mediatailor.types.list_prefetch_schedule_type.ListPrefetchScheduleType"
        ] = None,
        stream_id: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.list_prefetch_schedules_response.ListPrefetchSchedulesResponse":
        """<p>Lists the prefetch schedules for a playback configuration.</p>

        Args:
            max_results (int, optional): <p>The maximum number of prefetch schedules that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> prefetch schedules, use the value of <code>NextToken</code> in the response to get the next page of results.</p> <p>The default value is 100. MediaTailor uses DynamoDB-based pagination, which means that a response might contain fewer than <code>MaxResults</code> items, including 0 items, even when more results are available. To retrieve all results, you must continue making requests using the <code>NextToken</code> value from each response until the response no longer includes a <code>NextToken</code> value.</p>
            next_token (str, optional): <p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p> <p>For the first <code>ListPrefetchSchedules</code> request, omit this value. For subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request. Continue making requests until the response no longer includes a <code>NextToken</code> value, which indicates that all results have been retrieved.</p>
            playback_configuration_name (str): <p>Retrieves the prefetch schedule(s) for a specific playback configuration.</p>
            schedule_type (capo_mediatailor.types.list_prefetch_schedule_type.ListPrefetchScheduleType, optional): <p>The type of prefetch schedules that you want to list. <code>SINGLE</code> indicates that you want to list the configured single prefetch schedules. <code>RECURRING</code> indicates that you want to list the configured recurring prefetch schedules. <code>ALL</code> indicates that you want to list all configured prefetch schedules.</p>
            stream_id (str, optional): <p>An optional filtering parameter whereby MediaTailor filters the prefetch schedules to include only specific streams.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_prefetch_schedules_request.ListPrefetchSchedulesRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_prefetch_schedules_response.ListPrefetchSchedulesResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_prefetch_schedules

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_prefetch_schedules.async_list_prefetch_schedules(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPrefetchSchedules")
        )
        input_: capo_mediatailor.types.list_prefetch_schedules_request.ListPrefetchSchedulesRequest = {
            "playback_configuration_name": playback_configuration_name
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if schedule_type is not None:
            input_["schedule_type"] = schedule_type
        if stream_id is not None:
            input_["stream_id"] = stream_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_prefetch_schedules(
        self,
        *,
        playback_configuration_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional[
            "capo_mediatailor.types.__integer_min1_max100.__integerMin1Max100"
        ] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
        schedule_type: Optional[
            "capo_mediatailor.types.list_prefetch_schedule_type.ListPrefetchScheduleType"
        ] = None,
        stream_id: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.prefetch_schedule.PrefetchSchedule]":
        _token = next_token
        while True:
            _response = await self.list_prefetch_schedules(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                playback_configuration_name=playback_configuration_name,
                schedule_type=schedule_type,
                stream_id=stream_id,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_source_location(
        self,
        *,
        http_configuration: "capo_mediatailor.types.http_configuration.HttpConfiguration",
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        access_configuration: Optional[
            "capo_mediatailor.types.access_configuration.AccessConfiguration"
        ] = None,
        default_segment_delivery_configuration: Optional[
            "capo_mediatailor.types.default_segment_delivery_configuration.DefaultSegmentDeliveryConfiguration"
        ] = None,
        segment_delivery_configurations: Optional[
            "capo_mediatailor.types.__list_of_segment_delivery_configuration.__listOfSegmentDeliveryConfiguration"
        ] = None,
        tags: Optional[
            "capo_mediatailor.types.__map_of__string.__mapOf__string"
        ] = None,
    ) -> "capo_mediatailor.types.create_source_location_response.CreateSourceLocationResponse":
        """<p>Creates a source location. A source location is a container for sources. For more information about source locations, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-source-locations.html">Working with source locations</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            access_configuration (capo_mediatailor.types.access_configuration.AccessConfiguration, optional): <p>Access configuration parameters. Configures the type of authentication used to access content from your source location.</p>
            default_segment_delivery_configuration (capo_mediatailor.types.default_segment_delivery_configuration.DefaultSegmentDeliveryConfiguration, optional): <p>The optional configuration for the server that serves segments.</p>
            http_configuration (capo_mediatailor.types.http_configuration.HttpConfiguration): <p>The source's HTTP package configurations.</p>
            segment_delivery_configurations (list[capo_mediatailor.types.segment_delivery_configuration.SegmentDeliveryConfiguration], optional): <p>A list of the segment delivery configurations associated with this resource.</p>
            source_location_name (str): <p>The name associated with the source location.</p>
            tags (dict[str, str], optional): <p>The tags to assign to the source location. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.create_source_location_request.CreateSourceLocationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.create_source_location_response.CreateSourceLocationResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.create_source_location

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.create_source_location.async_create_source_location(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSourceLocation")
        )
        input_: capo_mediatailor.types.create_source_location_request.CreateSourceLocationRequest = {
            "http_configuration": http_configuration,
            "source_location_name": source_location_name,
        }
        if access_configuration is not None:
            input_["access_configuration"] = access_configuration
        if default_segment_delivery_configuration is not None:
            input_["default_segment_delivery_configuration"] = (
                default_segment_delivery_configuration
            )
        if segment_delivery_configurations is not None:
            input_["segment_delivery_configurations"] = segment_delivery_configurations
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_source_location(
        self,
        *,
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.describe_source_location_response.DescribeSourceLocationResponse":
        """<p>Describes a source location. A source location is a container for sources. For more information about source locations, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-source-locations.html">Working with source locations</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            source_location_name (str): <p>The name of the source location.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.describe_source_location_request.DescribeSourceLocationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.describe_source_location_response.DescribeSourceLocationResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.describe_source_location

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.describe_source_location.async_describe_source_location(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSourceLocation")
        )
        input_: capo_mediatailor.types.describe_source_location_request.DescribeSourceLocationRequest = {
            "source_location_name": source_location_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_source_location(
        self,
        *,
        http_configuration: "capo_mediatailor.types.http_configuration.HttpConfiguration",
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        access_configuration: Optional[
            "capo_mediatailor.types.access_configuration.AccessConfiguration"
        ] = None,
        default_segment_delivery_configuration: Optional[
            "capo_mediatailor.types.default_segment_delivery_configuration.DefaultSegmentDeliveryConfiguration"
        ] = None,
        segment_delivery_configurations: Optional[
            "capo_mediatailor.types.__list_of_segment_delivery_configuration.__listOfSegmentDeliveryConfiguration"
        ] = None,
    ) -> "capo_mediatailor.types.update_source_location_response.UpdateSourceLocationResponse":
        """<p>Updates a source location. A source location is a container for sources. For more information about source locations, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-source-locations.html">Working with source locations</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            access_configuration (capo_mediatailor.types.access_configuration.AccessConfiguration, optional): <p>Access configuration parameters. Configures the type of authentication used to access content from your source location.</p>
            default_segment_delivery_configuration (capo_mediatailor.types.default_segment_delivery_configuration.DefaultSegmentDeliveryConfiguration, optional): <p>The optional configuration for the host server that serves segments.</p>
            http_configuration (capo_mediatailor.types.http_configuration.HttpConfiguration): <p>The HTTP configuration for the source location.</p>
            segment_delivery_configurations (list[capo_mediatailor.types.segment_delivery_configuration.SegmentDeliveryConfiguration], optional): <p>A list of the segment delivery configurations associated with this resource.</p>
            source_location_name (str): <p>The name of the source location.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.update_source_location_request.UpdateSourceLocationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.update_source_location_response.UpdateSourceLocationResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.update_source_location

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.update_source_location.async_update_source_location(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSourceLocation")
        )
        input_: capo_mediatailor.types.update_source_location_request.UpdateSourceLocationRequest = {
            "http_configuration": http_configuration,
            "source_location_name": source_location_name,
        }
        if access_configuration is not None:
            input_["access_configuration"] = access_configuration
        if default_segment_delivery_configuration is not None:
            input_["default_segment_delivery_configuration"] = (
                default_segment_delivery_configuration
            )
        if segment_delivery_configurations is not None:
            input_["segment_delivery_configurations"] = segment_delivery_configurations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_source_location(
        self,
        *,
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_source_location_response.DeleteSourceLocationResponse":
        """<p>Deletes a source location. A source location is a container for sources. For more information about source locations, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/channel-assembly-source-locations.html">Working with source locations</a> in the <i>MediaTailor User Guide</i>.</p>

        Args:
            source_location_name (str): <p>The name of the source location.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_source_location_request.DeleteSourceLocationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_source_location_response.DeleteSourceLocationResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_source_location

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_source_location.async_delete_source_location(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSourceLocation")
        )
        input_: capo_mediatailor.types.delete_source_location_request.DeleteSourceLocationRequest = {
            "source_location_name": source_location_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_source_locations(
        self,
        *,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.list_source_locations_response.ListSourceLocationsResponse":
        """<p>Lists the source locations for a channel. A source location defines the host server URL, and contains a list of sources.</p>

        Args:
            max_results (int, optional): <p> The maximum number of source locations that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> source locations, use the value of <code>NextToken</code> in the response to get the next page of results.</p> <p>The default value is 100. MediaTailor uses DynamoDB-based pagination, which means that a response might contain fewer than <code>MaxResults</code> items, including 0 items, even when more results are available. To retrieve all results, you must continue making requests using the <code>NextToken</code> value from each response until the response no longer includes a <code>NextToken</code> value.</p>
            next_token (str, optional): <p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p> <p>For the first <code>ListSourceLocations</code> request, omit this value. For subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request. Continue making requests until the response no longer includes a <code>NextToken</code> value, which indicates that all results have been retrieved.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_source_locations_request.ListSourceLocationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_source_locations_response.ListSourceLocationsResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_source_locations

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_source_locations.async_list_source_locations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSourceLocations")
        )
        input_: capo_mediatailor.types.list_source_locations_request.ListSourceLocationsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_source_locations(
        self,
        *,
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.source_location.SourceLocation]":
        _token = next_token
        while True:
            _response = await self.list_source_locations(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_vod_source(
        self,
        *,
        http_package_configurations: "capo_mediatailor.types.http_package_configurations.HttpPackageConfigurations",
        source_location_name: "capo_mediatailor.types.__string.__string",
        vod_source_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        tags: Optional[
            "capo_mediatailor.types.__map_of__string.__mapOf__string"
        ] = None,
    ) -> "capo_mediatailor.types.create_vod_source_response.CreateVodSourceResponse":
        """<p>The VOD source configuration parameters.</p>

        Args:
            http_package_configurations (list[capo_mediatailor.types.http_package_configuration.HttpPackageConfiguration]): <p>A list of HTTP package configuration parameters for this VOD source.</p>
            source_location_name (str): <p>The name of the source location for this VOD source.</p>
            tags (dict[str, str], optional): <p>The tags to assign to the VOD source. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>
            vod_source_name (str): <p>The name associated with the VOD source.&gt;</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.create_vod_source_request.CreateVodSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.create_vod_source_response.CreateVodSourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.create_vod_source

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.create_vod_source.async_create_vod_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateVodSource")
        )
        input_: capo_mediatailor.types.create_vod_source_request.CreateVodSourceRequest = {
            "http_package_configurations": http_package_configurations,
            "source_location_name": source_location_name,
            "vod_source_name": vod_source_name,
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_vod_source(
        self,
        *,
        source_location_name: "capo_mediatailor.types.__string.__string",
        vod_source_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> (
        "capo_mediatailor.types.describe_vod_source_response.DescribeVodSourceResponse"
    ):
        """<p>Provides details about a specific video on demand (VOD) source in a specific source location.</p>

        Args:
            source_location_name (str): <p>The name of the source location associated with this VOD Source.</p>
            vod_source_name (str): <p>The name of the VOD Source.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.describe_vod_source_request.DescribeVodSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.describe_vod_source_response.DescribeVodSourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.describe_vod_source

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.describe_vod_source.async_describe_vod_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeVodSource")
        )
        input_: capo_mediatailor.types.describe_vod_source_request.DescribeVodSourceRequest = {
            "source_location_name": source_location_name,
            "vod_source_name": vod_source_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_vod_source(
        self,
        *,
        http_package_configurations: "capo_mediatailor.types.http_package_configurations.HttpPackageConfigurations",
        source_location_name: "capo_mediatailor.types.__string.__string",
        vod_source_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.update_vod_source_response.UpdateVodSourceResponse":
        """<p>Updates a VOD source's configuration.</p>

        Args:
            http_package_configurations (list[capo_mediatailor.types.http_package_configuration.HttpPackageConfiguration]): <p>A list of HTTP package configurations for the VOD source on this account.</p>
            source_location_name (str): <p>The name of the source location associated with this VOD Source.</p>
            vod_source_name (str): <p>The name of the VOD source.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.update_vod_source_request.UpdateVodSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.update_vod_source_response.UpdateVodSourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.update_vod_source

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.update_vod_source.async_update_vod_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateVodSource")
        )
        input_: capo_mediatailor.types.update_vod_source_request.UpdateVodSourceRequest = {
            "http_package_configurations": http_package_configurations,
            "source_location_name": source_location_name,
            "vod_source_name": vod_source_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vod_source(
        self,
        *,
        source_location_name: "capo_mediatailor.types.__string.__string",
        vod_source_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
    ) -> "capo_mediatailor.types.delete_vod_source_response.DeleteVodSourceResponse":
        """<p>The video on demand (VOD) source to delete.</p>

        Args:
            source_location_name (str): <p>The name of the source location associated with this VOD Source.</p>
            vod_source_name (str): <p>The name of the VOD source.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.delete_vod_source_request.DeleteVodSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.delete_vod_source_response.DeleteVodSourceResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.delete_vod_source

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.delete_vod_source.async_delete_vod_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVodSource")
        )
        input_: capo_mediatailor.types.delete_vod_source_request.DeleteVodSourceRequest = {
            "source_location_name": source_location_name,
            "vod_source_name": vod_source_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_vod_sources(
        self,
        *,
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "capo_mediatailor.types.list_vod_sources_response.ListVodSourcesResponse":
        """<p>Lists the VOD sources contained in a source location. A source represents a piece of content.</p>

        Args:
            max_results (int, optional): <p> The maximum number of VOD sources that you want MediaTailor to return in response to the current request. If there are more than <code>MaxResults</code> VOD sources, use the value of <code>NextToken</code> in the response to get the next page of results.</p> <p>The default value is 100. MediaTailor uses DynamoDB-based pagination, which means that a response might contain fewer than <code>MaxResults</code> items, including 0 items, even when more results are available. To retrieve all results, you must continue making requests using the <code>NextToken</code> value from each response until the response no longer includes a <code>NextToken</code> value.</p>
            next_token (str, optional): <p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p> <p>For the first <code>ListVodSources</code> request, omit this value. For subsequent requests, get the value of <code>NextToken</code> from the previous response and specify that value for <code>NextToken</code> in the request. Continue making requests until the response no longer includes a <code>NextToken</code> value, which indicates that all results have been retrieved.</p>
            source_location_name (str): <p>The name of the source location associated with this VOD Source list.</p>

        Raises:
            capo_mediatailor.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mediatailor.types.list_vod_sources_request.ListVodSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_mediatailor.types.list_vod_sources_response.ListVodSourcesResponse"
        ]:
            import capo_mediatailor._operations.media_tailor.list_vod_sources

            (
                output,
                http_response,
            ) = await capo_mediatailor._operations.media_tailor.list_vod_sources.async_list_vod_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVodSources")
        )
        input_: capo_mediatailor.types.list_vod_sources_request.ListVodSourcesRequest = {
            "source_location_name": source_location_name
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_vod_sources(
        self,
        *,
        source_location_name: "capo_mediatailor.types.__string.__string",
        config_overrides: Optional[AsyncMediaTailorClientConfig] = None,
        max_results: Optional["capo_mediatailor.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mediatailor.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mediatailor.types.vod_source.VodSource]":
        _token = next_token
        while True:
            _response = await self.list_vod_sources(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                source_location_name=source_location_name,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
