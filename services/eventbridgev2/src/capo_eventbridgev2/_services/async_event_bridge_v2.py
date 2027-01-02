"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#AWSEventsV2``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_eventbridgev2._auth._signers
import capo_eventbridgev2._auth._sigv4
from capo_eventbridgev2._async import anysleep
from capo_eventbridgev2._auth._identity import Credentials
from capo_eventbridgev2._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_eventbridgev2._auth._zapros_handler import AuthMiddleware
from capo_eventbridgev2._pagination import resolve_path as _resolve_path
from capo_eventbridgev2._services._aws_config import aaws_config
from capo_eventbridgev2._services._pipeline import (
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
from capo_eventbridgev2._waiters import path_matches
from capo_eventbridgev2.errors import (
    ServiceError,
    WaiterFailedError,
    WaiterTimeoutError,
)

if TYPE_CHECKING:
    import capo_eventbridgev2.types.account_id
    import capo_eventbridgev2.types.batch_configuration
    import capo_eventbridgev2.types.client_token
    import capo_eventbridgev2.types.create_event_bus_request
    import capo_eventbridgev2.types.create_event_bus_response
    import capo_eventbridgev2.types.create_event_source_request
    import capo_eventbridgev2.types.create_event_source_response
    import capo_eventbridgev2.types.create_subscriber_request
    import capo_eventbridgev2.types.create_subscriber_response
    import capo_eventbridgev2.types.deduplication_configuration
    import capo_eventbridgev2.types.delete_event_bus_request
    import capo_eventbridgev2.types.delete_event_bus_response
    import capo_eventbridgev2.types.delete_event_source_request
    import capo_eventbridgev2.types.delete_event_source_response
    import capo_eventbridgev2.types.delete_resource_policy_request
    import capo_eventbridgev2.types.delete_resource_policy_response
    import capo_eventbridgev2.types.delete_subscriber_request
    import capo_eventbridgev2.types.delete_subscriber_response
    import capo_eventbridgev2.types.describe_event_bus_request
    import capo_eventbridgev2.types.describe_event_bus_response
    import capo_eventbridgev2.types.describe_event_source_request
    import capo_eventbridgev2.types.describe_event_source_response
    import capo_eventbridgev2.types.describe_subscriber_request
    import capo_eventbridgev2.types.describe_subscriber_response
    import capo_eventbridgev2.types.description
    import capo_eventbridgev2.types.encryption_configuration
    import capo_eventbridgev2.types.event_bus_arn
    import capo_eventbridgev2.types.event_bus_name
    import capo_eventbridgev2.types.event_bus_summary
    import capo_eventbridgev2.types.event_source_arn
    import capo_eventbridgev2.types.event_source_configuration
    import capo_eventbridgev2.types.event_source_name
    import capo_eventbridgev2.types.event_source_summary
    import capo_eventbridgev2.types.filter_configuration
    import capo_eventbridgev2.types.get_resource_policy_request
    import capo_eventbridgev2.types.get_resource_policy_response
    import capo_eventbridgev2.types.invoke_configuration
    import capo_eventbridgev2.types.list_event_buses_request
    import capo_eventbridgev2.types.list_event_buses_response
    import capo_eventbridgev2.types.list_event_sources_request
    import capo_eventbridgev2.types.list_event_sources_response
    import capo_eventbridgev2.types.list_resource_policies_request
    import capo_eventbridgev2.types.list_resource_policies_response
    import capo_eventbridgev2.types.list_subscribers_request
    import capo_eventbridgev2.types.list_subscribers_response
    import capo_eventbridgev2.types.list_tags_for_resource_request
    import capo_eventbridgev2.types.list_tags_for_resource_response
    import capo_eventbridgev2.types.log_configuration
    import capo_eventbridgev2.types.max_results
    import capo_eventbridgev2.types.next_token
    import capo_eventbridgev2.types.on_failure_configuration
    import capo_eventbridgev2.types.ordering_type
    import capo_eventbridgev2.types.point_in_time_configuration
    import capo_eventbridgev2.types.policy_document
    import capo_eventbridgev2.types.policy_name
    import capo_eventbridgev2.types.policy_revision_id
    import capo_eventbridgev2.types.put_events_request
    import capo_eventbridgev2.types.put_events_request_entry_list
    import capo_eventbridgev2.types.put_events_response
    import capo_eventbridgev2.types.put_raw_events_request
    import capo_eventbridgev2.types.put_raw_events_request_entry_list
    import capo_eventbridgev2.types.put_raw_events_response
    import capo_eventbridgev2.types.put_resource_policy_request
    import capo_eventbridgev2.types.put_resource_policy_response
    import capo_eventbridgev2.types.resource_policy_summary
    import capo_eventbridgev2.types.resume_position
    import capo_eventbridgev2.types.retry_policy
    import capo_eventbridgev2.types.revocable_resource_arn
    import capo_eventbridgev2.types.revoke_resource_request
    import capo_eventbridgev2.types.revoke_resource_response
    import capo_eventbridgev2.types.rotate_webhook_credentials_request
    import capo_eventbridgev2.types.rotate_webhook_credentials_response
    import capo_eventbridgev2.types.schema_registry_configuration
    import capo_eventbridgev2.types.starting_position
    import capo_eventbridgev2.types.storage_configuration
    import capo_eventbridgev2.types.subscriber_arn
    import capo_eventbridgev2.types.subscriber_name
    import capo_eventbridgev2.types.subscriber_state
    import capo_eventbridgev2.types.subscriber_summary
    import capo_eventbridgev2.types.tag_key_list
    import capo_eventbridgev2.types.tag_map
    import capo_eventbridgev2.types.tag_resource_request
    import capo_eventbridgev2.types.tag_resource_response
    import capo_eventbridgev2.types.taggable_resource_arn
    import capo_eventbridgev2.types.transformer
    import capo_eventbridgev2.types.untag_resource_request
    import capo_eventbridgev2.types.untag_resource_response
    import capo_eventbridgev2.types.update_event_bus_request
    import capo_eventbridgev2.types.update_event_bus_response
    import capo_eventbridgev2.types.update_event_source_request
    import capo_eventbridgev2.types.update_event_source_response
    import capo_eventbridgev2.types.update_invoke_configuration
    import capo_eventbridgev2.types.update_subscriber_request
    import capo_eventbridgev2.types.update_subscriber_response
    import capo_eventbridgev2.types.webhook_credential
    import capo_eventbridgev2.types.webhook_event_source_arn


class AsyncEventBridgeV2ClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    endpoint: str | None
    use_fips: bool | None
    use_dual_stack: bool | None
    account_id: str | None
    account_id_endpoint_mode: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncEventBridgeV2Client:
    """A client for the ``EventBridgeV2`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        account_id: The value of the ``AWS::Auth::AccountId`` endpoint parameter.
        account_id_endpoint_mode: The value of the ``AWS::Auth::AccountIdEndpointMode`` endpoint parameter.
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
        endpoint: str | None = None,
        use_fips: bool | None = None,
        use_dual_stack: bool | None = None,
        account_id: str | None = None,
        account_id_endpoint_mode: str | None = None,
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
        self._config = AsyncEventBridgeV2ClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "endpoint": endpoint,
                "use_fips": use_fips,
                "use_dual_stack": use_dual_stack,
                "account_id": account_id,
                "account_id_endpoint_mode": account_id_endpoint_mode,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncEventBridgeV2ClientConfig = config_overrides or {}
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
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            account_id=overrides.get("account_id", self._config.get("account_id")),
            account_id_endpoint_mode=overrides.get(
                "account_id_endpoint_mode", self._config.get("account_id_endpoint_mode")
            ),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def create_event_bus(
        self,
        *,
        name: "capo_eventbridgev2.types.event_bus_name.EventBusName",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        description: Optional[
            "capo_eventbridgev2.types.description.Description"
        ] = None,
        encryption_configuration: Optional[
            "capo_eventbridgev2.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        storage_configuration: Optional[
            "capo_eventbridgev2.types.storage_configuration.StorageConfiguration"
        ] = None,
        tags: Optional["capo_eventbridgev2.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_eventbridgev2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_eventbridgev2.types.create_event_bus_response.CreateEventBusResponse":
        """<p>Creates an event bus. Provisioning is asynchronous: the bus is returned in the CREATING state and transitions to ACTIVE when ready (see the EventBusActive waiter). Retries carrying the same ClientToken are idempotent.</p>

        Args:
            name (str): <p>Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '_'. The grammar matches the name segment of EventBusArn (event-busv2/&lt;name&gt;/&lt;id&gt;), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears.</p>
            description (str, optional): <p>Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources.</p>
            encryption_configuration (capo_eventbridgev2.types.encryption_configuration.EncryptionConfiguration, optional): <p>Encryption configuration for an event bus.</p>
            storage_configuration (capo_eventbridgev2.types.storage_configuration.StorageConfiguration, optional): <p>Event storage configuration for an event bus.</p>
            tags (dict[str, str], optional): <p>Tags attached to a resource, as key-value pairs.</p>
            client_token (str, optional): <p>Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>The request reuses the client token of an earlier request with different parameters. Use a new client token, or resend the earlier request unchanged.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.limit_exceeded_exception.LimitExceededException: <p>The request would exceed a service quota for the account.</p>
            capo_eventbridgev2.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>A resource with the same name already exists.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.create_event_bus_request.CreateEventBusRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.create_event_bus_response.CreateEventBusResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.create_event_bus

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.create_event_bus.async_create_event_bus(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateEventBus")
        )
        input_: capo_eventbridgev2.types.create_event_bus_request.CreateEventBusRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration
        if tags is not None:
            input_["tags"] = tags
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

    async def create_event_source(
        self,
        *,
        name: "capo_eventbridgev2.types.event_source_name.EventSourceName",
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        configuration: "capo_eventbridgev2.types.event_source_configuration.EventSourceConfiguration",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        description: Optional[
            "capo_eventbridgev2.types.description.Description"
        ] = None,
        tags: Optional["capo_eventbridgev2.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_eventbridgev2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_eventbridgev2.types.create_event_source_response.CreateEventSourceResponse":
        """<p>Creates an EventSource, which forwards events from an origin (an AWS service, a partner, or a third-party webhook provider) to an event bus. The event bus must be in the ACTIVE state. This operation is idempotent: retries that use the same ClientToken return the same result.</p>

        Args:
            name (str): <p>EventSource name. First character alphanumeric; the rest may add '.', '-', '_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/&lt;type&gt;/&lt;name&gt;/&lt;id&gt;), mirroring EventBusName, so a name the ARN cannot represent cannot be created.</p>
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            configuration (capo_eventbridgev2.types.event_source_configuration.EventSourceConfiguration): <p>Discriminated EventSource configuration. Exactly one variant must be set.</p>
            description (str, optional): <p>Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources.</p>
            tags (dict[str, str], optional): <p>Tags attached to a resource, as key-value pairs.</p>
            client_token (str, optional): <p>Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>The request reuses the client token of an earlier request with different parameters. Use a new client token, or resend the earlier request unchanged.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.limit_exceeded_exception.LimitExceededException: <p>The request would exceed a service quota for the account.</p>
            capo_eventbridgev2.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>A resource with the same name already exists.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.create_event_source_request.CreateEventSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.create_event_source_response.CreateEventSourceResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.create_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.create_event_source.async_create_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridgev2.types.create_event_source_request.CreateEventSourceRequest",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.create_event_source_request

            return (
                capo_eventbridgev2.types.create_event_source_request._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_eventbridgev2.types.create_event_source_response.CreateEventSourceResponse",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.create_event_source_response

            return (
                capo_eventbridgev2.types.create_event_source_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateEventSource",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_eventbridgev2.types.create_event_source_request.CreateEventSourceRequest = {
            "name": name,
            "event_bus_arn": event_bus_arn,
            "configuration": configuration,
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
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

    async def create_subscriber(
        self,
        *,
        name: "capo_eventbridgev2.types.subscriber_name.SubscriberName",
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        invoke_configuration: "capo_eventbridgev2.types.invoke_configuration.InvokeConfiguration",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        description: Optional[
            "capo_eventbridgev2.types.description.Description"
        ] = None,
        filter_configuration: Optional[
            "capo_eventbridgev2.types.filter_configuration.FilterConfiguration"
        ] = None,
        type: Optional["capo_eventbridgev2.types.ordering_type.OrderingType"] = None,
        starting_position: Optional[
            "capo_eventbridgev2.types.starting_position.StartingPosition"
        ] = None,
        point_in_time_configuration: Optional[
            "capo_eventbridgev2.types.point_in_time_configuration.PointInTimeConfiguration"
        ] = None,
        batch_configuration: Optional[
            "capo_eventbridgev2.types.batch_configuration.BatchConfiguration"
        ] = None,
        transformer: Optional[
            "capo_eventbridgev2.types.transformer.Transformer"
        ] = None,
        retry_policy: Optional[
            "capo_eventbridgev2.types.retry_policy.RetryPolicy"
        ] = None,
        on_failure_configuration: Optional[
            "capo_eventbridgev2.types.on_failure_configuration.OnFailureConfiguration"
        ] = None,
        log_configuration: Optional[
            "capo_eventbridgev2.types.log_configuration.LogConfiguration"
        ] = None,
        state: Optional[
            "capo_eventbridgev2.types.subscriber_state.SubscriberState"
        ] = None,
        tags: Optional["capo_eventbridgev2.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_eventbridgev2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_eventbridgev2.types.create_subscriber_response.CreateSubscriberResponse":
        """<p>Creates a subscriber on an event bus, which delivers matching events to the configured target. The bus must be ACTIVE. Retries carrying the same ClientToken are idempotent. A subscriber that targets an Amazon MSK cluster provisions its connectivity asynchronously after this call returns and begins delivering when its ConnectivityState reaches ACTIVE (see the MskSubscriberActive waiter).</p>

        Args:
            name (str): <p>Name of a subscriber. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '_'.</p>
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            invoke_configuration (capo_eventbridgev2.types.invoke_configuration.InvokeConfiguration): <p>Configuration for how the subscriber invokes its target.</p>
            description (str, optional): <p>Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources.</p>
            filter_configuration (capo_eventbridgev2.types.filter_configuration.FilterConfiguration, optional): <p>Configuration for filtering events delivered to a subscriber. On CreateSubscriber, Filters is required and must contain at least one Filter with a non-empty Pattern. On UpdateSubscriber, an empty <code>FilterConfiguration:{}</code> clears the existing filter. Any non-empty shape (including <code>{Language:X}</code> without Filters) must contain a valid Filters list — same contract as CreateSubscriber. A non-empty Filters list overwrites; an omitted FilterConfiguration preserves existing state. All Filters are implicitly ANDed — an event must match every Filter to be delivered.</p>
            type (capo_eventbridgev2.types.ordering_type.OrderingType, optional): <p>Delivery ordering mode of a subscriber: FIFO delivers events in order within an event group; UNORDERED delivers without an ordering guarantee.</p>
            starting_position (capo_eventbridgev2.types.starting_position.StartingPosition, optional): <p>Starting position for a subscriber.</p>
            point_in_time_configuration (capo_eventbridgev2.types.point_in_time_configuration.PointInTimeConfiguration, optional): <p>Point-in-time configuration for a subscriber. Only applicable when StartingPosition is POINT_IN_TIME.</p>
            batch_configuration (capo_eventbridgev2.types.batch_configuration.BatchConfiguration, optional): <p>Batching configuration for a subscriber.</p>
            transformer (capo_eventbridgev2.types.transformer.Transformer, optional): <p>Transformer configuration for a subscriber.</p>
            retry_policy (capo_eventbridgev2.types.retry_policy.RetryPolicy, optional): <p>Retry policy for a subscriber.</p>
            on_failure_configuration (capo_eventbridgev2.types.on_failure_configuration.OnFailureConfiguration, optional): <p>On-failure configuration: where a failed delivery is sent. Shared by the subscriber and the EventSource.</p>
            log_configuration (capo_eventbridgev2.types.log_configuration.LogConfiguration, optional): <p>Log configuration for a subscriber.</p>
            state (capo_eventbridgev2.types.subscriber_state.SubscriberState, optional): <p>Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked.</p>
            tags (dict[str, str], optional): <p>Tags attached to a resource, as key-value pairs.</p>
            client_token (str, optional): <p>Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>The request reuses the client token of an earlier request with different parameters. Use a new client token, or resend the earlier request unchanged.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.limit_exceeded_exception.LimitExceededException: <p>The request would exceed a service quota for the account.</p>
            capo_eventbridgev2.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>A resource with the same name already exists.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.create_subscriber_request.CreateSubscriberRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.create_subscriber_response.CreateSubscriberResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.create_subscriber

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.create_subscriber.async_create_subscriber(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridgev2.types.create_subscriber_request.CreateSubscriberRequest",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.create_subscriber_request

            return capo_eventbridgev2.types.create_subscriber_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateSubscriber", redact_input=_redact_input),
        )
        input_: capo_eventbridgev2.types.create_subscriber_request.CreateSubscriberRequest = {
            "name": name,
            "event_bus_arn": event_bus_arn,
            "invoke_configuration": invoke_configuration,
        }
        if description is not None:
            input_["description"] = description
        if filter_configuration is not None:
            input_["filter_configuration"] = filter_configuration
        if type is not None:
            input_["type"] = type
        if starting_position is not None:
            input_["starting_position"] = starting_position
        if point_in_time_configuration is not None:
            input_["point_in_time_configuration"] = point_in_time_configuration
        if batch_configuration is not None:
            input_["batch_configuration"] = batch_configuration
        if transformer is not None:
            input_["transformer"] = transformer
        if retry_policy is not None:
            input_["retry_policy"] = retry_policy
        if on_failure_configuration is not None:
            input_["on_failure_configuration"] = on_failure_configuration
        if log_configuration is not None:
            input_["log_configuration"] = log_configuration
        if state is not None:
            input_["state"] = state
        if tags is not None:
            input_["tags"] = tags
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

    async def delete_event_bus(
        self,
        *,
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.delete_event_bus_response.DeleteEventBusResponse":
        """<p>Deletes an event bus. Deletion is asynchronous: the bus moves to DELETING and disappears when complete (see the EventBusDeleted waiter). A bus with subscribers or event sources cannot be deleted.</p>

        Args:
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.resource_in_use_exception.ResourceInUseException: <p>The resource is in use and cannot be deleted. For example, an event bus with subscribers or event sources cannot be deleted until they are deleted.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.delete_event_bus_request.DeleteEventBusRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.delete_event_bus_response.DeleteEventBusResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.delete_event_bus

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.delete_event_bus.async_delete_event_bus(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEventBus")
        )
        input_: capo_eventbridgev2.types.delete_event_bus_request.DeleteEventBusRequest = {
            "event_bus_arn": event_bus_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_event_source(
        self,
        *,
        event_source_arn: "capo_eventbridgev2.types.event_source_arn.EventSourceArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.delete_event_source_response.DeleteEventSourceResponse":
        """<p>Deletes an EventSource. Forwarding from its origin stops.</p>

        Args:
            event_source_arn (str): <p>EventSource ARN: event-sourcev2/&lt;type&gt;/&lt;name&gt;/&lt;id&gt;. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.delete_event_source_request.DeleteEventSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.delete_event_source_response.DeleteEventSourceResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.delete_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.delete_event_source.async_delete_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEventSource")
        )
        input_: capo_eventbridgev2.types.delete_event_source_request.DeleteEventSourceRequest = {
            "event_source_arn": event_source_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_policy(
        self,
        *,
        resource_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        policy_name: Optional["capo_eventbridgev2.types.policy_name.PolicyName"] = None,
        expected_revision_id: Optional[
            "capo_eventbridgev2.types.policy_revision_id.PolicyRevisionId"
        ] = None,
    ) -> "capo_eventbridgev2.types.delete_resource_policy_response.DeleteResourcePolicyResponse":
        """<p>Deletes the named resource policy attached to an event bus.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            policy_name (str, optional): <p>Which named policy to delete. Defaults to "default" when omitted (a delete AWS Resource Access Manager makes on the owner's behalf resolves to "AWS_RAM" instead). The two writers are exclusive in both directions — only Resource Access Manager can delete "AWS_RAM", and only the bus owner can delete "default" — so naming the other party's policy fails with AccessDeniedException. A well-formed name that is neither of the two fails with InvalidInputException.</p>
            expected_revision_id (str, optional): <p>The delete succeeds only if the named policy's current revision ID matches this value; if it differs or the policy does not exist, the operation fails with ConflictException. The "NO_POLICY" sentinel is not valid here. When omitted, deleting an absent policy is an idempotent success. Supplying this value makes the delete non-idempotent: once it succeeds the expected revision no longer exists, so retrying an unanswered request fails with ConflictException even though the policy was deleted. To establish the outcome, read the policy back: ResourceNotFoundException means the delete took effect.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.conflict_exception.ConflictException: <p>A client-supplied precondition (e.g. ExpectedRevisionId on a resource-policy write) did not match the current state of the resource. Retrying the same request will fail again; re-read the resource and re-evaluate before retrying.</p> <p>A conditional request is not retry-safe on its own. If an earlier attempt committed but its response never reached the caller, retrying fails with this error, which is indistinguishable from another writer having won. Compare the resource's current contents with what the request intended: a successful attempt stores a revision ID the caller never saw, so the revision alone cannot tell the two apart, but matching contents mean the change took effect.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.delete_resource_policy_request.DeleteResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.delete_resource_policy_response.DeleteResourcePolicyResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.delete_resource_policy

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.delete_resource_policy.async_delete_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourcePolicy")
        )
        input_: capo_eventbridgev2.types.delete_resource_policy_request.DeleteResourcePolicyRequest = {
            "resource_arn": resource_arn
        }
        if policy_name is not None:
            input_["policy_name"] = policy_name
        if expected_revision_id is not None:
            input_["expected_revision_id"] = expected_revision_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_subscriber(
        self,
        *,
        subscriber_arn: "capo_eventbridgev2.types.subscriber_arn.SubscriberArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.delete_subscriber_response.DeleteSubscriberResponse":
        """<p>Deletes a subscriber. Events are no longer delivered to its target.</p>

        Args:
            subscriber_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies a subscriber.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.delete_subscriber_request.DeleteSubscriberRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.delete_subscriber_response.DeleteSubscriberResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.delete_subscriber

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.delete_subscriber.async_delete_subscriber(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSubscriber")
        )
        input_: capo_eventbridgev2.types.delete_subscriber_request.DeleteSubscriberRequest = {
            "subscriber_arn": subscriber_arn
        }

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
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> (
        "capo_eventbridgev2.types.describe_event_bus_response.DescribeEventBusResponse"
    ):
        """<p>Returns the full configuration and lifecycle state of an event bus.</p>

        Args:
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.describe_event_bus_request.DescribeEventBusRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.describe_event_bus_response.DescribeEventBusResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.describe_event_bus

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.describe_event_bus.async_describe_event_bus(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEventBus")
        )
        input_: capo_eventbridgev2.types.describe_event_bus_request.DescribeEventBusRequest = {
            "event_bus_arn": event_bus_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_event_bus_active(
        self,
        *,
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> (
        "capo_eventbridgev2.types.describe_event_bus_response.DescribeEventBusResponse"
    ):
        """Waits until the event bus reports ACTIVE. Use after CreateEventBus (bus starts in CREATING) or UpdateEventBus (bus moves to UPDATING) before invoking operations that require an ACTIVE bus. Fails fast on the terminal failure states CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED, surfacing StateReason. CREATING, UPDATING, and DELETING are intentionally unmodeled intermediate states that fall through to the implicit retry.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_eventbridgev2.types.describe_event_bus_response.DescribeEventBusResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_event_bus(  # noqa: F841
                    config_overrides=config_overrides, event_bus_arn=event_bus_arn
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("state", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "event_bus_active",
                    "output State stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("state", op_output), "stringEquals", "UPDATE_FAILED"
            ):
                raise WaiterFailedError(
                    "event_bus_active",
                    "output State stringEquals UPDATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("state", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "event_bus_active",
                    "output State stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("state", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("event_bus_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_event_bus_deleted(
        self,
        *,
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> ServiceError:
        """Waits until the event bus is fully deleted, signaled by DescribeEventBus returning ResourceNotFoundException. Use after DeleteEventBus. Fails fast on the terminal DELETE_FAILED state, surfacing StateReason; retry DeleteEventBus after removing subscribers.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_eventbridgev2.types.describe_event_bus_response.DescribeEventBusResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_event_bus(  # noqa: F841
                    config_overrides=config_overrides, event_bus_arn=event_bus_arn
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("state", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "event_bus_deleted",
                    "output State stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("event_bus_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def describe_event_source(
        self,
        *,
        event_source_arn: "capo_eventbridgev2.types.event_source_arn.EventSourceArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.describe_event_source_response.DescribeEventSourceResponse":
        """<p>Returns the full configuration and lifecycle state of an EventSource.</p>

        Args:
            event_source_arn (str): <p>EventSource ARN: event-sourcev2/&lt;type&gt;/&lt;name&gt;/&lt;id&gt;. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.describe_event_source_request.DescribeEventSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.describe_event_source_response.DescribeEventSourceResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.describe_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.describe_event_source.async_describe_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_eventbridgev2.types.describe_event_source_response.DescribeEventSourceResponse",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.describe_event_source_response

            return capo_eventbridgev2.types.describe_event_source_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeEventSource", redact_output=_redact_output),
        )
        input_: capo_eventbridgev2.types.describe_event_source_request.DescribeEventSourceRequest = {
            "event_source_arn": event_source_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_subscriber(
        self,
        *,
        subscriber_arn: "capo_eventbridgev2.types.subscriber_arn.SubscriberArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.describe_subscriber_response.DescribeSubscriberResponse":
        """<p>Returns the full configuration and state of a subscriber.</p>

        Args:
            subscriber_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies a subscriber.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.describe_subscriber_request.DescribeSubscriberRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.describe_subscriber_response.DescribeSubscriberResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.describe_subscriber

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.describe_subscriber.async_describe_subscriber(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_eventbridgev2.types.describe_subscriber_response.DescribeSubscriberResponse",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.describe_subscriber_response

            return (
                capo_eventbridgev2.types.describe_subscriber_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeSubscriber", redact_output=_redact_output),
        )
        input_: capo_eventbridgev2.types.describe_subscriber_request.DescribeSubscriberRequest = {
            "subscriber_arn": subscriber_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_msk_subscriber_active(
        self,
        *,
        subscriber_arn: "capo_eventbridgev2.types.subscriber_arn.SubscriberArn",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 300,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.describe_subscriber_response.DescribeSubscriberResponse":
        """Waits until an Amazon MSK subscriber's connectivity reports ACTIVE. Use after CreateSubscriber or UpdateSubscriber on a subscriber that targets an MSK cluster. Fails fast on PROVISION_FAILED, surfacing MskDetails.StateReason. PROVISIONING falls through to the implicit retry. Applies only to MSK subscribers; other subscribers return no MskDetails, so the waiter times out.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            subscriber_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies a subscriber.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_eventbridgev2.types.describe_subscriber_response.DescribeSubscriberResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_subscriber(  # noqa: F841
                    config_overrides=config_overrides, subscriber_arn=subscriber_arn
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search(
                    "subscriber_details.msk_details.connectivity_state", op_output
                ),
                "stringEquals",
                "PROVISION_FAILED",
            ):
                raise WaiterFailedError(
                    "msk_subscriber_active",
                    "output SubscriberDetails.MskDetails.ConnectivityState stringEquals PROVISION_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search(
                    "subscriber_details.msk_details.connectivity_state", op_output
                ),
                "stringEquals",
                "ACTIVE",
            ):
                return op_output
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("msk_subscriber_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_resource_policy(
        self,
        *,
        resource_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        policy_name: Optional["capo_eventbridgev2.types.policy_name.PolicyName"] = None,
    ) -> "capo_eventbridgev2.types.get_resource_policy_response.GetResourcePolicyResponse":
        """<p>Returns the named resource policy attached to an event bus. Fails with ResourceNotFoundException when the event bus or the named policy does not exist.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            policy_name (str, optional): <p>Which named policy to read. Defaults to "default" when omitted (a read AWS Resource Access Manager makes on the owner's behalf resolves to "AWS_RAM" instead). Unlike writing, neither name is reserved on a read: the bus owner can read both. There is no fallback between the two, so a bus shared only through Resource Access Manager fails with ResourceNotFoundException until "AWS_RAM" is named explicitly. A well-formed name that is neither of the two fails with InvalidInputException.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.get_resource_policy_request.GetResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.get_resource_policy_response.GetResourcePolicyResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourcePolicy")
        )
        input_: capo_eventbridgev2.types.get_resource_policy_request.GetResourcePolicyRequest = {
            "resource_arn": resource_arn
        }
        if policy_name is not None:
            input_["policy_name"] = policy_name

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
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        name_prefix: Optional[
            "capo_eventbridgev2.types.event_bus_name.EventBusName"
        ] = None,
        event_bus_account_id: Optional[
            "capo_eventbridgev2.types.account_id.AccountId"
        ] = None,
        next_token: Optional["capo_eventbridgev2.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridgev2.types.max_results.MaxResults"] = None,
    ) -> "capo_eventbridgev2.types.list_event_buses_response.ListEventBusesResponse":
        """<p>Lists the event buses visible to the caller: buses the account owns and buses shared with it through AWS RAM. Shared entries carry identity fields only (Name, EventBusArn, EventBusAccountId); owned entries carry every summary field. Set EventBusAccountId to scope the list to one owner account.</p>

        Args:
            name_prefix (str, optional): <p>Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '_'. The grammar matches the name segment of EventBusArn (event-busv2/&lt;name&gt;/&lt;id&gt;), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears.</p>
            event_bus_account_id (str, optional): <p>AWS Account Id.</p>
            next_token (str, optional): <p>Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results.</p>
            max_results (int, optional): <p>Maximum number of results to return in one page of a List operation.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.list_event_buses_request.ListEventBusesRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.list_event_buses_response.ListEventBusesResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.list_event_buses

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.list_event_buses.async_list_event_buses(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEventBuses")
        )
        input_: capo_eventbridgev2.types.list_event_buses_request.ListEventBusesRequest = {}
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
        if event_bus_account_id is not None:
            input_["event_bus_account_id"] = event_bus_account_id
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

    async def iter_list_event_buses(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        name_prefix: Optional[
            "capo_eventbridgev2.types.event_bus_name.EventBusName"
        ] = None,
        event_bus_account_id: Optional[
            "capo_eventbridgev2.types.account_id.AccountId"
        ] = None,
        next_token: Optional["capo_eventbridgev2.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridgev2.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_eventbridgev2.types.event_bus_summary.EventBusSummary]":
        _token = next_token
        while True:
            _response = await self.list_event_buses(
                config_overrides=config_overrides,
                name_prefix=name_prefix,
                event_bus_account_id=event_bus_account_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("event_buses",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_event_sources(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        event_bus_arn: Optional[
            "capo_eventbridgev2.types.event_bus_arn.EventBusArn"
        ] = None,
        name_prefix: Optional[
            "capo_eventbridgev2.types.event_source_name.EventSourceName"
        ] = None,
        next_token: Optional["capo_eventbridgev2.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridgev2.types.max_results.MaxResults"] = None,
    ) -> (
        "capo_eventbridgev2.types.list_event_sources_response.ListEventSourcesResponse"
    ):
        """<p>Lists EventSources as summaries. By default the list spans the EventSources the caller account owns; set EventBusArn to scope it to one bus. Use DescribeEventSource to retrieve full configuration.</p>

        Args:
            event_bus_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            name_prefix (str, optional): <p>EventSource name. First character alphanumeric; the rest may add '.', '-', '_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/&lt;type&gt;/&lt;name&gt;/&lt;id&gt;), mirroring EventBusName, so a name the ARN cannot represent cannot be created.</p>
            next_token (str, optional): <p>Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results.</p>
            max_results (int, optional): <p>Maximum number of results to return in one page of a List operation.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.list_event_sources_request.ListEventSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.list_event_sources_response.ListEventSourcesResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.list_event_sources

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.list_event_sources.async_list_event_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEventSources")
        )
        input_: capo_eventbridgev2.types.list_event_sources_request.ListEventSourcesRequest = {}
        if event_bus_arn is not None:
            input_["event_bus_arn"] = event_bus_arn
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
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

    async def iter_list_event_sources(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        event_bus_arn: Optional[
            "capo_eventbridgev2.types.event_bus_arn.EventBusArn"
        ] = None,
        name_prefix: Optional[
            "capo_eventbridgev2.types.event_source_name.EventSourceName"
        ] = None,
        next_token: Optional["capo_eventbridgev2.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridgev2.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_eventbridgev2.types.event_source_summary.EventSourceSummary]":
        _token = next_token
        while True:
            _response = await self.list_event_sources(
                config_overrides=config_overrides,
                event_bus_arn=event_bus_arn,
                name_prefix=name_prefix,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("event_sources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resource_policies(
        self,
        *,
        resource_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        next_token: Optional["capo_eventbridgev2.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridgev2.types.max_results.MaxResults"] = None,
    ) -> "capo_eventbridgev2.types.list_resource_policies_response.ListResourcePoliciesResponse":
        """<p>Lists the resource policies attached to an event bus as summaries (policy name and revision ID). Use GetResourcePolicy to retrieve a policy document.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            next_token (str, optional): <p>Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results.</p>
            max_results (int, optional): <p>Maximum number of results to return in one page of a List operation.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.list_resource_policies_request.ListResourcePoliciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.list_resource_policies_response.ListResourcePoliciesResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.list_resource_policies

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.list_resource_policies.async_list_resource_policies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResourcePolicies")
        )
        input_: capo_eventbridgev2.types.list_resource_policies_request.ListResourcePoliciesRequest = {
            "resource_arn": resource_arn
        }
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

    async def iter_list_resource_policies(
        self,
        *,
        resource_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        next_token: Optional["capo_eventbridgev2.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridgev2.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_eventbridgev2.types.resource_policy_summary.ResourcePolicySummary]":
        _token = next_token
        while True:
            _response = await self.list_resource_policies(
                config_overrides=config_overrides,
                resource_arn=resource_arn,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("policy_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_subscribers(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        event_bus_arn: Optional[
            "capo_eventbridgev2.types.event_bus_arn.EventBusArn"
        ] = None,
        name_prefix: Optional[
            "capo_eventbridgev2.types.subscriber_name.SubscriberName"
        ] = None,
        next_token: Optional["capo_eventbridgev2.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridgev2.types.max_results.MaxResults"] = None,
    ) -> "capo_eventbridgev2.types.list_subscribers_response.ListSubscribersResponse":
        """<p>Lists subscribers as summaries. By default the list spans the subscribers the caller account owns across all buses; set EventBusArn to scope it to one bus. Use DescribeSubscriber to retrieve full configuration.</p>

        Args:
            event_bus_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            name_prefix (str, optional): <p>Name of a subscriber. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '_'.</p>
            next_token (str, optional): <p>Opaque pagination token returned by a List operation. Pass it back in the next request to retrieve the next page of results.</p>
            max_results (int, optional): <p>Maximum number of results to return in one page of a List operation.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.list_subscribers_request.ListSubscribersRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.list_subscribers_response.ListSubscribersResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.list_subscribers

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.list_subscribers.async_list_subscribers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSubscribers")
        )
        input_: capo_eventbridgev2.types.list_subscribers_request.ListSubscribersRequest = {}
        if event_bus_arn is not None:
            input_["event_bus_arn"] = event_bus_arn
        if name_prefix is not None:
            input_["name_prefix"] = name_prefix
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

    async def iter_list_subscribers(
        self,
        *,
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        event_bus_arn: Optional[
            "capo_eventbridgev2.types.event_bus_arn.EventBusArn"
        ] = None,
        name_prefix: Optional[
            "capo_eventbridgev2.types.subscriber_name.SubscriberName"
        ] = None,
        next_token: Optional["capo_eventbridgev2.types.next_token.NextToken"] = None,
        max_results: Optional["capo_eventbridgev2.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_eventbridgev2.types.subscriber_summary.SubscriberSummary]":
        _token = next_token
        while True:
            _response = await self.list_subscribers(
                config_overrides=config_overrides,
                event_bus_arn=event_bus_arn,
                name_prefix=name_prefix,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("subscribers",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_eventbridgev2.types.taggable_resource_arn.TaggableResourceArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists the tags on an event bus, subscriber, or event source.</p>

        Args:
            resource_arn (str): <p>ARN for an EventBridge resource that supports tagging: event buses, subscribers, and event sources.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_eventbridgev2.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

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
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        entries: "capo_eventbridgev2.types.put_events_request_entry_list.PutEventsRequestEntryList",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        deduplication_configuration: Optional[
            "capo_eventbridgev2.types.deduplication_configuration.DeduplicationConfiguration"
        ] = None,
    ) -> "capo_eventbridgev2.types.put_events_response.PutEventsResponse":
        """<p>Publishes events to an event bus.</p> <p>The total size of all event entries in a request must not exceed 1 MB (1,048,576 bytes). The limit applies to the request as a whole, not to individual entries. If you exceed the limit, the request fails with <code>InvalidInputException</code> and the service publishes none of the entries in the request.</p>

        Args:
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            entries (list[capo_eventbridgev2.types.put_events_request_entry.PutEventsRequestEntry]): <p>List of event entries to publish. Must contain at least one entry.</p>
            deduplication_configuration (capo_eventbridgev2.types.deduplication_configuration.DeduplicationConfiguration, optional): <p>Request-level deduplication settings, applied to every entry in the batch.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.put_events_request.PutEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.put_events_response.PutEventsResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.put_events

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.put_events.async_put_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridgev2.types.put_events_request.PutEventsRequest",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.put_events_request

            return capo_eventbridgev2.types.put_events_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutEvents", redact_input=_redact_input)
        )
        input_: capo_eventbridgev2.types.put_events_request.PutEventsRequest = {
            "event_bus_arn": event_bus_arn,
            "entries": entries,
        }
        if deduplication_configuration is not None:
            input_["deduplication_configuration"] = deduplication_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_raw_events(
        self,
        *,
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        entries: "capo_eventbridgev2.types.put_raw_events_request_entry_list.PutRawEventsRequestEntryList",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        schema_registry_configuration: Optional[
            "capo_eventbridgev2.types.schema_registry_configuration.SchemaRegistryConfiguration"
        ] = None,
        deduplication_configuration: Optional[
            "capo_eventbridgev2.types.deduplication_configuration.DeduplicationConfiguration"
        ] = None,
    ) -> "capo_eventbridgev2.types.put_raw_events_response.PutRawEventsResponse":
        """<p>Publishes pre-shaped events to an event bus.</p> <p>The total size of all event entries in a request must not exceed 1 MB (1,048,576 bytes), including the <code>Data</code> payload and the keys and values of <code>Metadata</code> for each entry. The limit applies to the request as a whole, not to individual entries.</p> <p>If you exceed the limit, the request fails with <code>InvalidInputException</code>, and the service doesn't publish any of the entries in the request.</p>

        Args:
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            entries (list[capo_eventbridgev2.types.put_raw_events_request_entry.PutRawEventsRequestEntry]): <p>List of event entries to publish. Must contain at least one entry.</p>
            schema_registry_configuration (capo_eventbridgev2.types.schema_registry_configuration.SchemaRegistryConfiguration, optional): <p>Schema-registry settings for encoding open-format (Avro/Protobuf) events. Required for open-format entries; ignored for JSON entries. The registry is read with the caller's credentials, so the caller needs read access to the registry it references.</p>
            deduplication_configuration (capo_eventbridgev2.types.deduplication_configuration.DeduplicationConfiguration, optional): <p>Request-level deduplication settings, applied to every entry in the batch.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.schema_registry_unavailable_exception.SchemaRegistryUnavailableException: <p>The configured schema registry could not be reached. Retry the request.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.put_raw_events_request.PutRawEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.put_raw_events_response.PutRawEventsResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.put_raw_events

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.put_raw_events.async_put_raw_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridgev2.types.put_raw_events_request.PutRawEventsRequest",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.put_raw_events_request

            return capo_eventbridgev2.types.put_raw_events_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutRawEvents", redact_input=_redact_input),
        )
        input_: capo_eventbridgev2.types.put_raw_events_request.PutRawEventsRequest = {
            "event_bus_arn": event_bus_arn,
            "entries": entries,
        }
        if schema_registry_configuration is not None:
            input_["schema_registry_configuration"] = schema_registry_configuration
        if deduplication_configuration is not None:
            input_["deduplication_configuration"] = deduplication_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_resource_policy(
        self,
        *,
        resource_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        policy_document: "capo_eventbridgev2.types.policy_document.PolicyDocument",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        policy_name: Optional["capo_eventbridgev2.types.policy_name.PolicyName"] = None,
        expected_revision_id: Optional[
            "capo_eventbridgev2.types.policy_revision_id.PolicyRevisionId"
        ] = None,
    ) -> "capo_eventbridgev2.types.put_resource_policy_response.PutResourcePolicyResponse":
        """<p>Attaches a named resource policy to an event bus — the only resource type that supports policies; other resource ARNs are rejected. Each bus holds two named policies: "default" (customer-managed, full IAM policy language including Deny) and "AWS_RAM" (written exclusively by AWS Resource Access Manager to reflect resource shares). Both policies are evaluated on cross-account authorization; an explicit Deny in either overrides an Allow in the other. Operations that omit PolicyName target "default". A "default" policy that would grant public access is rejected with PublicPolicyException and is not attached; this check is always on and cannot be disabled.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            policy_document (str): <p>A resource policy document, as a JSON string. The maximum size is 389,120 bytes of UTF-8; the byte limit is enforced by the service.</p>
            policy_name (str, optional): <p>Which named policy to write. Defaults to "default", the customer-managed policy, when omitted (a write AWS Resource Access Manager makes on the owner's behalf resolves to "AWS_RAM" instead). The two writers are exclusive in both directions — only Resource Access Manager can write "AWS_RAM", and only the bus owner can write "default" — so naming the other party's policy fails with AccessDeniedException. A well-formed name that is neither of the two fails with InvalidInputException.</p>
            expected_revision_id (str, optional): <p>The write succeeds only if the named policy's current revision ID matches this value; a policy that does not exist yet matches only the sentinel "NO_POLICY" (create-only). On mismatch the operation fails with ConflictException. When omitted, the write is unconditional. Every attempt stores a newly generated revision ID, so retrying an unanswered request can conflict with the caller's own earlier attempt; read the policy back and compare it with the one you intended before treating a conflict as another writer's change.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.conflict_exception.ConflictException: <p>A client-supplied precondition (e.g. ExpectedRevisionId on a resource-policy write) did not match the current state of the resource. Retrying the same request will fail again; re-read the resource and re-evaluate before retrying.</p> <p>A conditional request is not retry-safe on its own. If an earlier attempt committed but its response never reached the caller, retrying fails with this error, which is indistinguishable from another writer having won. Compare the resource's current contents with what the request intended: a successful attempt stores a revision ID the caller never saw, so the revision alone cannot tell the two apart, but matching contents mean the change took effect.</p>
            capo_eventbridgev2.errors.policy_length_exceeded_exception.PolicyLengthExceededException: <p>The policy document exceeds the maximum allowed size.</p>
            capo_eventbridgev2.errors.public_policy_exception.PublicPolicyException: <p>The policy was rejected because it would grant public access to the event bus. A statement grants public access when its principal is a wildcard and no condition limits the callers to specific AWS accounts or principals. To fix it, replace the wildcard principal with specific principals, or add a condition that limits the callers to specific AWS accounts. Conditions on event content (events:source, events:detail-type, events:Metadata/*) do not identify the caller and do not make a wildcard principal non-public. Returned only for the "default" policy; the "AWS_RAM" policy is composed by AWS Resource Access Manager and never grants public access.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.put_resource_policy_request.PutResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.put_resource_policy_response.PutResourcePolicyResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.put_resource_policy

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.put_resource_policy.async_put_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutResourcePolicy")
        )
        input_: capo_eventbridgev2.types.put_resource_policy_request.PutResourcePolicyRequest = {
            "resource_arn": resource_arn,
            "policy_document": policy_document,
        }
        if policy_name is not None:
            input_["policy_name"] = policy_name
        if expected_revision_id is not None:
            input_["expected_revision_id"] = expected_revision_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_resource(
        self,
        *,
        arn: "capo_eventbridgev2.types.revocable_resource_arn.RevocableResourceArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.revoke_resource_response.RevokeResourceResponse":
        """<p>Revokes a subscriber or an EventSource. The bus owner calls this to withdraw a misbehaving resource attached to their bus. Revocation is terminal: there is no operation that clears it. A revoked resource refuses mutating operations with InvalidStateException; delete stays available for cleanup.</p>

        Args:
            arn (str): <p>ARN of a resource a bus owner can revoke: a subscriber or an EventSource. The pattern is the revocable subset of TaggableResourceArn; buses are not revocable.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.revoke_resource_request.RevokeResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.revoke_resource_response.RevokeResourceResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.revoke_resource

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.revoke_resource.async_revoke_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeResource")
        )
        input_: capo_eventbridgev2.types.revoke_resource_request.RevokeResourceRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def rotate_webhook_credentials(
        self,
        *,
        event_source_arn: "capo_eventbridgev2.types.webhook_event_source_arn.WebhookEventSourceArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        credential: Optional[
            "capo_eventbridgev2.types.webhook_credential.WebhookCredential"
        ] = None,
        client_token: Optional[
            "capo_eventbridgev2.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_eventbridgev2.types.rotate_webhook_credentials_response.RotateWebhookCredentialsResponse":
        """<p>Sets a new credential on a webhook EventSource. If you supply Credential, EventBridge uses that value. Otherwise, EventBridge generates one. For HTTP Basic authentication, only the password changes. The username does not change. EventBridge never returns the credential. To read a generated value, call secretsmanager:GetSecretValue on the secret that SecretArn identifies.</p> <p>You can rotate the credential of an EventSource in the ACTIVE, UPDATING, or UPDATE_FAILED state. For a revoked EventSource or an EventSource in any other state, EventBridge returns InvalidStateException. EventBridge also returns InvalidStateException if the secret of the EventSource is scheduled for deletion or has been deleted.</p> <p>If you rotate the credential of one EventSource too many times in 24 hours, EventBridge returns LimitExceededException. Retry later. The limit becomes available again automatically.</p> <p>If AWS Secrets Manager throttles the call, EventBridge returns ThrottlingException. Retry later.</p> <p>To use this operation, you must have the following permissions in your IAM policy:</p> <ul> <li> <p>secretsmanager:PutSecretValue on the secret of the EventSource</p> </li> <li> <p>secretsmanager:GetSecretValue on the secret of the EventSource, for HTTP Basic authentication only</p> </li> <li> <p>kms:GenerateDataKey and kms:Decrypt on the AWS KMS key that encrypts the secret</p> </li> </ul> <p>The resource policy of the secret must not deny the secretsmanager actions.</p> <p>EventBridge accepts the new credential when this call returns. In rare cases, the new credential takes up to 2 minutes to reach every EventBridge endpoint.</p> <p>EventBridge also accepts the previous credential for 15 minutes after the rotation. The window ends at the CreatedDate of the AWSCURRENT secret version plus 15 minutes. Only the credential that the most recent rotation replaced stays valid. If you rotate again within 15 minutes, the older credential stops working immediately.</p> <p>A retry with the same ClientToken within 8 hours returns the same result and does not rotate again. A retry of a rotation that supplied a value can arrive after a later rotation completed. In that case, the retried value becomes the current credential, and the credential it replaces does not stay valid.</p>

        Args:
            event_source_arn (str): <p>The ARN of the webhook EventSource.</p>
            credential (capo_eventbridgev2.types.webhook_credential.WebhookCredential, optional): <p>The new credential. Set the member that matches the authentication type of the EventSource. If you set a member that does not match the authentication type, EventBridge returns InvalidInputException. If you omit Credential, EventBridge generates a value.</p>
            client_token (str, optional): <p>Unique, case-sensitive identifier that ensures the idempotency of the request. The SDK generates one automatically when the field is omitted.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: <p>The request reuses the client token of an earlier request with different parameters. Use a new client token, or resend the earlier request unchanged.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.limit_exceeded_exception.LimitExceededException: <p>The request would exceed a service quota for the account.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.rotate_webhook_credentials_request.RotateWebhookCredentialsRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.rotate_webhook_credentials_response.RotateWebhookCredentialsResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.rotate_webhook_credentials

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.rotate_webhook_credentials.async_rotate_webhook_credentials(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridgev2.types.rotate_webhook_credentials_request.RotateWebhookCredentialsRequest",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.rotate_webhook_credentials_request

            return capo_eventbridgev2.types.rotate_webhook_credentials_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("RotateWebhookCredentials", redact_input=_redact_input),
        )
        input_: capo_eventbridgev2.types.rotate_webhook_credentials_request.RotateWebhookCredentialsRequest = {
            "event_source_arn": event_source_arn
        }
        if credential is not None:
            input_["credential"] = credential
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

    async def tag_resource(
        self,
        *,
        resource_arn: "capo_eventbridgev2.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_eventbridgev2.types.tag_map.TagMap",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.tag_resource_response.TagResourceResponse":
        """<p>Adds or replaces tags on an event bus, subscriber, or event source.</p>

        Args:
            resource_arn (str): <p>ARN for an EventBridge resource that supports tagging: event buses, subscribers, and event sources.</p>
            tags (dict[str, str]): <p>Tags attached to a resource, as key-value pairs.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.limit_exceeded_exception.LimitExceededException: <p>The request would exceed a service quota for the account.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.tag_resource

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_eventbridgev2.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_eventbridgev2.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_eventbridgev2.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
    ) -> "capo_eventbridgev2.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from an event bus, subscriber, or event source.</p>

        Args:
            resource_arn (str): <p>ARN for an EventBridge resource that supports tagging: event buses, subscribers, and event sources.</p>
            tag_keys (list[str]): <p>List of tag keys.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.untag_resource

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_eventbridgev2.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_event_bus(
        self,
        *,
        event_bus_arn: "capo_eventbridgev2.types.event_bus_arn.EventBusArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        description: Optional[
            "capo_eventbridgev2.types.description.Description"
        ] = None,
        encryption_configuration: Optional[
            "capo_eventbridgev2.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        storage_configuration: Optional[
            "capo_eventbridgev2.types.storage_configuration.StorageConfiguration"
        ] = None,
    ) -> "capo_eventbridgev2.types.update_event_bus_response.UpdateEventBusResponse":
        """<p>Updates an event bus. The update is asynchronous: the bus moves to UPDATING and returns to ACTIVE when the change is applied. Fields omitted from the request are left unchanged.</p>

        Args:
            event_bus_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>
            description (str, optional): <p>Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources.</p>
            encryption_configuration (capo_eventbridgev2.types.encryption_configuration.EncryptionConfiguration, optional): <p>Encryption configuration for an event bus.</p>
            storage_configuration (capo_eventbridgev2.types.storage_configuration.StorageConfiguration, optional): <p>Event storage configuration for an event bus.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.update_event_bus_request.UpdateEventBusRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.update_event_bus_response.UpdateEventBusResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.update_event_bus

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.update_event_bus.async_update_event_bus(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEventBus")
        )
        input_: capo_eventbridgev2.types.update_event_bus_request.UpdateEventBusRequest = {
            "event_bus_arn": event_bus_arn
        }
        if description is not None:
            input_["description"] = description
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_event_source(
        self,
        *,
        event_source_arn: "capo_eventbridgev2.types.event_source_arn.EventSourceArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        configuration: Optional[
            "capo_eventbridgev2.types.event_source_configuration.EventSourceConfiguration"
        ] = None,
        description: Optional[
            "capo_eventbridgev2.types.description.Description"
        ] = None,
    ) -> "capo_eventbridgev2.types.update_event_source_response.UpdateEventSourceResponse":
        """<p>Updates an EventSource. Fields omitted from the request are left unchanged.</p>

        Args:
            event_source_arn (str): <p>EventSource ARN: event-sourcev2/&lt;type&gt;/&lt;name&gt;/&lt;id&gt;. The type segment is set by the service (aws.service for AWS service events, aws.partner for partner events, webhook for webhook events) and is not part of the resource's name. The id segment is a 25-character identifier generated by the service.</p>
            configuration (capo_eventbridgev2.types.event_source_configuration.EventSourceConfiguration, optional): <p>Discriminated EventSource configuration. Exactly one variant must be set.</p>
            description (str, optional): <p>Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.limit_exceeded_exception.LimitExceededException: <p>The request would exceed a service quota for the account.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.update_event_source_request.UpdateEventSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.update_event_source_response.UpdateEventSourceResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.update_event_source

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.update_event_source.async_update_event_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridgev2.types.update_event_source_request.UpdateEventSourceRequest",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.update_event_source_request

            return (
                capo_eventbridgev2.types.update_event_source_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateEventSource", redact_input=_redact_input),
        )
        input_: capo_eventbridgev2.types.update_event_source_request.UpdateEventSourceRequest = {
            "event_source_arn": event_source_arn
        }
        if configuration is not None:
            input_["configuration"] = configuration
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_subscriber(
        self,
        *,
        subscriber_arn: "capo_eventbridgev2.types.subscriber_arn.SubscriberArn",
        config_overrides: Optional[AsyncEventBridgeV2ClientConfig] = None,
        description: Optional[
            "capo_eventbridgev2.types.description.Description"
        ] = None,
        state: Optional[
            "capo_eventbridgev2.types.subscriber_state.SubscriberState"
        ] = None,
        resume_position: Optional[
            "capo_eventbridgev2.types.resume_position.ResumePosition"
        ] = None,
        invoke_configuration: Optional[
            "capo_eventbridgev2.types.update_invoke_configuration.UpdateInvokeConfiguration"
        ] = None,
        filter_configuration: Optional[
            "capo_eventbridgev2.types.filter_configuration.FilterConfiguration"
        ] = None,
        batch_configuration: Optional[
            "capo_eventbridgev2.types.batch_configuration.BatchConfiguration"
        ] = None,
        transformer: Optional[
            "capo_eventbridgev2.types.transformer.Transformer"
        ] = None,
        retry_policy: Optional[
            "capo_eventbridgev2.types.retry_policy.RetryPolicy"
        ] = None,
        on_failure_configuration: Optional[
            "capo_eventbridgev2.types.on_failure_configuration.OnFailureConfiguration"
        ] = None,
        log_configuration: Optional[
            "capo_eventbridgev2.types.log_configuration.LogConfiguration"
        ] = None,
    ) -> "capo_eventbridgev2.types.update_subscriber_response.UpdateSubscriberResponse":
        """<p>Updates a subscriber. Fields omitted from the request are left unchanged. Changing an Amazon MSK subscriber's connectivity can re-provision it; when it does, the subscriber resumes delivering once its ConnectivityState returns to ACTIVE (see the MskSubscriberActive waiter).</p>

        Args:
            subscriber_arn (str): <p>The Amazon Resource Name (ARN) that uniquely identifies a subscriber.</p>
            description (str, optional): <p>Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources.</p>
            state (capo_eventbridgev2.types.subscriber_state.SubscriberState, optional): <p>Customer-controlled run state of a subscriber, set on create or update. Distinct from the bus lifecycle vocabulary, where ACTIVE means "provisioned and healthy". Delivery requires State RUNNING on a subscriber that is not revoked.</p>
            resume_position (capo_eventbridgev2.types.resume_position.ResumePosition, optional): <p>Position from which delivery resumes when a subscriber is unpaused. Honored only on an UpdateSubscriber call that transitions State from STOPPED to RUNNING (unpause); ignored on any other call and not accepted on Create. Defaults to LAST_PROCESSED when omitted.</p>
            invoke_configuration (capo_eventbridgev2.types.update_invoke_configuration.UpdateInvokeConfiguration, optional): <p>Update-able configuration for how the subscriber invokes its target.</p>
            filter_configuration (capo_eventbridgev2.types.filter_configuration.FilterConfiguration, optional): <p>Configuration for filtering events delivered to a subscriber. On CreateSubscriber, Filters is required and must contain at least one Filter with a non-empty Pattern. On UpdateSubscriber, an empty <code>FilterConfiguration:{}</code> clears the existing filter. Any non-empty shape (including <code>{Language:X}</code> without Filters) must contain a valid Filters list — same contract as CreateSubscriber. A non-empty Filters list overwrites; an omitted FilterConfiguration preserves existing state. All Filters are implicitly ANDed — an event must match every Filter to be delivered.</p>
            batch_configuration (capo_eventbridgev2.types.batch_configuration.BatchConfiguration, optional): <p>Batching configuration for a subscriber.</p>
            transformer (capo_eventbridgev2.types.transformer.Transformer, optional): <p>Transformer configuration for a subscriber.</p>
            retry_policy (capo_eventbridgev2.types.retry_policy.RetryPolicy, optional): <p>Retry policy for a subscriber.</p>
            on_failure_configuration (capo_eventbridgev2.types.on_failure_configuration.OnFailureConfiguration, optional): <p>On-failure configuration: where a failed delivery is sent. Shared by the subscriber and the EventSource.</p>
            log_configuration (capo_eventbridgev2.types.log_configuration.LogConfiguration, optional): <p>Log configuration for a subscriber.</p>

        Raises:
            capo_eventbridgev2.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have the permissions required to perform the operation. This error is also returned when the operation cannot use the AWS KMS key for the event bus.</p>
            capo_eventbridgev2.errors.internal_exception.InternalException: <p>The request failed because of an internal service error. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_input_exception.InvalidInputException: <p>A request parameter is missing or not valid.</p>
            capo_eventbridgev2.errors.throttling_exception.ThrottlingException: <p>The request was throttled because it exceeds a request rate limit. Retry the request with backoff.</p>
            capo_eventbridgev2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Another change to the resource is already in progress. Retry the request.</p>
            capo_eventbridgev2.errors.invalid_state_exception.InvalidStateException: <p>The resource is not in a state that allows the operation. For example, an event bus that is still being created cannot accept events.</p>
            capo_eventbridgev2.errors.limit_exceeded_exception.LimitExceededException: <p>The request would exceed a service quota for the account.</p>
            capo_eventbridgev2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource does not exist.</p>
            capo_eventbridgev2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_eventbridgev2.types.update_subscriber_request.UpdateSubscriberRequest]",
        ) -> AsyncOperationResponse[
            "capo_eventbridgev2.types.update_subscriber_response.UpdateSubscriberResponse"
        ]:
            import capo_eventbridgev2._operations.aws_events_v2.update_subscriber

            (
                output,
                http_response,
            ) = await capo_eventbridgev2._operations.aws_events_v2.update_subscriber.async_update_subscriber(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_eventbridgev2.types.update_subscriber_request.UpdateSubscriberRequest",
        ) -> dict[str, Any]:
            import capo_eventbridgev2.types.update_subscriber_request

            return capo_eventbridgev2.types.update_subscriber_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateSubscriber", redact_input=_redact_input),
        )
        input_: capo_eventbridgev2.types.update_subscriber_request.UpdateSubscriberRequest = {
            "subscriber_arn": subscriber_arn
        }
        if description is not None:
            input_["description"] = description
        if state is not None:
            input_["state"] = state
        if resume_position is not None:
            input_["resume_position"] = resume_position
        if invoke_configuration is not None:
            input_["invoke_configuration"] = invoke_configuration
        if filter_configuration is not None:
            input_["filter_configuration"] = filter_configuration
        if batch_configuration is not None:
            input_["batch_configuration"] = batch_configuration
        if transformer is not None:
            input_["transformer"] = transformer
        if retry_policy is not None:
            input_["retry_policy"] = retry_policy
        if on_failure_configuration is not None:
            input_["on_failure_configuration"] = on_failure_configuration
        if log_configuration is not None:
            input_["log_configuration"] = log_configuration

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
