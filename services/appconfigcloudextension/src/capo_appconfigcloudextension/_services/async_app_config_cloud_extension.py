"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#AppConfig``."""

import warnings
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_appconfigcloudextension._auth._signers
import capo_appconfigcloudextension._auth._sigv4
from capo_appconfigcloudextension._auth._identity import Credentials
from capo_appconfigcloudextension._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_appconfigcloudextension._auth._zapros_handler import AuthMiddleware
from capo_appconfigcloudextension._services._aws_config import aaws_config
from capo_appconfigcloudextension._services._pipeline import (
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
    import capo_appconfigcloudextension.types.configuration_identifier
    import capo_appconfigcloudextension.types.flag_key
    import capo_appconfigcloudextension.types.get_configuration_request
    import capo_appconfigcloudextension.types.get_configuration_response
    import capo_appconfigcloudextension.types.get_flag_request
    import capo_appconfigcloudextension.types.get_flag_response
    import capo_appconfigcloudextension.types.identifier
    import capo_appconfigcloudextension.types.request_context


class AsyncAppConfigCloudExtensionClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAppConfigCloudExtensionClient:
    """A client for the ``AppConfigCloudExtension`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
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
        self._config = AsyncAppConfigCloudExtensionClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAppConfigCloudExtensionClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAppConfigCloudExtensionClientConfig = config_overrides or {}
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
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def get_configuration(
        self,
        application: "capo_appconfigcloudextension.types.identifier.Identifier",
        environment: "capo_appconfigcloudextension.types.identifier.Identifier",
        *,
        configuration: "capo_appconfigcloudextension.types.configuration_identifier.ConfigurationIdentifier",
        config_overrides: Optional[AsyncAppConfigCloudExtensionClientConfig] = None,
    ) -> "capo_appconfigcloudextension.types.get_configuration_response.GetConfigurationResponse":
        """Returns the latest deployed configuration for an application, environment, and configuration profile, served from the Extension's local cache. The Extension keeps the cache current by polling AWS AppConfig in the background, so repeated calls don't call AWS AppConfig.

        Args:
            application (str): The name or ID of the AWS AppConfig application.
            environment (str): The name or ID of the AWS AppConfig environment the configuration is deployed to.
            configuration (str): The name or ID of the AWS AppConfig configuration profile.

        Raises:
            capo_appconfigcloudextension.errors.access_denied_exception.AccessDeniedException: Access was denied. The reason says whether AWS Cloud Extensions couldn't authenticate the caller, or a service the Extension calls denied it.
            capo_appconfigcloudextension.errors.bad_gateway_exception.BadGatewayException: No usable answer came back: from the service AWS Cloud Extensions retrieves its profile from, from the Extension, or from a service the Extension calls. The reason says what to do, such as fixing the profile or role, checking the Extension's settings, or using an earlier version of the Extension.
            capo_appconfigcloudextension.errors.internal_server_exception.InternalServerException: An unexpected internal error occurred. Retry the request.
            capo_appconfigcloudextension.errors.loop_detected_exception.LoopDetectedException: The request is part of a chain of calls that loops back through AWS Cloud Extensions.
            capo_appconfigcloudextension.errors.request_entity_too_large_exception.RequestEntityTooLargeException: The request body is larger than AWS Cloud Extensions accepts.
            capo_appconfigcloudextension.errors.service_unavailable_exception.ServiceUnavailableException: AWS Cloud Extensions can't serve the request now. Retry it.
            capo_appconfigcloudextension.errors.throttling_exception.ThrottlingException: The call was throttled. Retry after the time Retry-After gives, when it is set. The reason says what throttled it.
            capo_appconfigcloudextension.errors.upgrade_required_exception.UpgradeRequiredException: The Extension needs a newer version of AWS Cloud Extensions. Upgrade it, or use an earlier version of the Extension.
            capo_appconfigcloudextension.errors.validation_exception.ValidationException: The request does not fit the operation's model. The message describes every failure and may change; read reason and errors to act on them.
            capo_appconfigcloudextension.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appconfigcloudextension.types.get_configuration_request.GetConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_appconfigcloudextension.types.get_configuration_response.GetConfigurationResponse"
        ]:
            import capo_appconfigcloudextension._operations.app_config.get_configuration

            (
                output,
                http_response,
            ) = await capo_appconfigcloudextension._operations.app_config.get_configuration.async_get_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConfiguration")
        )
        input_: capo_appconfigcloudextension.types.get_configuration_request.GetConfigurationRequest = {
            "application": application,
            "environment": environment,
            "configuration": configuration,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_flag(
        self,
        application: "capo_appconfigcloudextension.types.identifier.Identifier",
        environment: "capo_appconfigcloudextension.types.identifier.Identifier",
        *,
        configuration: "capo_appconfigcloudextension.types.configuration_identifier.ConfigurationIdentifier",
        flag: "capo_appconfigcloudextension.types.flag_key.FlagKey",
        config_overrides: Optional[AsyncAppConfigCloudExtensionClientConfig] = None,
        context: Optional[
            "capo_appconfigcloudextension.types.request_context.RequestContext"
        ] = None,
    ) -> "capo_appconfigcloudextension.types.get_flag_response.GetFlagResponse":
        """Returns one flag of a feature flag configuration profile from the Extension's local cache. For a profile with variants, the flag's rules are evaluated locally against the request context.

        Args:
            application (str): The name or ID of the AWS AppConfig application.
            environment (str): The name or ID of the AWS AppConfig environment the configuration is deployed to.
            configuration (str): The name or ID of the feature flag configuration profile.
            flag (str): The key of the flag to return.
            context (dict[str, str], optional): The request context that the flag's variant rules are evaluated against.

        Raises:
            capo_appconfigcloudextension.errors.access_denied_exception.AccessDeniedException: Access was denied. The reason says whether AWS Cloud Extensions couldn't authenticate the caller, or a service the Extension calls denied it.
            capo_appconfigcloudextension.errors.bad_gateway_exception.BadGatewayException: No usable answer came back: from the service AWS Cloud Extensions retrieves its profile from, from the Extension, or from a service the Extension calls. The reason says what to do, such as fixing the profile or role, checking the Extension's settings, or using an earlier version of the Extension.
            capo_appconfigcloudextension.errors.internal_server_exception.InternalServerException: An unexpected internal error occurred. Retry the request.
            capo_appconfigcloudextension.errors.loop_detected_exception.LoopDetectedException: The request is part of a chain of calls that loops back through AWS Cloud Extensions.
            capo_appconfigcloudextension.errors.request_entity_too_large_exception.RequestEntityTooLargeException: The request body is larger than AWS Cloud Extensions accepts.
            capo_appconfigcloudextension.errors.service_unavailable_exception.ServiceUnavailableException: AWS Cloud Extensions can't serve the request now. Retry it.
            capo_appconfigcloudextension.errors.throttling_exception.ThrottlingException: The call was throttled. Retry after the time Retry-After gives, when it is set. The reason says what throttled it.
            capo_appconfigcloudextension.errors.upgrade_required_exception.UpgradeRequiredException: The Extension needs a newer version of AWS Cloud Extensions. Upgrade it, or use an earlier version of the Extension.
            capo_appconfigcloudextension.errors.validation_exception.ValidationException: The request does not fit the operation's model. The message describes every failure and may change; read reason and errors to act on them.
            capo_appconfigcloudextension.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appconfigcloudextension.types.get_flag_request.GetFlagRequest]",
        ) -> AsyncOperationResponse[
            "capo_appconfigcloudextension.types.get_flag_response.GetFlagResponse"
        ]:
            import capo_appconfigcloudextension._operations.app_config.get_flag

            (
                output,
                http_response,
            ) = await capo_appconfigcloudextension._operations.app_config.get_flag.async_get_flag(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFlag")
        )
        input_: capo_appconfigcloudextension.types.get_flag_request.GetFlagRequest = {
            "application": application,
            "environment": environment,
            "configuration": configuration,
            "flag": flag,
        }
        if context is not None:
            input_["context"] = context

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
