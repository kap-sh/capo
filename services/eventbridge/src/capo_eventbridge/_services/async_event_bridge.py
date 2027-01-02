"""Generated from Smithy shape ``com.amazonaws.eventbridge#AWSEvents``."""

import warnings
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_eventbridge._auth._signers
import capo_eventbridge._auth._sigv4
from capo_eventbridge._auth._identity import Credentials
from capo_eventbridge._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_eventbridge._auth._zapros_handler import AuthMiddleware
from capo_eventbridge._services._aws_config import aaws_config
from capo_eventbridge._services._pipeline import (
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
    import capo_eventbridge.types.account_id
    import capo_eventbridge.types.action
    import capo_eventbridge.types.activate_event_source_request
    import capo_eventbridge.types.api_destination_description
    import capo_eventbridge.types.api_destination_http_method
    import capo_eventbridge.types.api_destination_invocation_rate_limit_per_second
    import capo_eventbridge.types.api_destination_name
    import capo_eventbridge.types.archive_arn
    import capo_eventbridge.types.archive_description
    import capo_eventbridge.types.archive_name
    import capo_eventbridge.types.archive_state
    import capo_eventbridge.types.arn
    import capo_eventbridge.types.boolean
    import capo_eventbridge.types.cancel_replay_request
    import capo_eventbridge.types.cancel_replay_response
    import capo_eventbridge.types.condition
    import capo_eventbridge.types.connection_arn
    import capo_eventbridge.types.connection_authorization_type
    import capo_eventbridge.types.connection_description
    import capo_eventbridge.types.connection_name
    import capo_eventbridge.types.connection_state
    import capo_eventbridge.types.connectivity_resource_parameters
    import capo_eventbridge.types.create_api_destination_request
    import capo_eventbridge.types.create_api_destination_response
    import capo_eventbridge.types.create_archive_request
    import capo_eventbridge.types.create_archive_response
    import capo_eventbridge.types.create_connection_auth_request_parameters
    import capo_eventbridge.types.create_connection_request
    import capo_eventbridge.types.create_connection_response
    import capo_eventbridge.types.create_endpoint_request
    import capo_eventbridge.types.create_endpoint_response
    import capo_eventbridge.types.create_event_bus_request
    import capo_eventbridge.types.create_event_bus_response
    import capo_eventbridge.types.create_partner_event_source_request
    import capo_eventbridge.types.create_partner_event_source_response
    import capo_eventbridge.types.deactivate_event_source_request
    import capo_eventbridge.types.dead_letter_config
    import capo_eventbridge.types.deauthorize_connection_request
    import capo_eventbridge.types.deauthorize_connection_response
    import capo_eventbridge.types.delete_api_destination_request
    import capo_eventbridge.types.delete_api_destination_response
    import capo_eventbridge.types.delete_archive_request
    import capo_eventbridge.types.delete_archive_response
    import capo_eventbridge.types.delete_connection_request
    import capo_eventbridge.types.delete_connection_response
    import capo_eventbridge.types.delete_endpoint_request
    import capo_eventbridge.types.delete_endpoint_response
    import capo_eventbridge.types.delete_event_bus_request
    import capo_eventbridge.types.delete_partner_event_source_request
    import capo_eventbridge.types.delete_rule_request
    import capo_eventbridge.types.describe_api_destination_request
    import capo_eventbridge.types.describe_api_destination_response
    import capo_eventbridge.types.describe_archive_request
    import capo_eventbridge.types.describe_archive_response
    import capo_eventbridge.types.describe_connection_request
    import capo_eventbridge.types.describe_connection_response
    import capo_eventbridge.types.describe_endpoint_request
    import capo_eventbridge.types.describe_endpoint_response
    import capo_eventbridge.types.describe_event_bus_request
    import capo_eventbridge.types.describe_event_bus_response
    import capo_eventbridge.types.describe_event_source_request
    import capo_eventbridge.types.describe_event_source_response
    import capo_eventbridge.types.describe_partner_event_source_request
    import capo_eventbridge.types.describe_partner_event_source_response
    import capo_eventbridge.types.describe_replay_request
    import capo_eventbridge.types.describe_replay_response
    import capo_eventbridge.types.describe_rule_request
    import capo_eventbridge.types.describe_rule_response
    import capo_eventbridge.types.disable_rule_request
    import capo_eventbridge.types.enable_rule_request
    import capo_eventbridge.types.endpoint_description
    import capo_eventbridge.types.endpoint_event_bus_list
    import capo_eventbridge.types.endpoint_id
    import capo_eventbridge.types.endpoint_name
    import capo_eventbridge.types.event_bus_arn
    import capo_eventbridge.types.event_bus_description
    import capo_eventbridge.types.event_bus_name
    import capo_eventbridge.types.event_bus_name_or_arn
    import capo_eventbridge.types.event_pattern
    import capo_eventbridge.types.event_source_name
    import capo_eventbridge.types.event_source_name_prefix
    import capo_eventbridge.types.home_region
    import capo_eventbridge.types.https_endpoint
    import capo_eventbridge.types.iam_role_arn
    import capo_eventbridge.types.kms_key_identifier
    import capo_eventbridge.types.limit_max100
    import capo_eventbridge.types.list_api_destinations_request
    import capo_eventbridge.types.list_api_destinations_response
    import capo_eventbridge.types.list_archives_request
    import capo_eventbridge.types.list_archives_response
    import capo_eventbridge.types.list_connections_request
    import capo_eventbridge.types.list_connections_response
    import capo_eventbridge.types.list_endpoints_request
    import capo_eventbridge.types.list_endpoints_response
    import capo_eventbridge.types.list_event_buses_request
    import capo_eventbridge.types.list_event_buses_response
    import capo_eventbridge.types.list_event_sources_request
    import capo_eventbridge.types.list_event_sources_response
    import capo_eventbridge.types.list_partner_event_source_accounts_request
    import capo_eventbridge.types.list_partner_event_source_accounts_response
    import capo_eventbridge.types.list_partner_event_sources_request
    import capo_eventbridge.types.list_partner_event_sources_response
    import capo_eventbridge.types.list_replays_request
    import capo_eventbridge.types.list_replays_response
    import capo_eventbridge.types.list_rule_names_by_target_request
    import capo_eventbridge.types.list_rule_names_by_target_response
    import capo_eventbridge.types.list_rules_request
    import capo_eventbridge.types.list_rules_response
    import capo_eventbridge.types.list_tags_for_resource_request
    import capo_eventbridge.types.list_tags_for_resource_response
    import capo_eventbridge.types.list_targets_by_rule_request
    import capo_eventbridge.types.list_targets_by_rule_response
    import capo_eventbridge.types.log_config
    import capo_eventbridge.types.next_token
    import capo_eventbridge.types.non_partner_event_bus_name
    import capo_eventbridge.types.partner_event_source_name_prefix
    import capo_eventbridge.types.principal
    import capo_eventbridge.types.put_events_request
    import capo_eventbridge.types.put_events_request_entry_list
    import capo_eventbridge.types.put_events_response
    import capo_eventbridge.types.put_partner_events_request
    import capo_eventbridge.types.put_partner_events_request_entry_list
    import capo_eventbridge.types.put_partner_events_response
    import capo_eventbridge.types.put_permission_request
    import capo_eventbridge.types.put_rule_request
    import capo_eventbridge.types.put_rule_response
    import capo_eventbridge.types.put_targets_request
    import capo_eventbridge.types.put_targets_response
    import capo_eventbridge.types.remove_permission_request
    import capo_eventbridge.types.remove_targets_request
    import capo_eventbridge.types.remove_targets_response
    import capo_eventbridge.types.replay_description
    import capo_eventbridge.types.replay_destination
    import capo_eventbridge.types.replay_name
    import capo_eventbridge.types.replay_state
    import capo_eventbridge.types.replication_config
    import capo_eventbridge.types.retention_days
    import capo_eventbridge.types.role_arn
    import capo_eventbridge.types.routing_config
    import capo_eventbridge.types.rule_description
    import capo_eventbridge.types.rule_name
    import capo_eventbridge.types.rule_state
    import capo_eventbridge.types.schedule_expression
    import capo_eventbridge.types.start_replay_request
    import capo_eventbridge.types.start_replay_response
    import capo_eventbridge.types.statement_id
    import capo_eventbridge.types.string
    import capo_eventbridge.types.tag_key_list
    import capo_eventbridge.types.tag_list
    import capo_eventbridge.types.tag_resource_request
    import capo_eventbridge.types.tag_resource_response
    import capo_eventbridge.types.target_arn
    import capo_eventbridge.types.target_id_list
    import capo_eventbridge.types.target_list
    import capo_eventbridge.types.test_event_pattern_request
    import capo_eventbridge.types.test_event_pattern_response
    import capo_eventbridge.types.timestamp
    import capo_eventbridge.types.untag_resource_request
    import capo_eventbridge.types.untag_resource_response
    import capo_eventbridge.types.update_api_destination_request
    import capo_eventbridge.types.update_api_destination_response
    import capo_eventbridge.types.update_archive_request
    import capo_eventbridge.types.update_archive_response
    import capo_eventbridge.types.update_connection_auth_request_parameters
    import capo_eventbridge.types.update_connection_request
    import capo_eventbridge.types.update_connection_response
    import capo_eventbridge.types.update_endpoint_request
    import capo_eventbridge.types.update_endpoint_response
    import capo_eventbridge.types.update_event_bus_request
    import capo_eventbridge.types.update_event_bus_response


class AsyncEventBridgeClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncEventBridgeClient:
    """A client for the ``EventBridge`` service.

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
        self._config = AsyncEventBridgeClientConfig(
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
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncEventBridgeClientConfig = config_overrides or {}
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

    async def activate_event_source(
        self,
        *,
        name: "capo_eventbridge.types.event_source_name.EventSourceName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> None:
        """<p>Activates a partner event source that has been deactivated. Once activated, your matching event bus will start receiving events from the event source.</p>

        Args:
            name (str): <p>The name of the partner event source to activate.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.invalid_state_exception.InvalidStateException: <p>The specified state is not a valid state for an event source.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.activate_event_source_request.ActivateEventSourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.activate_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.activate_event_source.async_activate_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ActivateEventSource")
        )
        input_: capo_eventbridge.types.activate_event_source_request.ActivateEventSourceRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_replay(
        self,
        *,
        replay_name: "capo_eventbridge.types.replay_name.ReplayName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.cancel_replay_response.CancelReplayResponse":
        """<p>Cancels the specified replay.</p>

        Args:
            replay_name (str): <p>The name of the replay to cancel.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.illegal_status_exception.IllegalStatusException: <p>An error occurred because a replay can be canceled only when the state is Running or Starting.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.cancel_replay_request.CancelReplayRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.cancel_replay_response.CancelReplayResponse"
        ]:
            import capo_eventbridge._operations.aws_events.cancel_replay

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.cancel_replay.async_cancel_replay(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelReplay")
        )
        input_: capo_eventbridge.types.cancel_replay_request.CancelReplayRequest = {
            "replay_name": replay_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_api_destination(
        self,
        *,
        name: "capo_eventbridge.types.api_destination_name.ApiDestinationName",
        connection_arn: "capo_eventbridge.types.connection_arn.ConnectionArn",
        invocation_endpoint: "capo_eventbridge.types.https_endpoint.HttpsEndpoint",
        http_method: "capo_eventbridge.types.api_destination_http_method.ApiDestinationHttpMethod",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.api_destination_description.ApiDestinationDescription"
        ] = None,
        invocation_rate_limit_per_second: Optional[
            "capo_eventbridge.types.api_destination_invocation_rate_limit_per_second.ApiDestinationInvocationRateLimitPerSecond"
        ] = None,
    ) -> "capo_eventbridge.types.create_api_destination_response.CreateApiDestinationResponse":
        """<p>Creates an API destination, which is an HTTP invocation endpoint configured as a target for events.</p> <p>API destinations do not support private destinations, such as interface VPC endpoints.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-api-destinations.html">API destinations</a> in the <i>EventBridge User Guide</i>.</p>

        Args:
            name (str): <p>The name for the API destination to create.</p>
            description (str, optional): <p>A description for the API destination to create.</p>
            connection_arn (str): <p>The ARN of the connection to use for the API destination. The destination endpoint must support the authorization type specified for the connection.</p>
            invocation_endpoint (str): <p>The URL to the HTTP invocation endpoint for the API destination.</p>
            http_method (capo_eventbridge.types.api_destination_http_method.ApiDestinationHttpMethod): <p>The method to use for the request to the HTTP invocation endpoint.</p>
            invocation_rate_limit_per_second (int, optional): <p>The maximum number of requests per second to send to the HTTP invocation endpoint.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The resource you are trying to create already exists.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.create_api_destination_request.CreateApiDestinationRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.create_api_destination_response.CreateApiDestinationResponse"
        ]:
            import capo_eventbridge._operations.aws_events.create_api_destination

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.create_api_destination.async_create_api_destination(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApiDestination")
        )
        input_: capo_eventbridge.types.create_api_destination_request.CreateApiDestinationRequest = {
            "name": name,
            "connection_arn": connection_arn,
            "invocation_endpoint": invocation_endpoint,
            "http_method": http_method,
        }
        if description is not None:
            input_["description"] = description
        if invocation_rate_limit_per_second is not None:
            input_["invocation_rate_limit_per_second"] = (
                invocation_rate_limit_per_second
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_archive(
        self,
        *,
        archive_name: "capo_eventbridge.types.archive_name.ArchiveName",
        event_source_arn: "capo_eventbridge.types.event_bus_arn.EventBusArn",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.archive_description.ArchiveDescription"
        ] = None,
        event_pattern: Optional[
            "capo_eventbridge.types.event_pattern.EventPattern"
        ] = None,
        retention_days: Optional[
            "capo_eventbridge.types.retention_days.RetentionDays"
        ] = None,
        kms_key_identifier: Optional[
            "capo_eventbridge.types.kms_key_identifier.KmsKeyIdentifier"
        ] = None,
    ) -> "capo_eventbridge.types.create_archive_response.CreateArchiveResponse":
        """<p>Creates an archive of events with the specified settings. When you create an archive, incoming events might not immediately start being sent to the archive. Allow a short period of time for changes to take effect. If you do not specify a pattern to filter events sent to the archive, all events are sent to the archive except replayed events. Replayed events are not sent to an archive.</p> <important> <p>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well. </p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html">Encrypting archives</a> in the <i>Amazon EventBridge User Guide</i>.</p> </important>

        Args:
            archive_name (str): <p>The name for the archive to create.</p>
            event_source_arn (str): <p>The ARN of the event bus that sends events to the archive.</p>
            description (str, optional): <p>A description for the archive.</p>
            event_pattern (str, optional): <p>An event pattern to use to filter events sent to the archive.</p>
            retention_days (int, optional): <p>The number of days to retain events for. Default value is 0. If set to 0, events are retained indefinitely</p>
            kms_key_identifier (str, optional): <p>The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt this archive. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.</p> <p>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt the archive.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html">Identify and view keys</a> in the <i>Key Management Service Developer Guide</i>. </p> <important> <p>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well. </p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html">Encrypting archives</a> in the <i>Amazon EventBridge User Guide</i>.</p> </important>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.invalid_event_pattern_exception.InvalidEventPatternException: <p>The event pattern is not valid.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The resource you are trying to create already exists.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.create_archive_request.CreateArchiveRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.create_archive_response.CreateArchiveResponse"
        ]:
            import capo_eventbridge._operations.aws_events.create_archive

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.create_archive.async_create_archive(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateArchive")
        )
        input_: capo_eventbridge.types.create_archive_request.CreateArchiveRequest = {
            "archive_name": archive_name,
            "event_source_arn": event_source_arn,
        }
        if description is not None:
            input_["description"] = description
        if event_pattern is not None:
            input_["event_pattern"] = event_pattern
        if retention_days is not None:
            input_["retention_days"] = retention_days
        if kms_key_identifier is not None:
            input_["kms_key_identifier"] = kms_key_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_connection(
        self,
        *,
        name: "capo_eventbridge.types.connection_name.ConnectionName",
        authorization_type: "capo_eventbridge.types.connection_authorization_type.ConnectionAuthorizationType",
        auth_parameters: "capo_eventbridge.types.create_connection_auth_request_parameters.CreateConnectionAuthRequestParameters",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.connection_description.ConnectionDescription"
        ] = None,
        invocation_connectivity_parameters: Optional[
            "capo_eventbridge.types.connectivity_resource_parameters.ConnectivityResourceParameters"
        ] = None,
        kms_key_identifier: Optional[
            "capo_eventbridge.types.kms_key_identifier.KmsKeyIdentifier"
        ] = None,
    ) -> "capo_eventbridge.types.create_connection_response.CreateConnectionResponse":
        """<p>Creates a connection. A connection defines the authorization type and credentials to use for authorization with an API destination HTTP endpoint.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-target-connection.html">Connections for endpoint targets</a> in the <i>Amazon EventBridge User Guide</i>.</p>

        Args:
            name (str): <p>The name for the connection to create.</p>
            description (str, optional): <p>A description for the connection to create.</p>
            authorization_type (capo_eventbridge.types.connection_authorization_type.ConnectionAuthorizationType): <p>The type of authorization to use for the connection.</p> <note> <p>OAUTH tokens are refreshed when a 401 or 407 response is returned.</p> </note>
            auth_parameters (capo_eventbridge.types.create_connection_auth_request_parameters.CreateConnectionAuthRequestParameters): <p>The authorization parameters to use to authorize with the endpoint. </p> <p>You must include only authorization parameters for the <code>AuthorizationType</code> you specify.</p>
            invocation_connectivity_parameters (capo_eventbridge.types.connectivity_resource_parameters.ConnectivityResourceParameters, optional): <p>For connections to private APIs, the parameters to use for invoking the API.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/connection-private.html">Connecting to private APIs</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p>
            kms_key_identifier (str, optional): <p>The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt this connection. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.</p> <p>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt the connection.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html">Identify and view keys</a> in the <i>Key Management Service Developer Guide</i>. </p>

        Raises:
            capo_eventbridge.errors.access_denied_exception.AccessDeniedException: <p>You do not have the necessary permissions for this action.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The resource you are trying to create already exists.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.throttling_exception.ThrottlingException: <p>This request cannot be completed due to throttling issues.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.create_connection_request.CreateConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.create_connection_response.CreateConnectionResponse"
        ]:
            import capo_eventbridge._operations.aws_events.create_connection

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.create_connection.async_create_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridge.types.create_connection_request.CreateConnectionRequest",
        ) -> dict[str, Any]:
            import capo_eventbridge.types.create_connection_request

            return capo_eventbridge.types.create_connection_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateConnection", redact_input=_redact_input),
        )
        input_: capo_eventbridge.types.create_connection_request.CreateConnectionRequest = {
            "name": name,
            "authorization_type": authorization_type,
            "auth_parameters": auth_parameters,
        }
        if description is not None:
            input_["description"] = description
        if invocation_connectivity_parameters is not None:
            input_["invocation_connectivity_parameters"] = (
                invocation_connectivity_parameters
            )
        if kms_key_identifier is not None:
            input_["kms_key_identifier"] = kms_key_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_endpoint(
        self,
        *,
        name: "capo_eventbridge.types.endpoint_name.EndpointName",
        routing_config: "capo_eventbridge.types.routing_config.RoutingConfig",
        event_buses: "capo_eventbridge.types.endpoint_event_bus_list.EndpointEventBusList",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.endpoint_description.EndpointDescription"
        ] = None,
        replication_config: Optional[
            "capo_eventbridge.types.replication_config.ReplicationConfig"
        ] = None,
        role_arn: Optional["capo_eventbridge.types.iam_role_arn.IamRoleArn"] = None,
    ) -> "capo_eventbridge.types.create_endpoint_response.CreateEndpointResponse":
        """<p>Creates a global endpoint. Global endpoints improve your application's availability by making it regional-fault tolerant. To do this, you define a primary and secondary Region with event buses in each Region. You also create a Amazon Route 53 health check that will tell EventBridge to route events to the secondary Region when an "unhealthy" state is encountered and events will be routed back to the primary Region when the health check reports a "healthy" state.</p>

        Args:
            name (str): <p>The name of the global endpoint. For example, <code>"Name":"us-east-2-custom_bus_A-endpoint"</code>.</p>
            description (str, optional): <p>A description of the global endpoint.</p>
            routing_config (capo_eventbridge.types.routing_config.RoutingConfig): <p>Configure the routing policy, including the health check and secondary Region..</p>
            replication_config (capo_eventbridge.types.replication_config.ReplicationConfig, optional): <p>Enable or disable event replication. The default state is <code>ENABLED</code> which means you must supply a <code>RoleArn</code>. If you don't have a <code>RoleArn</code> or you don't want event replication enabled, set the state to <code>DISABLED</code>.</p>
            event_buses (list[capo_eventbridge.types.endpoint_event_bus.EndpointEventBus]): <p>Define the event buses used. </p> <important> <p>The names of the event buses must be identical in each Region.</p> </important>
            role_arn (str, optional): <p>The ARN of the role used for replication.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The resource you are trying to create already exists.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.create_endpoint_request.CreateEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.create_endpoint_response.CreateEndpointResponse"
        ]:
            import capo_eventbridge._operations.aws_events.create_endpoint

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.create_endpoint.async_create_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateEndpoint")
        )
        input_: capo_eventbridge.types.create_endpoint_request.CreateEndpointRequest = {
            "name": name,
            "routing_config": routing_config,
            "event_buses": event_buses,
        }
        if description is not None:
            input_["description"] = description
        if replication_config is not None:
            input_["replication_config"] = replication_config
        if role_arn is not None:
            input_["role_arn"] = role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_event_bus(
        self,
        *,
        name: "capo_eventbridge.types.event_bus_name.EventBusName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_source_name: Optional[
            "capo_eventbridge.types.event_source_name.EventSourceName"
        ] = None,
        description: Optional[
            "capo_eventbridge.types.event_bus_description.EventBusDescription"
        ] = None,
        kms_key_identifier: Optional[
            "capo_eventbridge.types.kms_key_identifier.KmsKeyIdentifier"
        ] = None,
        dead_letter_config: Optional[
            "capo_eventbridge.types.dead_letter_config.DeadLetterConfig"
        ] = None,
        log_config: Optional["capo_eventbridge.types.log_config.LogConfig"] = None,
        tags: Optional["capo_eventbridge.types.tag_list.TagList"] = None,
    ) -> "capo_eventbridge.types.create_event_bus_response.CreateEventBusResponse":
        """<p>Creates a new event bus within your account. This can be a custom event bus which you can use to receive events from your custom applications and services, or it can be a partner event bus which can be matched to a partner event source.</p>

        Args:
            name (str): <p>The name of the new event bus. </p> <p>Custom event bus names can't contain the <code>/</code> character, but you can use the <code>/</code> character in partner event bus names. In addition, for partner event buses, the name must exactly match the name of the partner event source that this event bus is matched to.</p> <p>You can't use the name <code>default</code> for a custom event bus, as this name is already used for your account's default event bus.</p>
            event_source_name (str, optional): <p>If you are creating a partner event bus, this specifies the partner event source that the new event bus will be matched with.</p>
            description (str, optional): <p>The event bus description.</p>
            kms_key_identifier (str, optional): <p>The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt events on this event bus. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.</p> <p>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt events on the event bus.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html">Identify and view keys</a> in the <i>Key Management Service Developer Guide</i>. </p> <note> <p>Schema discovery is not supported for event buses encrypted using a customer managed key. EventBridge returns an error if: </p> <ul> <li> <p>You call <code> <a href="https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-discoverers.html#CreateDiscoverer">CreateDiscoverer</a> </code> on an event bus set to use a customer managed key for encryption.</p> </li> <li> <p>You call <code> <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_UpdatedEventBus.html">UpdatedEventBus</a> </code> to set a customer managed key on an event bus with schema discovery enabled.</p> </li> </ul> <p>To enable schema discovery on an event bus, choose to use an Amazon Web Services owned key. For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption-event-bus-cmkey.html">Encrypting events</a> in the <i>Amazon EventBridge User Guide</i>.</p> </note> <important> <p>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well. </p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html">Encrypting archives</a> in the <i>Amazon EventBridge User Guide</i>.</p> </important>
            log_config (capo_eventbridge.types.log_config.LogConfig, optional): <p>The logging configuration settings for the event bus.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html">Configuring logs for event buses</a> in the <i>EventBridge User Guide</i>.</p>
            tags (list[capo_eventbridge.types.tag.Tag], optional): <p>Tags to associate with the event bus.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.invalid_state_exception.InvalidStateException: <p>The specified state is not a valid state for an event source.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The resource you are trying to create already exists.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.create_event_bus_request.CreateEventBusRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.create_event_bus_response.CreateEventBusResponse"
        ]:
            import capo_eventbridge._operations.aws_events.create_event_bus

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.create_event_bus.async_create_event_bus(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateEventBus")
        )
        input_: capo_eventbridge.types.create_event_bus_request.CreateEventBusRequest = {
            "name": name
        }
        if event_source_name is not None:
            input_["event_source_name"] = event_source_name
        if description is not None:
            input_["description"] = description
        if kms_key_identifier is not None:
            input_["kms_key_identifier"] = kms_key_identifier
        if dead_letter_config is not None:
            input_["dead_letter_config"] = dead_letter_config
        if log_config is not None:
            input_["log_config"] = log_config
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_partner_event_source(
        self,
        *,
        name: "capo_eventbridge.types.event_source_name.EventSourceName",
        account: "capo_eventbridge.types.account_id.AccountId",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.create_partner_event_source_response.CreatePartnerEventSourceResponse":
        """<p>Called by an SaaS partner to create a partner event source. This operation is not used by Amazon Web Services customers.</p> <p>Each partner event source can be used by one Amazon Web Services account to create a matching partner event bus in that Amazon Web Services account. A SaaS partner must create one partner event source for each Amazon Web Services account that wants to receive those event types. </p> <p>A partner event source creates events based on resources within the SaaS partner's service or application.</p> <p>An Amazon Web Services account that creates a partner event bus that matches the partner event source can use that event bus to receive events from the partner, and then process them using Amazon Web Services Events rules and targets.</p> <p>Partner event source names follow this format:</p> <p> <code> <i>partner_name</i>/<i>event_namespace</i>/<i>event_name</i> </code> </p> <ul> <li> <p> <i>partner_name</i> is determined during partner registration, and identifies the partner to Amazon Web Services customers. </p> </li> <li> <p> <i>event_namespace</i> is determined by the partner, and is a way for the partner to categorize their events.</p> </li> <li> <p> <i>event_name</i> is determined by the partner, and should uniquely identify an event-generating resource within the partner system. </p> <p>The <i>event_name</i> must be unique across all Amazon Web Services customers. This is because the event source is a shared resource between the partner and customer accounts, and each partner event source unique in the partner account.</p> </li> </ul> <p>The combination of <i>event_namespace</i> and <i>event_name</i> should help Amazon Web Services customers decide whether to create an event bus to receive these events.</p>

        Args:
            name (str): <p>The name of the partner event source. This name must be unique and must be in the format <code> <i>partner_name</i>/<i>event_namespace</i>/<i>event_name</i> </code>. The Amazon Web Services account that wants to use this partner event source must create a partner event bus with a name that matches the name of the partner event source.</p>
            account (str): <p>The Amazon Web Services account ID that is permitted to create a matching partner event bus for this partner event source.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The resource you are trying to create already exists.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.create_partner_event_source_request.CreatePartnerEventSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.create_partner_event_source_response.CreatePartnerEventSourceResponse"
        ]:
            import capo_eventbridge._operations.aws_events.create_partner_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.create_partner_event_source.async_create_partner_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePartnerEventSource")
        )
        input_: capo_eventbridge.types.create_partner_event_source_request.CreatePartnerEventSourceRequest = {
            "name": name,
            "account": account,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deactivate_event_source(
        self,
        *,
        name: "capo_eventbridge.types.event_source_name.EventSourceName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> None:
        """<p>You can use this operation to temporarily stop receiving events from the specified partner event source. The matching event bus is not deleted. </p> <p>When you deactivate a partner event source, the source goes into PENDING state. If it remains in PENDING state for more than two weeks, it is deleted.</p> <p>To activate a deactivated partner event source, use <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_ActivateEventSource.html">ActivateEventSource</a>.</p>

        Args:
            name (str): <p>The name of the partner event source to deactivate.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.invalid_state_exception.InvalidStateException: <p>The specified state is not a valid state for an event source.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.deactivate_event_source_request.DeactivateEventSourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.deactivate_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.deactivate_event_source.async_deactivate_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeactivateEventSource")
        )
        input_: capo_eventbridge.types.deactivate_event_source_request.DeactivateEventSourceRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deauthorize_connection(
        self,
        *,
        name: "capo_eventbridge.types.connection_name.ConnectionName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.deauthorize_connection_response.DeauthorizeConnectionResponse":
        """<p>Removes all authorization parameters from the connection. This lets you remove the secret from the connection so you can reuse it without having to create a new connection.</p>

        Args:
            name (str): <p>The name of the connection to remove authorization from.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.deauthorize_connection_request.DeauthorizeConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.deauthorize_connection_response.DeauthorizeConnectionResponse"
        ]:
            import capo_eventbridge._operations.aws_events.deauthorize_connection

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.deauthorize_connection.async_deauthorize_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeauthorizeConnection")
        )
        input_: capo_eventbridge.types.deauthorize_connection_request.DeauthorizeConnectionRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_api_destination(
        self,
        *,
        name: "capo_eventbridge.types.api_destination_name.ApiDestinationName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.delete_api_destination_response.DeleteApiDestinationResponse":
        """<p>Deletes the specified API destination.</p>

        Args:
            name (str): <p>The name of the destination to delete.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.delete_api_destination_request.DeleteApiDestinationRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.delete_api_destination_response.DeleteApiDestinationResponse"
        ]:
            import capo_eventbridge._operations.aws_events.delete_api_destination

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.delete_api_destination.async_delete_api_destination(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApiDestination")
        )
        input_: capo_eventbridge.types.delete_api_destination_request.DeleteApiDestinationRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_archive(
        self,
        *,
        archive_name: "capo_eventbridge.types.archive_name.ArchiveName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.delete_archive_response.DeleteArchiveResponse":
        """<p>Deletes the specified archive.</p>

        Args:
            archive_name (str): <p>The name of the archive to delete.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.delete_archive_request.DeleteArchiveRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.delete_archive_response.DeleteArchiveResponse"
        ]:
            import capo_eventbridge._operations.aws_events.delete_archive

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.delete_archive.async_delete_archive(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteArchive")
        )
        input_: capo_eventbridge.types.delete_archive_request.DeleteArchiveRequest = {
            "archive_name": archive_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_connection(
        self,
        *,
        name: "capo_eventbridge.types.connection_name.ConnectionName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.delete_connection_response.DeleteConnectionResponse":
        """<p>Deletes a connection.</p>

        Args:
            name (str): <p>The name of the connection to delete.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.delete_connection_request.DeleteConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.delete_connection_response.DeleteConnectionResponse"
        ]:
            import capo_eventbridge._operations.aws_events.delete_connection

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.delete_connection.async_delete_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteConnection")
        )
        input_: capo_eventbridge.types.delete_connection_request.DeleteConnectionRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_endpoint(
        self,
        *,
        name: "capo_eventbridge.types.endpoint_name.EndpointName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.delete_endpoint_response.DeleteEndpointResponse":
        """<p>Delete an existing global endpoint. For more information about global endpoints, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html">Making applications Regional-fault tolerant with global endpoints and event replication</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p>

        Args:
            name (str): <p>The name of the endpoint you want to delete. For example, <code>"Name":"us-east-2-custom_bus_A-endpoint"</code>..</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.delete_endpoint_request.DeleteEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.delete_endpoint_response.DeleteEndpointResponse"
        ]:
            import capo_eventbridge._operations.aws_events.delete_endpoint

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.delete_endpoint.async_delete_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEndpoint")
        )
        input_: capo_eventbridge.types.delete_endpoint_request.DeleteEndpointRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_event_bus(
        self,
        *,
        name: "capo_eventbridge.types.event_bus_name.EventBusName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> None:
        """<p>Deletes the specified custom event bus or partner event bus. All rules associated with this event bus need to be deleted. You can't delete your account's default event bus.</p>

        Args:
            name (str): <p>The name of the event bus to delete.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.delete_event_bus_request.DeleteEventBusRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.delete_event_bus

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.delete_event_bus.async_delete_event_bus(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEventBus")
        )
        input_: capo_eventbridge.types.delete_event_bus_request.DeleteEventBusRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_partner_event_source(
        self,
        *,
        name: "capo_eventbridge.types.event_source_name.EventSourceName",
        account: "capo_eventbridge.types.account_id.AccountId",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> None:
        """<p>This operation is used by SaaS partners to delete a partner event source. This operation is not used by Amazon Web Services customers.</p> <p>When you delete an event source, the status of the corresponding partner event bus in the Amazon Web Services customer account becomes DELETED.</p> <p></p>

        Args:
            name (str): <p>The name of the event source to delete.</p>
            account (str): <p>The Amazon Web Services account ID of the Amazon Web Services customer that the event source was created for.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.delete_partner_event_source_request.DeletePartnerEventSourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.delete_partner_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.delete_partner_event_source.async_delete_partner_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePartnerEventSource")
        )
        input_: capo_eventbridge.types.delete_partner_event_source_request.DeletePartnerEventSourceRequest = {
            "name": name,
            "account": account,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_rule(
        self,
        *,
        name: "capo_eventbridge.types.rule_name.RuleName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
        force: Optional["capo_eventbridge.types.boolean.Boolean"] = None,
    ) -> None:
        """<p>Deletes the specified rule.</p> <p>Before you can delete the rule, you must remove all targets, using <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_RemoveTargets.html">RemoveTargets</a>.</p> <p>When you delete a rule, incoming events might continue to match to the deleted rule. Allow a short period of time for changes to take effect.</p> <p>If you call delete rule multiple times for the same rule, all calls will succeed. When you call delete rule for a non-existent custom eventbus, <code>ResourceNotFoundException</code> is returned.</p> <p>Managed rules are rules created and managed by another Amazon Web Services service on your behalf. These rules are created by those other Amazon Web Services services to support functionality in those services. You can delete these rules using the <code>Force</code> option, but you should do so only if you are sure the other service is not still using that rule.</p>

        Args:
            name (str): <p>The name of the rule.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used.</p>
            force (bool, optional): <p>If this is a managed rule, created by an Amazon Web Services service on your behalf, you must specify <code>Force</code> as <code>True</code> to delete the rule. This parameter is ignored for rules that are not managed rules. You can check whether a rule is a managed rule by using <code>DescribeRule</code> or <code>ListRules</code> and checking the <code>ManagedBy</code> field of the response.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.managed_rule_exception.ManagedRuleException: <p>This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to <code>DeleteRule</code> or <code>RemoveTargets</code>, you can use the <code>Force</code> parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using <code>DisableRule</code>, <code>EnableRule</code>, <code>PutTargets</code>, <code>PutRule</code>, <code>TagResource</code>, or <code>UntagResource</code>. </p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.delete_rule_request.DeleteRuleRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.delete_rule

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.delete_rule.async_delete_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRule")
        )
        input_: capo_eventbridge.types.delete_rule_request.DeleteRuleRequest = {
            "name": name
        }
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name
        if force is not None:
            input_["force"] = force

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_api_destination(
        self,
        *,
        name: "capo_eventbridge.types.api_destination_name.ApiDestinationName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.describe_api_destination_response.DescribeApiDestinationResponse":
        """<p>Retrieves details about an API destination.</p>

        Args:
            name (str): <p>The name of the API destination to retrieve.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_api_destination_request.DescribeApiDestinationRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_api_destination_response.DescribeApiDestinationResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_api_destination

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_api_destination.async_describe_api_destination(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApiDestination")
        )
        input_: capo_eventbridge.types.describe_api_destination_request.DescribeApiDestinationRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_archive(
        self,
        *,
        archive_name: "capo_eventbridge.types.archive_name.ArchiveName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.describe_archive_response.DescribeArchiveResponse":
        """<p>Retrieves details about an archive.</p>

        Args:
            archive_name (str): <p>The name of the archive to retrieve.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The resource you are trying to create already exists.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_archive_request.DescribeArchiveRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_archive_response.DescribeArchiveResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_archive

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_archive.async_describe_archive(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeArchive")
        )
        input_: capo_eventbridge.types.describe_archive_request.DescribeArchiveRequest = {
            "archive_name": archive_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_connection(
        self,
        *,
        name: "capo_eventbridge.types.connection_name.ConnectionName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> (
        "capo_eventbridge.types.describe_connection_response.DescribeConnectionResponse"
    ):
        """<p>Retrieves details about a connection.</p>

        Args:
            name (str): <p>The name of the connection to retrieve.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_connection_request.DescribeConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_connection_response.DescribeConnectionResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_connection

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_connection.async_describe_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_eventbridge.types.describe_connection_response.DescribeConnectionResponse",
        ) -> dict[str, Any]:
            import capo_eventbridge.types.describe_connection_response

            return (
                capo_eventbridge.types.describe_connection_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeConnection", redact_output=_redact_output),
        )
        input_: capo_eventbridge.types.describe_connection_request.DescribeConnectionRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_endpoint(
        self,
        *,
        name: "capo_eventbridge.types.endpoint_name.EndpointName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        home_region: Optional["capo_eventbridge.types.home_region.HomeRegion"] = None,
    ) -> "capo_eventbridge.types.describe_endpoint_response.DescribeEndpointResponse":
        """<p>Get the information about an existing global endpoint. For more information about global endpoints, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html">Making applications Regional-fault tolerant with global endpoints and event replication</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p>

        Args:
            name (str): <p>The name of the endpoint you want to get information about. For example, <code>"Name":"us-east-2-custom_bus_A-endpoint"</code>.</p>
            home_region (str, optional): <p>The primary Region of the endpoint you want to get information about. For example <code>"HomeRegion": "us-east-1"</code>.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_endpoint_request.DescribeEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_endpoint_response.DescribeEndpointResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_endpoint

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_endpoint.async_describe_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEndpoint")
        )
        input_: capo_eventbridge.types.describe_endpoint_request.DescribeEndpointRequest = {
            "name": name
        }
        if home_region is not None:
            input_["home_region"] = home_region

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_event_bus(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
    ) -> "capo_eventbridge.types.describe_event_bus_response.DescribeEventBusResponse":
        """<p>Displays details about an event bus in your account. This can include the external Amazon Web Services accounts that are permitted to write events to your default event bus, and the associated policy. For custom event buses and partner event buses, it displays the name, ARN, policy, state, and creation time.</p> <p> To enable your account to receive events from other accounts on its default event bus, use <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutPermission.html">PutPermission</a>.</p> <p>For more information about partner event buses, see <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_CreateEventBus.html">CreateEventBus</a>.</p>

        Args:
            name (str, optional): <p>The name or ARN of the event bus to show details for. If you omit this, the default event bus is displayed.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_event_bus_request.DescribeEventBusRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_event_bus_response.DescribeEventBusResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_event_bus

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_event_bus.async_describe_event_bus(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEventBus")
        )
        input_: capo_eventbridge.types.describe_event_bus_request.DescribeEventBusRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_event_source(
        self,
        *,
        name: "capo_eventbridge.types.event_source_name.EventSourceName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.describe_event_source_response.DescribeEventSourceResponse":
        """<p>This operation lists details about a partner event source that is shared with your account.</p>

        Args:
            name (str): <p>The name of the partner event source to display the details of.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_event_source_request.DescribeEventSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_event_source_response.DescribeEventSourceResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_event_source.async_describe_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEventSource")
        )
        input_: capo_eventbridge.types.describe_event_source_request.DescribeEventSourceRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_partner_event_source(
        self,
        *,
        name: "capo_eventbridge.types.event_source_name.EventSourceName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.describe_partner_event_source_response.DescribePartnerEventSourceResponse":
        """<p>An SaaS partner can use this operation to list details about a partner event source that they have created. Amazon Web Services customers do not use this operation. Instead, Amazon Web Services customers can use <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_DescribeEventSource.html">DescribeEventSource</a> to see details about a partner event source that is shared with them.</p>

        Args:
            name (str): <p>The name of the event source to display.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_partner_event_source_request.DescribePartnerEventSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_partner_event_source_response.DescribePartnerEventSourceResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_partner_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_partner_event_source.async_describe_partner_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePartnerEventSource")
        )
        input_: capo_eventbridge.types.describe_partner_event_source_request.DescribePartnerEventSourceRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_replay(
        self,
        *,
        replay_name: "capo_eventbridge.types.replay_name.ReplayName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.describe_replay_response.DescribeReplayResponse":
        """<p>Retrieves details about a replay. Use <code>DescribeReplay</code> to determine the progress of a running replay. A replay processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you use <code>StartReplay</code> and specify an <code>EventStartTime</code> and an <code>EventEndTime</code> that covers a 20 minute time range, the events are replayed from the first minute of that 20 minute range first. Then the events from the second minute are replayed. You can use <code>DescribeReplay</code> to determine the progress of a replay. The value returned for <code>EventLastReplayedTime</code> indicates the time within the specified time range associated with the last event replayed.</p>

        Args:
            replay_name (str): <p>The name of the replay to retrieve.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_replay_request.DescribeReplayRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_replay_response.DescribeReplayResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_replay

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_replay.async_describe_replay(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeReplay")
        )
        input_: capo_eventbridge.types.describe_replay_request.DescribeReplayRequest = {
            "replay_name": replay_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_rule(
        self,
        *,
        name: "capo_eventbridge.types.rule_name.RuleName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
    ) -> "capo_eventbridge.types.describe_rule_response.DescribeRuleResponse":
        """<p>Describes the specified rule.</p> <p>DescribeRule does not list the targets of a rule. To see the targets associated with a rule, use <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_ListTargetsByRule.html">ListTargetsByRule</a>.</p>

        Args:
            name (str): <p>The name of the rule.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.describe_rule_request.DescribeRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.describe_rule_response.DescribeRuleResponse"
        ]:
            import capo_eventbridge._operations.aws_events.describe_rule

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.describe_rule.async_describe_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeRule")
        )
        input_: capo_eventbridge.types.describe_rule_request.DescribeRuleRequest = {
            "name": name
        }
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_rule(
        self,
        *,
        name: "capo_eventbridge.types.rule_name.RuleName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
    ) -> None:
        """<p>Disables the specified rule. A disabled rule won't match any events, and won't self-trigger if it has a schedule expression.</p> <p>When you disable a rule, incoming events might continue to match to the disabled rule. Allow a short period of time for changes to take effect.</p>

        Args:
            name (str): <p>The name of the rule.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.managed_rule_exception.ManagedRuleException: <p>This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to <code>DeleteRule</code> or <code>RemoveTargets</code>, you can use the <code>Force</code> parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using <code>DisableRule</code>, <code>EnableRule</code>, <code>PutTargets</code>, <code>PutRule</code>, <code>TagResource</code>, or <code>UntagResource</code>. </p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.disable_rule_request.DisableRuleRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.disable_rule

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.disable_rule.async_disable_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisableRule")
        )
        input_: capo_eventbridge.types.disable_rule_request.DisableRuleRequest = {
            "name": name
        }
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_rule(
        self,
        *,
        name: "capo_eventbridge.types.rule_name.RuleName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
    ) -> None:
        """<p>Enables the specified rule. If the rule does not exist, the operation fails.</p> <p>When you enable a rule, incoming events might not immediately start matching to a newly enabled rule. Allow a short period of time for changes to take effect.</p>

        Args:
            name (str): <p>The name of the rule.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.managed_rule_exception.ManagedRuleException: <p>This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to <code>DeleteRule</code> or <code>RemoveTargets</code>, you can use the <code>Force</code> parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using <code>DisableRule</code>, <code>EnableRule</code>, <code>PutTargets</code>, <code>PutRule</code>, <code>TagResource</code>, or <code>UntagResource</code>. </p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.enable_rule_request.EnableRuleRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.enable_rule

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.enable_rule.async_enable_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("EnableRule")
        )
        input_: capo_eventbridge.types.enable_rule_request.EnableRuleRequest = {
            "name": name
        }
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_api_destinations(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name_prefix: Optional[
            "capo_eventbridge.types.api_destination_name.ApiDestinationName"
        ] = None,
        connection_arn: Optional[
            "capo_eventbridge.types.connection_arn.ConnectionArn"
        ] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_api_destinations_response.ListApiDestinationsResponse":
        """<p>Retrieves a list of API destination in the account in the current Region.</p>

        Args:
            name_prefix (str, optional): <p>A name prefix to filter results returned. Only API destinations with a name that starts with the prefix are returned.</p>
            connection_arn (str, optional): <p>The ARN of the connection specified for the API destination.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>The maximum number of API destinations to include in the response.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_api_destinations_request.ListApiDestinationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_api_destinations_response.ListApiDestinationsResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_api_destinations

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_api_destinations.async_list_api_destinations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApiDestinations")
        )
        input_: capo_eventbridge.types.list_api_destinations_request.ListApiDestinationsRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if connection_arn is not None:
            input_["connection_arn"] = connection_arn
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_archives(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name_prefix: Optional["capo_eventbridge.types.archive_name.ArchiveName"] = None,
        event_source_arn: Optional[
            "capo_eventbridge.types.event_bus_arn.EventBusArn"
        ] = None,
        state: Optional["capo_eventbridge.types.archive_state.ArchiveState"] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_archives_response.ListArchivesResponse":
        """<p>Lists your archives. You can either list all the archives or you can provide a prefix to match to the archive names. Filter parameters are exclusive.</p>

        Args:
            name_prefix (str, optional): <p>A name prefix to filter the archives returned. Only archives with name that match the prefix are returned.</p>
            event_source_arn (str, optional): <p>The ARN of the event source associated with the archive.</p>
            state (capo_eventbridge.types.archive_state.ArchiveState, optional): <p>The state of the archive.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>The maximum number of results to return.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_archives_request.ListArchivesRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_archives_response.ListArchivesResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_archives

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_archives.async_list_archives(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListArchives")
        )
        input_: capo_eventbridge.types.list_archives_request.ListArchivesRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if event_source_arn is not None:
            input_["event_source_arn"] = event_source_arn
        if state is not None:
            input_["state"] = state
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_connections(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name_prefix: Optional[
            "capo_eventbridge.types.connection_name.ConnectionName"
        ] = None,
        connection_state: Optional[
            "capo_eventbridge.types.connection_state.ConnectionState"
        ] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_connections_response.ListConnectionsResponse":
        """<p>Retrieves a list of connections from the account.</p>

        Args:
            name_prefix (str, optional): <p>A name prefix to filter results returned. Only connections with a name that starts with the prefix are returned.</p>
            connection_state (capo_eventbridge.types.connection_state.ConnectionState, optional): <p>The state of the connection.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>The maximum number of connections to return.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_connections_request.ListConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_connections_response.ListConnectionsResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_connections

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_connections.async_list_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListConnections")
        )
        input_: capo_eventbridge.types.list_connections_request.ListConnectionsRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if connection_state is not None:
            input_["connection_state"] = connection_state
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_endpoints(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name_prefix: Optional[
            "capo_eventbridge.types.endpoint_name.EndpointName"
        ] = None,
        home_region: Optional["capo_eventbridge.types.home_region.HomeRegion"] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_endpoints_response.ListEndpointsResponse":
        """<p>List the global endpoints associated with this account. For more information about global endpoints, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html">Making applications Regional-fault tolerant with global endpoints and event replication</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p>

        Args:
            name_prefix (str, optional): <p>A value that will return a subset of the endpoints associated with this account. For example, <code>"NamePrefix": "ABC"</code> will return all endpoints with "ABC" in the name.</p>
            home_region (str, optional): <p>The primary Region of the endpoints associated with this account. For example <code>"HomeRegion": "us-east-1"</code>.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            max_results (int, optional): <p>The maximum number of results returned by the call.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_endpoints_request.ListEndpointsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_endpoints_response.ListEndpointsResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_endpoints

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_endpoints.async_list_endpoints(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEndpoints")
        )
        input_: capo_eventbridge.types.list_endpoints_request.ListEndpointsRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if home_region is not None:
            input_["home_region"] = home_region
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

    async def list_event_buses(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name_prefix: Optional[
            "capo_eventbridge.types.event_bus_name.EventBusName"
        ] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_event_buses_response.ListEventBusesResponse":
        """<p>Lists all the event buses in your account, including the default event bus, custom event buses, and partner event buses.</p>

        Args:
            name_prefix (str, optional): <p>Specifying this limits the results to only those event buses with names that start with the specified prefix.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>Specifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_event_buses_request.ListEventBusesRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_event_buses_response.ListEventBusesResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_event_buses

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_event_buses.async_list_event_buses(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEventBuses")
        )
        input_: capo_eventbridge.types.list_event_buses_request.ListEventBusesRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_event_sources(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name_prefix: Optional[
            "capo_eventbridge.types.event_source_name_prefix.EventSourceNamePrefix"
        ] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_event_sources_response.ListEventSourcesResponse":
        """<p>You can use this to see all the partner event sources that have been shared with your Amazon Web Services account. For more information about partner event sources, see <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_CreateEventBus.html">CreateEventBus</a>.</p>

        Args:
            name_prefix (str, optional): <p>Specifying this limits the results to only those partner event sources with names that start with the specified prefix.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>Specifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_event_sources_request.ListEventSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_event_sources_response.ListEventSourcesResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_event_sources

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_event_sources.async_list_event_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEventSources")
        )
        input_: capo_eventbridge.types.list_event_sources_request.ListEventSourcesRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_partner_event_source_accounts(
        self,
        *,
        event_source_name: "capo_eventbridge.types.event_source_name.EventSourceName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_partner_event_source_accounts_response.ListPartnerEventSourceAccountsResponse":
        """<p>An SaaS partner can use this operation to display the Amazon Web Services account ID that a particular partner event source name is associated with. This operation is not used by Amazon Web Services customers.</p>

        Args:
            event_source_name (str): <p>The name of the partner event source to display account information about.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>Specifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_partner_event_source_accounts_request.ListPartnerEventSourceAccountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_partner_event_source_accounts_response.ListPartnerEventSourceAccountsResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_partner_event_source_accounts

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_partner_event_source_accounts.async_list_partner_event_source_accounts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPartnerEventSourceAccounts")
        )
        input_: capo_eventbridge.types.list_partner_event_source_accounts_request.ListPartnerEventSourceAccountsRequest = {
            "event_source_name": event_source_name
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_partner_event_sources(
        self,
        *,
        name_prefix: "capo_eventbridge.types.partner_event_source_name_prefix.PartnerEventSourceNamePrefix",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_partner_event_sources_response.ListPartnerEventSourcesResponse":
        """<p>An SaaS partner can use this operation to list all the partner event source names that they have created. This operation is not used by Amazon Web Services customers.</p>

        Args:
            name_prefix (str): <p>If you specify this, the results are limited to only those partner event sources that start with the string you specify.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>pecifying this limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_partner_event_sources_request.ListPartnerEventSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_partner_event_sources_response.ListPartnerEventSourcesResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_partner_event_sources

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_partner_event_sources.async_list_partner_event_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPartnerEventSources")
        )
        input_: capo_eventbridge.types.list_partner_event_sources_request.ListPartnerEventSourcesRequest = {
            "name_prefix": name_prefix
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_replays(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name_prefix: Optional["capo_eventbridge.types.replay_name.ReplayName"] = None,
        state: Optional["capo_eventbridge.types.replay_state.ReplayState"] = None,
        event_source_arn: Optional[
            "capo_eventbridge.types.archive_arn.ArchiveArn"
        ] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_replays_response.ListReplaysResponse":
        """<p>Lists your replays. You can either list all the replays or you can provide a prefix to match to the replay names. Filter parameters are exclusive.</p>

        Args:
            name_prefix (str, optional): <p>A name prefix to filter the replays returned. Only replays with name that match the prefix are returned.</p>
            state (capo_eventbridge.types.replay_state.ReplayState, optional): <p>The state of the replay.</p>
            event_source_arn (str, optional): <p>The ARN of the archive from which the events are replayed.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>The maximum number of replays to retrieve.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_replays_request.ListReplaysRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_replays_response.ListReplaysResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_replays

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_replays.async_list_replays(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListReplays")
        )
        input_: capo_eventbridge.types.list_replays_request.ListReplaysRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if state is not None:
            input_["state"] = state
        if event_source_arn is not None:
            input_["event_source_arn"] = event_source_arn
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_rule_names_by_target(
        self,
        *,
        target_arn: "capo_eventbridge.types.target_arn.TargetArn",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_rule_names_by_target_response.ListRuleNamesByTargetResponse":
        """<p>Lists the rules for the specified target. You can see which of the rules in Amazon EventBridge can invoke a specific target in your account.</p> <p>The maximum number of results per page for requests is 100.</p>

        Args:
            target_arn (str): <p>The Amazon Resource Name (ARN) of the target resource.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus to list rules for. If you omit this, the default event bus is used.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>The maximum number of results to return.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_rule_names_by_target_request.ListRuleNamesByTargetRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_rule_names_by_target_response.ListRuleNamesByTargetResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_rule_names_by_target

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_rule_names_by_target.async_list_rule_names_by_target(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRuleNamesByTarget")
        )
        input_: capo_eventbridge.types.list_rule_names_by_target_request.ListRuleNamesByTargetRequest = {
            "target_arn": target_arn
        }
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_rules(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name_prefix: Optional["capo_eventbridge.types.rule_name.RuleName"] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> "capo_eventbridge.types.list_rules_response.ListRulesResponse":
        """<p>Lists your Amazon EventBridge rules. You can either list all the rules or you can provide a prefix to match to the rule names.</p> <p>The maximum number of results per page for requests is 100.</p> <p>ListRules does not list the targets of a rule. To see the targets associated with a rule, use <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_ListTargetsByRule.html">ListTargetsByRule</a>.</p>

        Args:
            name_prefix (str, optional): <p>The prefix matching the rule name.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus to list the rules for. If you omit this, the default event bus is used.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>The maximum number of results to return.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_rules_request.ListRulesRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_rules_response.ListRulesResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_rules

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_rules.async_list_rules(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRules")
        )
        input_: capo_eventbridge.types.list_rules_request.ListRulesRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_eventbridge.types.arn.Arn",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Displays the tags associated with an EventBridge resource. In EventBridge, rules and event buses can be tagged.</p>

        Args:
            resource_arn (str): <p>The ARN of the EventBridge resource for which you want to view tags.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_eventbridge.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_targets_by_rule(
        self,
        *,
        rule: "capo_eventbridge.types.rule_name.RuleName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
        next_token: Optional["capo_eventbridge.types.next_token.NextToken"] = None,
        limit: Optional["capo_eventbridge.types.limit_max100.LimitMax100"] = None,
    ) -> (
        "capo_eventbridge.types.list_targets_by_rule_response.ListTargetsByRuleResponse"
    ):
        """<p>Lists the targets assigned to the specified rule.</p> <p>The maximum number of results per page for requests is 100.</p>

        Args:
            rule (str): <p>The name of the rule.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used.</p>
            next_token (str, optional): <p>The token returned by a previous call, which you can use to retrieve the next set of results.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>
            limit (int, optional): <p>The maximum number of results to return.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.list_targets_by_rule_request.ListTargetsByRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.list_targets_by_rule_response.ListTargetsByRuleResponse"
        ]:
            import capo_eventbridge._operations.aws_events.list_targets_by_rule

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.list_targets_by_rule.async_list_targets_by_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_eventbridge.types.list_targets_by_rule_response.ListTargetsByRuleResponse",
        ) -> dict[str, Any]:
            import capo_eventbridge.types.list_targets_by_rule_response

            return (
                capo_eventbridge.types.list_targets_by_rule_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListTargetsByRule", redact_output=_redact_output),
        )
        input_: capo_eventbridge.types.list_targets_by_rule_request.ListTargetsByRuleRequest = {
            "rule": rule
        }
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_events(
        self,
        *,
        entries: "capo_eventbridge.types.put_events_request_entry_list.PutEventsRequestEntryList",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        endpoint_id: Optional["capo_eventbridge.types.endpoint_id.EndpointId"] = None,
    ) -> "capo_eventbridge.types.put_events_response.PutEventsResponse":
        """<p>Sends custom events to Amazon EventBridge so that they can be matched to rules.</p> <p>You can batch multiple event entries into one request for efficiency. However, the total entry size must be less than 1MB. You can calculate the entry size before you send the events. For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-putevents.html#eb-putevent-size">Calculating PutEvents event entry size</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p> <p>PutEvents accepts the data in JSON format. For the JSON number (integer) data type, the constraints are: a minimum value of -9,223,372,036,854,775,808 and a maximum value of 9,223,372,036,854,775,807.</p> <note> <p>PutEvents will only process nested JSON up to 1000 levels deep.</p> </note>

        Args:
            entries (list[capo_eventbridge.types.put_events_request_entry.PutEventsRequestEntry]): <p>The entry that defines an event in your system. You can specify several parameters for the entry such as the source and type of the event, resources associated with the event, and so on.</p>
            endpoint_id (str, optional): <p>The URL subdomain of the endpoint. For example, if the URL for Endpoint is https://abcde.veo.endpoints.event.amazonaws.com, then the EndpointId is <code>abcde.veo</code>.</p> <important> <p>When using Java, you must include <code>auth-crt</code> on the class path.</p> </important>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.put_events_request.PutEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.put_events_response.PutEventsResponse"
        ]:
            import capo_eventbridge._operations.aws_events.put_events

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.put_events.async_put_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutEvents")
        )
        input_: capo_eventbridge.types.put_events_request.PutEventsRequest = {
            "entries": entries
        }
        if endpoint_id is not None:
            input_["endpoint_id"] = endpoint_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_partner_events(
        self,
        *,
        entries: "capo_eventbridge.types.put_partner_events_request_entry_list.PutPartnerEventsRequestEntryList",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.put_partner_events_response.PutPartnerEventsResponse":
        """<p>This is used by SaaS partners to write events to a customer's partner event bus. Amazon Web Services customers do not use this operation.</p> <p>For information on calculating event batch size, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-putevent-size.html">Calculating EventBridge PutEvents event entry size</a> in the <i>EventBridge User Guide</i>.</p>

        Args:
            entries (list[capo_eventbridge.types.put_partner_events_request_entry.PutPartnerEventsRequestEntry]): <p>The list of events to write to the event bus.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.put_partner_events_request.PutPartnerEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.put_partner_events_response.PutPartnerEventsResponse"
        ]:
            import capo_eventbridge._operations.aws_events.put_partner_events

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.put_partner_events.async_put_partner_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutPartnerEvents")
        )
        input_: capo_eventbridge.types.put_partner_events_request.PutPartnerEventsRequest = {
            "entries": entries
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_permission(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.non_partner_event_bus_name.NonPartnerEventBusName"
        ] = None,
        action: Optional["capo_eventbridge.types.action.Action"] = None,
        principal: Optional["capo_eventbridge.types.principal.Principal"] = None,
        statement_id: Optional[
            "capo_eventbridge.types.statement_id.StatementId"
        ] = None,
        condition: Optional["capo_eventbridge.types.condition.Condition"] = None,
        policy: Optional["capo_eventbridge.types.string.String"] = None,
    ) -> None:
        """<p>Running <code>PutPermission</code> permits the specified Amazon Web Services account or Amazon Web Services organization to put events to the specified <i>event bus</i>. Amazon EventBridge rules in your account are triggered by these events arriving to an event bus in your account. </p> <p>For another account to send events to your account, that external account must have an EventBridge rule with your account's event bus as a target.</p> <p>To enable multiple Amazon Web Services accounts to put events to your event bus, run <code>PutPermission</code> once for each of these accounts. Or, if all the accounts are members of the same Amazon Web Services organization, you can run <code>PutPermission</code> once specifying <code>Principal</code> as "*" and specifying the Amazon Web Services organization ID in <code>Condition</code>, to grant permissions to all accounts in that organization.</p> <p>If you grant permissions using an organization, then accounts in that organization must specify a <code>RoleArn</code> with proper permissions when they use <code>PutTarget</code> to add your account's event bus as a target. For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-cross-account-event-delivery.html">Sending and Receiving Events Between Amazon Web Services Accounts</a> in the <i>Amazon EventBridge User Guide</i>.</p> <p>The permission policy on the event bus cannot exceed 10 KB in size.</p>

        Args:
            event_bus_name (str, optional): <p>The name of the event bus associated with the rule. If you omit this, the default event bus is used.</p>
            action (str, optional): <p>The action that you are enabling the other account to perform.</p>
            principal (str, optional): <p>The 12-digit Amazon Web Services account ID that you are permitting to put events to your default event bus. Specify "*" to permit any account to put events to your default event bus.</p> <p>If you specify "*" without specifying <code>Condition</code>, avoid creating rules that may match undesirable events. To create more secure rules, make sure that the event pattern for each rule contains an <code>account</code> field with a specific account ID from which to receive events. Rules with an account field do not match any events sent from other accounts.</p>
            statement_id (str, optional): <p>An identifier string for the external account that you are granting permissions to. If you later want to revoke the permission for this external account, specify this <code>StatementId</code> when you run <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_RemovePermission.html">RemovePermission</a>.</p> <note> <p>Each <code>StatementId</code> must be unique.</p> </note>
            condition (capo_eventbridge.types.condition.Condition, optional): <p>This parameter enables you to limit the permission to accounts that fulfill a certain condition, such as being a member of a certain Amazon Web Services organization. For more information about Amazon Web Services Organizations, see <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html">What Is Amazon Web Services Organizations</a> in the <i>Amazon Web Services Organizations User Guide</i>.</p> <p>If you specify <code>Condition</code> with an Amazon Web Services organization ID, and specify "*" as the value for <code>Principal</code>, you grant permission to all the accounts in the named organization.</p> <p>The <code>Condition</code> is a JSON string which must contain <code>Type</code>, <code>Key</code>, and <code>Value</code> fields.</p>
            policy (str, optional): <p>A JSON string that describes the permission policy statement. You can include a <code>Policy</code> parameter in the request instead of using the <code>StatementId</code>, <code>Action</code>, <code>Principal</code>, or <code>Condition</code> parameters.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.policy_length_exceeded_exception.PolicyLengthExceededException: <p>The event bus policy is too long. For more information, see the limits.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.put_permission_request.PutPermissionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.put_permission

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.put_permission.async_put_permission(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutPermission")
        )
        input_: capo_eventbridge.types.put_permission_request.PutPermissionRequest = {}
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name
        if action is not None:
            input_["action"] = action
        if principal is not None:
            input_["principal"] = principal
        if statement_id is not None:
            input_["statement_id"] = statement_id
        if condition is not None:
            input_["condition"] = condition
        if policy is not None:
            input_["policy"] = policy

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_rule(
        self,
        *,
        name: "capo_eventbridge.types.rule_name.RuleName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        schedule_expression: Optional[
            "capo_eventbridge.types.schedule_expression.ScheduleExpression"
        ] = None,
        event_pattern: Optional[
            "capo_eventbridge.types.event_pattern.EventPattern"
        ] = None,
        state: Optional["capo_eventbridge.types.rule_state.RuleState"] = None,
        description: Optional[
            "capo_eventbridge.types.rule_description.RuleDescription"
        ] = None,
        role_arn: Optional["capo_eventbridge.types.role_arn.RoleArn"] = None,
        tags: Optional["capo_eventbridge.types.tag_list.TagList"] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
    ) -> "capo_eventbridge.types.put_rule_response.PutRuleResponse":
        """<p>Creates or updates the specified rule. Rules are enabled by default, or based on value of the state. You can disable a rule using <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_DisableRule.html">DisableRule</a>.</p> <p>A single rule watches for events from a single event bus. Events generated by Amazon Web Services services go to your account's default event bus. Events generated by SaaS partner services or applications go to the matching partner event bus. If you have custom applications or services, you can specify whether their events go to your default event bus or a custom event bus that you have created. For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_CreateEventBus.html">CreateEventBus</a>.</p> <p>If you are updating an existing rule, the rule is replaced with what you specify in this <code>PutRule</code> command. If you omit arguments in <code>PutRule</code>, the old values for those arguments are not kept. Instead, they are replaced with null values.</p> <p>When you create or update a rule, incoming events might not immediately start matching to new or updated rules. Allow a short period of time for changes to take effect.</p> <p>A rule must contain at least an EventPattern or ScheduleExpression. Rules with EventPatterns are triggered when a matching event is observed. Rules with ScheduleExpressions self-trigger based on the given schedule. A rule can have both an EventPattern and a ScheduleExpression, in which case the rule triggers on matching events as well as on a schedule.</p> <p>When you initially create a rule, you can optionally assign one or more tags to the rule. Tags can help you organize and categorize your resources. You can also use them to scope user permissions, by granting a user permission to access or change only rules with certain tag values. To use the <code>PutRule</code> operation and assign tags, you must have both the <code>events:PutRule</code> and <code>events:TagResource</code> permissions.</p> <p>If you are updating an existing rule, any tags you specify in the <code>PutRule</code> operation are ignored. To update the tags of an existing rule, use <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_TagResource.html">TagResource</a> and <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_UntagResource.html">UntagResource</a>.</p> <p>Most services in Amazon Web Services treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they match the ARN syntax in the event you want to match.</p> <p>In EventBridge, it is possible to create rules that lead to infinite loops, where a rule is fired repeatedly. For example, a rule might detect that ACLs have changed on an S3 bucket, and trigger software to change them to the desired state. If the rule is not written carefully, the subsequent change to the ACLs fires the rule again, creating an infinite loop.</p> <p>To prevent this, write the rules so that the triggered actions do not re-fire the same rule. For example, your rule could fire only if ACLs are found to be in a bad state, instead of after any change. </p> <p>An infinite loop can quickly cause higher than expected charges. We recommend that you use budgeting, which alerts you when charges exceed your specified limit. For more information, see <a href="https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/budgets-managing-costs.html">Managing Your Costs with Budgets</a>.</p> <p>To create a rule that filters for management events from Amazon Web Services services, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html#eb-service-event-cloudtrail-management">Receiving read-only management events from Amazon Web Services services</a> in the <i>EventBridge User Guide</i>.</p>

        Args:
            name (str): <p>The name of the rule that you are creating or updating.</p>
            schedule_expression (str, optional): <p>The scheduling expression. For example, "cron(0 20 * * ? *)" or "rate(5 minutes)".</p>
            event_pattern (str, optional): <p>The event pattern. For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html">Amazon EventBridge event patterns</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p>
            state (capo_eventbridge.types.rule_state.RuleState, optional): <p>The state of the rule.</p> <p>Valid values include:</p> <ul> <li> <p> <code>DISABLED</code>: The rule is disabled. EventBridge does not match any events against the rule.</p> </li> <li> <p> <code>ENABLED</code>: The rule is enabled. EventBridge matches events against the rule, <i>except</i> for Amazon Web Services management events delivered through CloudTrail.</p> </li> <li> <p> <code>ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS</code>: The rule is enabled for all events, including Amazon Web Services management events delivered through CloudTrail.</p> <p>Management events provide visibility into management operations that are performed on resources in your Amazon Web Services account. These are also known as control plane operations. For more information, see <a href="https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html#logging-management-events">Logging management events</a> in the <i>CloudTrail User Guide</i>, and <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event.html#eb-service-event-cloudtrail">Filtering management events from Amazon Web Services services</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p> <p>This value is only valid for rules on the <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is-how-it-works-concepts.html#eb-bus-concepts-buses">default</a> event bus or <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-event-bus.html">custom event buses</a>. It does not apply to <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-saas.html">partner event buses</a>.</p> </li> </ul>
            description (str, optional): <p>A description of the rule.</p>
            role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role associated with the rule.</p> <p>If you're setting an event bus in another account as the target and that account granted permission to your account through an organization instead of directly by the account ID, you must specify a <code>RoleArn</code> with proper permissions in the <code>Target</code> structure, instead of here in this parameter.</p>
            tags (list[capo_eventbridge.types.tag.Tag], optional): <p>The list of key-value pairs to associate with the rule.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus to associate with this rule. If you omit this, the default event bus is used.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.invalid_event_pattern_exception.InvalidEventPatternException: <p>The event pattern is not valid.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.managed_rule_exception.ManagedRuleException: <p>This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to <code>DeleteRule</code> or <code>RemoveTargets</code>, you can use the <code>Force</code> parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using <code>DisableRule</code>, <code>EnableRule</code>, <code>PutTargets</code>, <code>PutRule</code>, <code>TagResource</code>, or <code>UntagResource</code>. </p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.put_rule_request.PutRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.put_rule_response.PutRuleResponse"
        ]:
            import capo_eventbridge._operations.aws_events.put_rule

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.put_rule.async_put_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutRule")
        )
        input_: capo_eventbridge.types.put_rule_request.PutRuleRequest = {"name": name}
        if schedule_expression is not None:
            input_["schedule_expression"] = schedule_expression
        if event_pattern is not None:
            input_["event_pattern"] = event_pattern
        if state is not None:
            input_["state"] = state
        if description is not None:
            input_["description"] = description
        if role_arn is not None:
            input_["role_arn"] = role_arn
        if tags is not None:
            input_["tags"] = tags
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_targets(
        self,
        *,
        rule: "capo_eventbridge.types.rule_name.RuleName",
        targets: "capo_eventbridge.types.target_list.TargetList",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
    ) -> "capo_eventbridge.types.put_targets_response.PutTargetsResponse":
        """<p>Adds the specified targets to the specified rule, or updates the targets if they are already associated with the rule.</p> <p>Targets are the resources that are invoked when a rule is triggered.</p> <p>The maximum number of entries per request is 10.</p> <note> <p>Each rule can have up to five (5) targets associated with it at one time.</p> </note> <p>For a list of services you can configure as targets for events, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-targets.html">EventBridge targets</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p> <p>Creating rules with built-in targets is supported only in the Amazon Web Services Management Console. The built-in targets are:</p> <ul> <li> <p> <code>Amazon EBS CreateSnapshot API call</code> </p> </li> <li> <p> <code>Amazon EC2 RebootInstances API call</code> </p> </li> <li> <p> <code>Amazon EC2 StopInstances API call</code> </p> </li> <li> <p> <code>Amazon EC2 TerminateInstances API call</code> </p> </li> </ul> <p>For some target types, <code>PutTargets</code> provides target-specific parameters. If the target is a Kinesis data stream, you can optionally specify which shard the event goes to by using the <code>KinesisParameters</code> argument. To invoke a command on multiple EC2 instances with one rule, you can use the <code>RunCommandParameters</code> field.</p> <p>To be able to make API calls against the resources that you own, Amazon EventBridge needs the appropriate permissions: </p> <ul> <li> <p>For Lambda and Amazon SNS resources, EventBridge relies on resource-based policies.</p> </li> <li> <p>For EC2 instances, Kinesis Data Streams, Step Functions state machines and API Gateway APIs, EventBridge relies on IAM roles that you specify in the <code>RoleARN</code> argument in <code>PutTargets</code>.</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/auth-and-access-control-eventbridge.html">Authentication and Access Control</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p> <p>If another Amazon Web Services account is in the same region and has granted you permission (using <code>PutPermission</code>), you can send events to that account. Set that account's event bus as a target of the rules in your account. To send the matched events to the other account, specify that account's event bus as the <code>Arn</code> value when you run <code>PutTargets</code>. If your account sends events to another account, your account is charged for each sent event. Each event sent to another account is charged as a custom event. The account receiving the event is not charged. For more information, see <a href="http://aws.amazon.com/eventbridge/pricing/">Amazon EventBridge Pricing</a>.</p> <note> <p> <code>Input</code>, <code>InputPath</code>, and <code>InputTransformer</code> are not available with <code>PutTarget</code> if the target is an event bus of a different Amazon Web Services account.</p> </note> <p>If you are setting the event bus of another account as the target, and that account granted permission to your account through an organization instead of directly by the account ID, then you must specify a <code>RoleArn</code> with proper permissions in the <code>Target</code> structure. For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-cross-account-event-delivery.html">Sending and Receiving Events Between Amazon Web Services Accounts</a> in the <i>Amazon EventBridge User Guide</i>.</p> <note> <p>If you have an IAM role on a cross-account event bus target, a <code>PutTargets</code> call without a role on the same target (same <code>Id</code> and <code>Arn</code>) will not remove the role.</p> </note> <p>For more information about enabling cross-account events, see <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutPermission.html">PutPermission</a>.</p> <p> <b>Input</b>, <b>InputPath</b>, and <b>InputTransformer</b> are mutually exclusive and optional parameters of a target. When a rule is triggered due to a matched event:</p> <ul> <li> <p>If none of the following arguments are specified for a target, then the entire event is passed to the target in JSON format (unless the target is Amazon EC2 Run Command or Amazon ECS task, in which case nothing from the event is passed to the target).</p> </li> <li> <p>If <b>Input</b> is specified in the form of valid JSON, then the matched event is overridden with this constant.</p> </li> <li> <p>If <b>InputPath</b> is specified in the form of JSONPath (for example, <code>$.detail</code>), then only the part of the event specified in the path is passed to the target (for example, only the detail part of the event is passed).</p> </li> <li> <p>If <b>InputTransformer</b> is specified, then one or more specified JSONPaths are extracted from the event and used as values in a template that you specify as the input to the target.</p> </li> </ul> <p>When you specify <code>InputPath</code> or <code>InputTransformer</code>, you must use JSON dot notation, not bracket notation.</p> <p>When you add targets to a rule and the associated rule triggers soon after, new or updated targets might not be immediately invoked. Allow a short period of time for changes to take effect.</p> <p>This action can partially fail if too many requests are made at the same time. If that happens, <code>FailedEntryCount</code> is non-zero in the response and each entry in <code>FailedEntries</code> provides the ID of the failed target and the error code.</p>

        Args:
            rule (str): <p>The name of the rule.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used.</p>
            targets (list[capo_eventbridge.types.target.Target]): <p>The targets to update or add to the rule.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.managed_rule_exception.ManagedRuleException: <p>This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to <code>DeleteRule</code> or <code>RemoveTargets</code>, you can use the <code>Force</code> parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using <code>DisableRule</code>, <code>EnableRule</code>, <code>PutTargets</code>, <code>PutRule</code>, <code>TagResource</code>, or <code>UntagResource</code>. </p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.put_targets_request.PutTargetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.put_targets_response.PutTargetsResponse"
        ]:
            import capo_eventbridge._operations.aws_events.put_targets

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.put_targets.async_put_targets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridge.types.put_targets_request.PutTargetsRequest",
        ) -> dict[str, Any]:
            import capo_eventbridge.types.put_targets_request

            return capo_eventbridge.types.put_targets_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTargets", redact_input=_redact_input)
        )
        input_: capo_eventbridge.types.put_targets_request.PutTargetsRequest = {
            "rule": rule,
            "targets": targets,
        }
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_permission(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        statement_id: Optional[
            "capo_eventbridge.types.statement_id.StatementId"
        ] = None,
        remove_all_permissions: Optional[
            "capo_eventbridge.types.boolean.Boolean"
        ] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.non_partner_event_bus_name.NonPartnerEventBusName"
        ] = None,
    ) -> None:
        """<p>Revokes the permission of another Amazon Web Services account to be able to put events to the specified event bus. Specify the account to revoke by the <code>StatementId</code> value that you associated with the account when you granted it permission with <code>PutPermission</code>. You can find the <code>StatementId</code> by using <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_DescribeEventBus.html">DescribeEventBus</a>.</p>

        Args:
            statement_id (str, optional): <p>The statement ID corresponding to the account that is no longer allowed to put events to the default event bus.</p>
            remove_all_permissions (bool, optional): <p>Specifies whether to remove all permissions.</p>
            event_bus_name (str, optional): <p>The name of the event bus to revoke permissions for. If you omit this, the default event bus is used.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.remove_permission_request.RemovePermissionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_eventbridge._operations.aws_events.remove_permission

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.remove_permission.async_remove_permission(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemovePermission")
        )
        input_: capo_eventbridge.types.remove_permission_request.RemovePermissionRequest = {}
        if statement_id is not None:
            input_["statement_id"] = statement_id
        if remove_all_permissions is not None:
            input_["remove_all_permissions"] = remove_all_permissions
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_targets(
        self,
        *,
        rule: "capo_eventbridge.types.rule_name.RuleName",
        ids: "capo_eventbridge.types.target_id_list.TargetIdList",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        event_bus_name: Optional[
            "capo_eventbridge.types.event_bus_name_or_arn.EventBusNameOrArn"
        ] = None,
        force: Optional["capo_eventbridge.types.boolean.Boolean"] = None,
    ) -> "capo_eventbridge.types.remove_targets_response.RemoveTargetsResponse":
        """<p>Removes the specified targets from the specified rule. When the rule is triggered, those targets are no longer be invoked.</p> <note> <p>A successful execution of <code>RemoveTargets</code> doesn't guarantee all targets are removed from the rule, it means that the target(s) listed in the request are removed.</p> </note> <p>When you remove a target, when the associated rule triggers, removed targets might continue to be invoked. Allow a short period of time for changes to take effect.</p> <p>This action can partially fail if too many requests are made at the same time. If that happens, <code>FailedEntryCount</code> is non-zero in the response and each entry in <code>FailedEntries</code> provides the ID of the failed target and the error code.</p> <p>The maximum number of entries per request is 10.</p>

        Args:
            rule (str): <p>The name of the rule.</p>
            event_bus_name (str, optional): <p>The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used.</p>
            ids (list[str]): <p>The IDs of the targets to remove from the rule.</p>
            force (bool, optional): <p>If this is a managed rule, created by an Amazon Web Services service on your behalf, you must specify <code>Force</code> as <code>True</code> to remove targets. This parameter is ignored for rules that are not managed rules. You can check whether a rule is a managed rule by using <code>DescribeRule</code> or <code>ListRules</code> and checking the <code>ManagedBy</code> field of the response.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.managed_rule_exception.ManagedRuleException: <p>This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to <code>DeleteRule</code> or <code>RemoveTargets</code>, you can use the <code>Force</code> parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using <code>DisableRule</code>, <code>EnableRule</code>, <code>PutTargets</code>, <code>PutRule</code>, <code>TagResource</code>, or <code>UntagResource</code>. </p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.remove_targets_request.RemoveTargetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.remove_targets_response.RemoveTargetsResponse"
        ]:
            import capo_eventbridge._operations.aws_events.remove_targets

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.remove_targets.async_remove_targets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemoveTargets")
        )
        input_: capo_eventbridge.types.remove_targets_request.RemoveTargetsRequest = {
            "rule": rule,
            "ids": ids,
        }
        if event_bus_name is not None:
            input_["event_bus_name"] = event_bus_name
        if force is not None:
            input_["force"] = force

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_replay(
        self,
        *,
        replay_name: "capo_eventbridge.types.replay_name.ReplayName",
        event_source_arn: "capo_eventbridge.types.archive_arn.ArchiveArn",
        event_start_time: "capo_eventbridge.types.timestamp.Timestamp",
        event_end_time: "capo_eventbridge.types.timestamp.Timestamp",
        destination: "capo_eventbridge.types.replay_destination.ReplayDestination",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.replay_description.ReplayDescription"
        ] = None,
    ) -> "capo_eventbridge.types.start_replay_response.StartReplayResponse":
        """<p>Starts the specified replay. Events are not necessarily replayed in the exact same order that they were added to the archive. A replay processes events to replay based on the time in the event, and replays them using 1 minute intervals. If you specify an <code>EventStartTime</code> and an <code>EventEndTime</code> that covers a 20 minute time range, the events are replayed from the first minute of that 20 minute range first. Then the events from the second minute are replayed. You can use <code>DescribeReplay</code> to determine the progress of a replay. The value returned for <code>EventLastReplayedTime</code> indicates the time within the specified time range associated with the last event replayed.</p>

        Args:
            replay_name (str): <p>The name of the replay to start.</p>
            description (str, optional): <p>A description for the replay to start.</p>
            event_source_arn (str): <p>The ARN of the archive to replay events from.</p>
            event_start_time (datetime.datetime): <p>A time stamp for the time to start replaying events. Only events that occurred between the <code>EventStartTime</code> and <code>EventEndTime</code> are replayed.</p>
            event_end_time (datetime.datetime): <p>A time stamp for the time to stop replaying events. Only events that occurred between the <code>EventStartTime</code> and <code>EventEndTime</code> are replayed.</p>
            destination (capo_eventbridge.types.replay_destination.ReplayDestination): <p>A <code>ReplayDestination</code> object that includes details about the destination for the replay.</p>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.invalid_event_pattern_exception.InvalidEventPatternException: <p>The event pattern is not valid.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The resource you are trying to create already exists.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.start_replay_request.StartReplayRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.start_replay_response.StartReplayResponse"
        ]:
            import capo_eventbridge._operations.aws_events.start_replay

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.start_replay.async_start_replay(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartReplay")
        )
        input_: capo_eventbridge.types.start_replay_request.StartReplayRequest = {
            "replay_name": replay_name,
            "event_source_arn": event_source_arn,
            "event_start_time": event_start_time,
            "event_end_time": event_end_time,
            "destination": destination,
        }
        if description is not None:
            input_["description"] = description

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
        resource_arn: "capo_eventbridge.types.arn.Arn",
        tags: "capo_eventbridge.types.tag_list.TagList",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.tag_resource_response.TagResourceResponse":
        """<p>Assigns one or more tags (key-value pairs) to the specified EventBridge resource. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. In EventBridge, rules and event buses can be tagged.</p> <p>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.</p> <p>You can use the <code>TagResource</code> action with a resource that already has tags. If you specify a new tag key, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.</p> <p>You can associate as many as 50 tags with a resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the EventBridge resource that you're adding tags to.</p>
            tags (list[capo_eventbridge.types.tag.Tag]): <p>The list of key-value pairs to associate with the resource.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.managed_rule_exception.ManagedRuleException: <p>This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to <code>DeleteRule</code> or <code>RemoveTargets</code>, you can use the <code>Force</code> parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using <code>DisableRule</code>, <code>EnableRule</code>, <code>PutTargets</code>, <code>PutRule</code>, <code>TagResource</code>, or <code>UntagResource</code>. </p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_eventbridge._operations.aws_events.tag_resource

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_eventbridge.types.tag_resource_request.TagResourceRequest = {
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

    async def test_event_pattern(
        self,
        *,
        event_pattern: "capo_eventbridge.types.event_pattern.EventPattern",
        event: "capo_eventbridge.types.string.String",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.test_event_pattern_response.TestEventPatternResponse":
        """<p>Tests whether the specified event pattern matches the provided event.</p> <p>Most services in Amazon Web Services treat : or / as the same character in Amazon Resource Names (ARNs). However, EventBridge uses an exact match in event patterns and rules. Be sure to use the correct ARN characters when creating event patterns so that they match the ARN syntax in the event you want to match.</p>

        Args:
            event_pattern (str): <p>The event pattern. For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-and-event-patterns.html">Events and Event Patterns</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p>
            event (str): <p>The event, in JSON format, to test against the event pattern. The JSON must follow the format specified in <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/aws-events.html">Amazon Web Services Events</a>, and the following fields are mandatory:</p> <ul> <li> <p> <code>id</code> </p> </li> <li> <p> <code>account</code> </p> </li> <li> <p> <code>source</code> </p> </li> <li> <p> <code>time</code> </p> </li> <li> <p> <code>region</code> </p> </li> <li> <p> <code>resources</code> </p> </li> <li> <p> <code>detail-type</code> </p> </li> </ul>

        Raises:
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.invalid_event_pattern_exception.InvalidEventPatternException: <p>The event pattern is not valid.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.test_event_pattern_request.TestEventPatternRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.test_event_pattern_response.TestEventPatternResponse"
        ]:
            import capo_eventbridge._operations.aws_events.test_event_pattern

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.test_event_pattern.async_test_event_pattern(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TestEventPattern")
        )
        input_: capo_eventbridge.types.test_event_pattern_request.TestEventPatternRequest = {
            "event_pattern": event_pattern,
            "event": event,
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
        resource_arn: "capo_eventbridge.types.arn.Arn",
        tag_keys: "capo_eventbridge.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
    ) -> "capo_eventbridge.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes one or more tags from the specified EventBridge resource. In Amazon EventBridge, rules and event buses can be tagged.</p>

        Args:
            resource_arn (str): <p>The ARN of the EventBridge resource from which you are removing tags.</p>
            tag_keys (list[str]): <p>The list of tag keys to remove from the resource.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.managed_rule_exception.ManagedRuleException: <p>This rule was created by an Amazon Web Services service on behalf of your account. It is managed by that service. If you see this error in response to <code>DeleteRule</code> or <code>RemoveTargets</code>, you can use the <code>Force</code> parameter in those calls to delete the rule or remove targets from the rule. You cannot modify these managed rules by using <code>DisableRule</code>, <code>EnableRule</code>, <code>PutTargets</code>, <code>PutRule</code>, <code>TagResource</code>, or <code>UntagResource</code>. </p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_eventbridge._operations.aws_events.untag_resource

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_eventbridge.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_api_destination(
        self,
        *,
        name: "capo_eventbridge.types.api_destination_name.ApiDestinationName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.api_destination_description.ApiDestinationDescription"
        ] = None,
        connection_arn: Optional[
            "capo_eventbridge.types.connection_arn.ConnectionArn"
        ] = None,
        invocation_endpoint: Optional[
            "capo_eventbridge.types.https_endpoint.HttpsEndpoint"
        ] = None,
        http_method: Optional[
            "capo_eventbridge.types.api_destination_http_method.ApiDestinationHttpMethod"
        ] = None,
        invocation_rate_limit_per_second: Optional[
            "capo_eventbridge.types.api_destination_invocation_rate_limit_per_second.ApiDestinationInvocationRateLimitPerSecond"
        ] = None,
    ) -> "capo_eventbridge.types.update_api_destination_response.UpdateApiDestinationResponse":
        """<p>Updates an API destination.</p>

        Args:
            name (str): <p>The name of the API destination to update.</p>
            description (str, optional): <p>The name of the API destination to update.</p>
            connection_arn (str, optional): <p>The ARN of the connection to use for the API destination.</p>
            invocation_endpoint (str, optional): <p>The URL to the endpoint to use for the API destination.</p>
            http_method (capo_eventbridge.types.api_destination_http_method.ApiDestinationHttpMethod, optional): <p>The method to use for the API destination.</p>
            invocation_rate_limit_per_second (int, optional): <p>The maximum number of invocations per second to send to the API destination.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.update_api_destination_request.UpdateApiDestinationRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.update_api_destination_response.UpdateApiDestinationResponse"
        ]:
            import capo_eventbridge._operations.aws_events.update_api_destination

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.update_api_destination.async_update_api_destination(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateApiDestination")
        )
        input_: capo_eventbridge.types.update_api_destination_request.UpdateApiDestinationRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if connection_arn is not None:
            input_["connection_arn"] = connection_arn
        if invocation_endpoint is not None:
            input_["invocation_endpoint"] = invocation_endpoint
        if http_method is not None:
            input_["http_method"] = http_method
        if invocation_rate_limit_per_second is not None:
            input_["invocation_rate_limit_per_second"] = (
                invocation_rate_limit_per_second
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_archive(
        self,
        *,
        archive_name: "capo_eventbridge.types.archive_name.ArchiveName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.archive_description.ArchiveDescription"
        ] = None,
        event_pattern: Optional[
            "capo_eventbridge.types.event_pattern.EventPattern"
        ] = None,
        retention_days: Optional[
            "capo_eventbridge.types.retention_days.RetentionDays"
        ] = None,
        kms_key_identifier: Optional[
            "capo_eventbridge.types.kms_key_identifier.KmsKeyIdentifier"
        ] = None,
    ) -> "capo_eventbridge.types.update_archive_response.UpdateArchiveResponse":
        """<p>Updates the specified archive.</p>

        Args:
            archive_name (str): <p>The name of the archive to update.</p>
            description (str, optional): <p>The description for the archive.</p>
            event_pattern (str, optional): <p>The event pattern to use to filter events sent to the archive.</p>
            retention_days (int, optional): <p>The number of days to retain events in the archive.</p>
            kms_key_identifier (str, optional): <p>The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt this archive. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.</p> <p>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt the archive.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html">Identify and view keys</a> in the <i>Key Management Service Developer Guide</i>. </p> <important> <p>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well. </p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html">Encrypting archives</a> in the <i>Amazon EventBridge User Guide</i>.</p> </important>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.invalid_event_pattern_exception.InvalidEventPatternException: <p>The event pattern is not valid.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.update_archive_request.UpdateArchiveRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.update_archive_response.UpdateArchiveResponse"
        ]:
            import capo_eventbridge._operations.aws_events.update_archive

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.update_archive.async_update_archive(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateArchive")
        )
        input_: capo_eventbridge.types.update_archive_request.UpdateArchiveRequest = {
            "archive_name": archive_name
        }
        if description is not None:
            input_["description"] = description
        if event_pattern is not None:
            input_["event_pattern"] = event_pattern
        if retention_days is not None:
            input_["retention_days"] = retention_days
        if kms_key_identifier is not None:
            input_["kms_key_identifier"] = kms_key_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_connection(
        self,
        *,
        name: "capo_eventbridge.types.connection_name.ConnectionName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.connection_description.ConnectionDescription"
        ] = None,
        authorization_type: Optional[
            "capo_eventbridge.types.connection_authorization_type.ConnectionAuthorizationType"
        ] = None,
        auth_parameters: Optional[
            "capo_eventbridge.types.update_connection_auth_request_parameters.UpdateConnectionAuthRequestParameters"
        ] = None,
        invocation_connectivity_parameters: Optional[
            "capo_eventbridge.types.connectivity_resource_parameters.ConnectivityResourceParameters"
        ] = None,
        kms_key_identifier: Optional[
            "capo_eventbridge.types.kms_key_identifier.KmsKeyIdentifier"
        ] = None,
    ) -> "capo_eventbridge.types.update_connection_response.UpdateConnectionResponse":
        """<p>Updates settings for a connection.</p>

        Args:
            name (str): <p>The name of the connection to update.</p>
            description (str, optional): <p>A description for the connection.</p>
            authorization_type (capo_eventbridge.types.connection_authorization_type.ConnectionAuthorizationType, optional): <p>The type of authorization to use for the connection.</p>
            auth_parameters (capo_eventbridge.types.update_connection_auth_request_parameters.UpdateConnectionAuthRequestParameters, optional): <p>The authorization parameters to use for the connection.</p>
            invocation_connectivity_parameters (capo_eventbridge.types.connectivity_resource_parameters.ConnectivityResourceParameters, optional): <p>For connections to private APIs, the parameters to use for invoking the API.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/connection-private.html">Connecting to private APIs</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p>
            kms_key_identifier (str, optional): <p>The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt this connection. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.</p> <p>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt the connection.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html">Identify and view keys</a> in the <i>Key Management Service Developer Guide</i>. </p>

        Raises:
            capo_eventbridge.errors.access_denied_exception.AccessDeniedException: <p>You do not have the necessary permissions for this action.</p>
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.limit_exceeded_exception.LimitExceededException: <p>The request failed because it attempted to create resource beyond the allowed service quota.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.throttling_exception.ThrottlingException: <p>This request cannot be completed due to throttling issues.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.update_connection_request.UpdateConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.update_connection_response.UpdateConnectionResponse"
        ]:
            import capo_eventbridge._operations.aws_events.update_connection

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.update_connection.async_update_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridge.types.update_connection_request.UpdateConnectionRequest",
        ) -> dict[str, Any]:
            import capo_eventbridge.types.update_connection_request

            return capo_eventbridge.types.update_connection_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateConnection", redact_input=_redact_input),
        )
        input_: capo_eventbridge.types.update_connection_request.UpdateConnectionRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if authorization_type is not None:
            input_["authorization_type"] = authorization_type
        if auth_parameters is not None:
            input_["auth_parameters"] = auth_parameters
        if invocation_connectivity_parameters is not None:
            input_["invocation_connectivity_parameters"] = (
                invocation_connectivity_parameters
            )
        if kms_key_identifier is not None:
            input_["kms_key_identifier"] = kms_key_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_endpoint(
        self,
        *,
        name: "capo_eventbridge.types.endpoint_name.EndpointName",
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        description: Optional[
            "capo_eventbridge.types.endpoint_description.EndpointDescription"
        ] = None,
        routing_config: Optional[
            "capo_eventbridge.types.routing_config.RoutingConfig"
        ] = None,
        replication_config: Optional[
            "capo_eventbridge.types.replication_config.ReplicationConfig"
        ] = None,
        event_buses: Optional[
            "capo_eventbridge.types.endpoint_event_bus_list.EndpointEventBusList"
        ] = None,
        role_arn: Optional["capo_eventbridge.types.iam_role_arn.IamRoleArn"] = None,
    ) -> "capo_eventbridge.types.update_endpoint_response.UpdateEndpointResponse":
        """<p>Update an existing endpoint. For more information about global endpoints, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-global-endpoints.html">Making applications Regional-fault tolerant with global endpoints and event replication</a> in the <i> <i>Amazon EventBridge User Guide</i> </i>.</p>

        Args:
            name (str): <p>The name of the endpoint you want to update.</p>
            description (str, optional): <p>A description for the endpoint.</p>
            routing_config (capo_eventbridge.types.routing_config.RoutingConfig, optional): <p>Configure the routing policy, including the health check and secondary Region.</p>
            replication_config (capo_eventbridge.types.replication_config.ReplicationConfig, optional): <p>Whether event replication was enabled or disabled by this request.</p>
            event_buses (list[capo_eventbridge.types.endpoint_event_bus.EndpointEventBus], optional): <p>Define event buses used for replication.</p>
            role_arn (str, optional): <p>The ARN of the role used by event replication for this request.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.update_endpoint_request.UpdateEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.update_endpoint_response.UpdateEndpointResponse"
        ]:
            import capo_eventbridge._operations.aws_events.update_endpoint

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.update_endpoint.async_update_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEndpoint")
        )
        input_: capo_eventbridge.types.update_endpoint_request.UpdateEndpointRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if routing_config is not None:
            input_["routing_config"] = routing_config
        if replication_config is not None:
            input_["replication_config"] = replication_config
        if event_buses is not None:
            input_["event_buses"] = event_buses
        if role_arn is not None:
            input_["role_arn"] = role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_event_bus(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeClientConfig] = None,
        name: Optional["capo_eventbridge.types.event_bus_name.EventBusName"] = None,
        kms_key_identifier: Optional[
            "capo_eventbridge.types.kms_key_identifier.KmsKeyIdentifier"
        ] = None,
        description: Optional[
            "capo_eventbridge.types.event_bus_description.EventBusDescription"
        ] = None,
        dead_letter_config: Optional[
            "capo_eventbridge.types.dead_letter_config.DeadLetterConfig"
        ] = None,
        log_config: Optional["capo_eventbridge.types.log_config.LogConfig"] = None,
    ) -> "capo_eventbridge.types.update_event_bus_response.UpdateEventBusResponse":
        """<p>Updates the specified event bus.</p>

        Args:
            name (str, optional): <p>The name of the event bus.</p>
            kms_key_identifier (str, optional): <p>The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt events on this event bus. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.</p> <p>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt events on the event bus.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html">Identify and view keys</a> in the <i>Key Management Service Developer Guide</i>. </p> <note> <p>Schema discovery is not supported for event buses encrypted using a customer managed key. EventBridge returns an error if: </p> <ul> <li> <p>You call <code> <a href="https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-discoverers.html#CreateDiscoverer">CreateDiscoverer</a> </code> on an event bus set to use a customer managed key for encryption.</p> </li> <li> <p>You call <code> <a href="https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_UpdatedEventBus.html">UpdatedEventBus</a> </code> to set a customer managed key on an event bus with schema discovery enabled.</p> </li> </ul> <p>To enable schema discovery on an event bus, choose to use an Amazon Web Services owned key. For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption-event-bus-cmkey.html">Encrypting events</a> in the <i>Amazon EventBridge User Guide</i>.</p> </note> <important> <p>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well. </p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html">Encrypting archives</a> in the <i>Amazon EventBridge User Guide</i>.</p> </important>
            description (str, optional): <p>The event bus description.</p>
            log_config (capo_eventbridge.types.log_config.LogConfig, optional): <p>The logging configuration settings for the event bus.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html">Configuring logs for event buses</a> in the <i>EventBridge User Guide</i>.</p>

        Raises:
            capo_eventbridge.errors.concurrent_modification_exception.ConcurrentModificationException: <p>There is concurrent modification on a rule, target, archive, or replay.</p>
            capo_eventbridge.errors.internal_exception.InternalException: <p>This exception occurs due to unexpected causes.</p>
            capo_eventbridge.errors.operation_disabled_exception.OperationDisabledException: <p>The operation you are attempting is not available in this region.</p>
            capo_eventbridge.errors.resource_not_found_exception.ResourceNotFoundException: <p>An entity that you specified does not exist.</p>
            capo_eventbridge.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridge.types.update_event_bus_request.UpdateEventBusRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridge.types.update_event_bus_response.UpdateEventBusResponse"
        ]:
            import capo_eventbridge._operations.aws_events.update_event_bus

            (
                output,
                http_response,
            ) = await capo_eventbridge._operations.aws_events.update_event_bus.async_update_event_bus(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEventBus")
        )
        input_: capo_eventbridge.types.update_event_bus_request.UpdateEventBusRequest = {}
        if name is not None:
            input_["name"] = name
        if kms_key_identifier is not None:
            input_["kms_key_identifier"] = kms_key_identifier
        if description is not None:
            input_["description"] = description
        if dead_letter_config is not None:
            input_["dead_letter_config"] = dead_letter_config
        if log_config is not None:
            input_["log_config"] = log_config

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
