"""Generated from Smithy shape ``com.amazonaws.credentialbroker#AWSTesseraDataPlane``."""

import warnings
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_credentialbroker._auth._signers
import capo_credentialbroker._auth._sigv4
from capo_credentialbroker._auth._identity import Credentials
from capo_credentialbroker._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_credentialbroker._auth._zapros_handler import AuthMiddleware
from capo_credentialbroker._resources.aws_tessera_data_plane.credential_provider_pool import (
    AsyncCredentialProviderPool,
)
from capo_credentialbroker._services._aws_config import aaws_config
from capo_credentialbroker._services._pipeline import (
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
    import capo_credentialbroker.types.audiences
    import capo_credentialbroker.types.complete_o_auth_session_binding_request
    import capo_credentialbroker.types.complete_o_auth_session_binding_response
    import capo_credentialbroker.types.credential_provider_arn
    import capo_credentialbroker.types.custom_parameters
    import capo_credentialbroker.types.custom_state
    import capo_credentialbroker.types.get_api_key_request
    import capo_credentialbroker.types.get_api_key_response
    import capo_credentialbroker.types.get_o_auth_token_request
    import capo_credentialbroker.types.get_o_auth_token_response
    import capo_credentialbroker.types.grant_type
    import capo_credentialbroker.types.resources
    import capo_credentialbroker.types.scopes
    import capo_credentialbroker.types.session_binding_url
    import capo_credentialbroker.types.session_uri
    import capo_credentialbroker.types.start_o_auth_session_request
    import capo_credentialbroker.types.start_o_auth_session_response


class AsyncCredentialBrokerClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCredentialBrokerClient:
    """A client for the ``CredentialBroker`` service.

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
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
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
        self._config = AsyncCredentialBrokerClientConfig(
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

        # resources
        self.credential_provider_pool = AsyncCredentialProviderPool(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncCredentialBrokerClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCredentialBrokerClientConfig = config_overrides or {}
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
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def complete_o_auth_session_binding(
        self,
        *,
        session_uri: "capo_credentialbroker.types.session_uri.SessionUri",
        config_overrides: Optional[AsyncCredentialBrokerClientConfig] = None,
    ) -> "capo_credentialbroker.types.complete_o_auth_session_binding_response.CompleteOAuthSessionBindingResponse":
        """<p>Completes a consent session. Call this from the handler at your session-binding URL, over a session carrying the same end-user identity that started the flow. On a match the broker obtains the token and holds it for later retrieval. On a mismatch it fails with AccessDeniedException and reason SESSION_BINDING_IDENTITY_MISMATCH, and no token is kept.</p>

        Args:
            session_uri (str): <p>The session handle from StartOAuthSession.</p>

        Raises:
            capo_credentialbroker.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker.errors.service_unavailable_exception.ServiceUnavailableException: <p>A downstream dependency the broker relies on is temporarily unavailable, notably the customer's external IdP token/discovery endpoint (upstream 5xx, <code>server_error</code>, or <code>temporarily_unavailable</code>). Retryable: the same request may succeed later.</p>
            capo_credentialbroker.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker.types.complete_o_auth_session_binding_request.CompleteOAuthSessionBindingRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker.types.complete_o_auth_session_binding_response.CompleteOAuthSessionBindingResponse"
        ]:
            import capo_credentialbroker._operations.aws_tessera_data_plane.complete_o_auth_session_binding

            (
                output,
                http_response,
            ) = await capo_credentialbroker._operations.aws_tessera_data_plane.complete_o_auth_session_binding.async_complete_o_auth_session_binding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CompleteOAuthSessionBinding")
        )
        input_: capo_credentialbroker.types.complete_o_auth_session_binding_request.CompleteOAuthSessionBindingRequest = {
            "session_uri": session_uri
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_api_key(
        self,
        *,
        credential_provider_arn: "capo_credentialbroker.types.credential_provider_arn.CredentialProviderArn",
        config_overrides: Optional[AsyncCredentialBrokerClientConfig] = None,
    ) -> "capo_credentialbroker.types.get_api_key_response.GetApiKeyResponse":
        """<p>Retrieves the API key held by an API key credential provider. The broker reads the key from the AWS Secrets Manager secret the provider was configured with and returns it, so your workload does not need its own access to that secret.</p>

        Args:
            credential_provider_arn (str): <p>Amazon Resource Name of the credential provider to obtain the key from. The provider must be an API key provider and must be READY.</p>

        Raises:
            capo_credentialbroker.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker.types.get_api_key_request.GetApiKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker.types.get_api_key_response.GetApiKeyResponse"
        ]:
            import capo_credentialbroker._operations.aws_tessera_data_plane.get_api_key

            (
                output,
                http_response,
            ) = await capo_credentialbroker._operations.aws_tessera_data_plane.get_api_key.async_get_api_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_credentialbroker.types.get_api_key_response.GetApiKeyResponse",
        ) -> dict[str, Any]:
            import capo_credentialbroker.types.get_api_key_response

            return capo_credentialbroker.types.get_api_key_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetApiKey", redact_output=_redact_output),
        )
        input_: capo_credentialbroker.types.get_api_key_request.GetApiKeyRequest = {
            "credential_provider_arn": credential_provider_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_o_auth_token(
        self,
        *,
        credential_provider_arn: "capo_credentialbroker.types.credential_provider_arn.CredentialProviderArn",
        grant_type: "capo_credentialbroker.types.grant_type.GrantType",
        config_overrides: Optional[AsyncCredentialBrokerClientConfig] = None,
        scopes: Optional["capo_credentialbroker.types.scopes.Scopes"] = None,
        resources: Optional["capo_credentialbroker.types.resources.Resources"] = None,
        audiences: Optional["capo_credentialbroker.types.audiences.Audiences"] = None,
        custom_parameters: Optional[
            "capo_credentialbroker.types.custom_parameters.CustomParameters"
        ] = None,
        force_authentication: Optional[bool] = None,
        session_uri: Optional[
            "capo_credentialbroker.types.session_uri.SessionUri"
        ] = None,
    ) -> "capo_credentialbroker.types.get_o_auth_token_response.GetOAuthTokenResponse":
        """<p>Retrieves an OAuth access token from a credential provider. The broker authenticates to the provider's authorization server with the client credentials configured on the provider, obtains a token, and returns it — so your workload never handles the provider's client secret.</p> <p>The broker caches the access token it obtains until that token expires, or for up to one hour when the token's own lifetime is longer than an hour. A call made while a cached token is still valid returns that token instead of requesting a new one; set <code>forceAuthentication</code> to bypass the cache and force a fresh request to the authorization server.</p> <p>The grant type you name must be one the provider allows. CLIENT_CREDENTIALS returns a token representing the workload itself; TOKEN_EXCHANGE returns a token that preserves the identity of the caller the workload is acting for; AUTHORIZATION_CODE returns a token representing an end user who granted consent, and requires a consent session that user has already completed, named in <code>sessionUri</code>; JWT_AUTHORIZATION_GRANT presents a signed JWT as the grant, so no client secret is sent on the token request. Of the supported vendors, only Microsoft Entra ID accepts this grant today: Entra implements on-behalf-of delegation with the RFC 7523 JWT bearer grant (<code>urn:ietf:params:oauth:grant-type:jwt-bearer</code>), where other authorization servers use RFC 8693 token exchange.</p>

        Args:
            credential_provider_arn (str): <p>Amazon Resource Name of the credential provider to obtain the token from. The provider must be an OAuth provider and must be READY.</p>
            grant_type (capo_credentialbroker.types.grant_type.GrantType): <p>How the token is obtained. Must be one of the grant types the provider allows; a grant the provider does not allow is rejected.</p>
            scopes (list[str], optional): <p>The OAuth scopes to request from the authorization server.</p>
            resources (list[str], optional): <p>Resource indicators (RFC 8707) naming the APIs this token is for. Omit unless the authorization server requires them.</p>
            audiences (list[str], optional): <p>Audience values (RFC 8693) naming the intended recipients of this token. Omit unless the authorization server requires them.</p>
            custom_parameters (dict[str, str], optional): <p>Extra parameters to include in the request to the authorization server, for vendor extensions. Added to the standard OAuth parameters; they never override them.</p>
            force_authentication (bool, optional): <p>Request a new token from the authorization server even when the broker already holds a valid one for this provider. Defaults to false, which returns the held token when one is available.</p>
            session_uri (str, optional): <p>Return the token obtained for a consent session that a user has already completed. Supply the handle returned when the session was started.</p>

        Raises:
            capo_credentialbroker.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using <code>serviceCode</code> and <code>quotaCode</code>, then retry.</p>
            capo_credentialbroker.errors.service_unavailable_exception.ServiceUnavailableException: <p>A downstream dependency the broker relies on is temporarily unavailable, notably the customer's external IdP token/discovery endpoint (upstream 5xx, <code>server_error</code>, or <code>temporarily_unavailable</code>). Retryable: the same request may succeed later.</p>
            capo_credentialbroker.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker.types.get_o_auth_token_request.GetOAuthTokenRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker.types.get_o_auth_token_response.GetOAuthTokenResponse"
        ]:
            import capo_credentialbroker._operations.aws_tessera_data_plane.get_o_auth_token

            (
                output,
                http_response,
            ) = await capo_credentialbroker._operations.aws_tessera_data_plane.get_o_auth_token.async_get_o_auth_token(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_credentialbroker.types.get_o_auth_token_request.GetOAuthTokenRequest",
        ) -> dict[str, Any]:
            import capo_credentialbroker.types.get_o_auth_token_request

            return (
                capo_credentialbroker.types.get_o_auth_token_request._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_credentialbroker.types.get_o_auth_token_response.GetOAuthTokenResponse",
        ) -> dict[str, Any]:
            import capo_credentialbroker.types.get_o_auth_token_response

            return (
                capo_credentialbroker.types.get_o_auth_token_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetOAuthToken",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_credentialbroker.types.get_o_auth_token_request.GetOAuthTokenRequest = {
            "credential_provider_arn": credential_provider_arn,
            "grant_type": grant_type,
        }
        if scopes is not None:
            input_["scopes"] = scopes
        if resources is not None:
            input_["resources"] = resources
        if audiences is not None:
            input_["audiences"] = audiences
        if custom_parameters is not None:
            input_["custom_parameters"] = custom_parameters
        if force_authentication is not None:
            input_["force_authentication"] = force_authentication
        if session_uri is not None:
            input_["session_uri"] = session_uri

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_o_auth_session(
        self,
        *,
        credential_provider_arn: "capo_credentialbroker.types.credential_provider_arn.CredentialProviderArn",
        session_binding_url: "capo_credentialbroker.types.session_binding_url.SessionBindingUrl",
        config_overrides: Optional[AsyncCredentialBrokerClientConfig] = None,
        scopes: Optional["capo_credentialbroker.types.scopes.Scopes"] = None,
        resources: Optional["capo_credentialbroker.types.resources.Resources"] = None,
        audiences: Optional["capo_credentialbroker.types.audiences.Audiences"] = None,
        custom_parameters: Optional[
            "capo_credentialbroker.types.custom_parameters.CustomParameters"
        ] = None,
        custom_state: Optional[
            "capo_credentialbroker.types.custom_state.CustomState"
        ] = None,
    ) -> "capo_credentialbroker.types.start_o_auth_session_response.StartOAuthSessionResponse":
        """<p>Starts a consent session so an end user can authorize the broker to obtain tokens on their behalf. Returns a URL to send the user's browser to, and a handle identifying the session.</p> <p>Call this when GetOAuthToken returns no token for a provider that requires user consent. When a valid token is already available, this returns it directly and no consent is needed.</p> <p>The operation is not idempotent and takes no idempotency token: it is an OAuth consent-flow step rather than durable resource creation. A replayed session is rejected by <code>CompleteOAuthSessionBinding</code> with <code>SESSION_STATE_CONFLICT</code>.</p>

        Args:
            credential_provider_arn (str): <p>Amazon Resource Name of the credential provider the user is granting consent for.</p>
            scopes (list[str], optional): <p>The OAuth scopes to request from the authorization server.</p>
            session_binding_url (str): <p>The URL the end user's browser is returned to once they have responded to the consent prompt. Must match one of the session-binding URLs allowed on the provider.</p>
            resources (list[str], optional): <p>Resource indicators (RFC 8707) naming the APIs this token is for. Omit unless the authorization server requires them.</p>
            audiences (list[str], optional): <p>Audience values (RFC 8693) naming the intended recipients of this token. Omit unless the authorization server requires them.</p>
            custom_parameters (dict[str, str], optional): <p>Extra parameters to include in the request to the authorization server, for vendor extensions. Added to the standard OAuth parameters; they never override them.</p>
            custom_state (str, optional): <p>An opaque string of your own that is sent back to your session-binding URL unchanged. Use it to tie the response to the request you issued, so your handler can reject a response it did not initiate.</p>

        Raises:
            capo_credentialbroker.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker.errors.service_unavailable_exception.ServiceUnavailableException: <p>A downstream dependency the broker relies on is temporarily unavailable, notably the customer's external IdP token/discovery endpoint (upstream 5xx, <code>server_error</code>, or <code>temporarily_unavailable</code>). Retryable: the same request may succeed later.</p>
            capo_credentialbroker.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker.types.start_o_auth_session_request.StartOAuthSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker.types.start_o_auth_session_response.StartOAuthSessionResponse"
        ]:
            import capo_credentialbroker._operations.aws_tessera_data_plane.start_o_auth_session

            (
                output,
                http_response,
            ) = await capo_credentialbroker._operations.aws_tessera_data_plane.start_o_auth_session.async_start_o_auth_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_credentialbroker.types.start_o_auth_session_request.StartOAuthSessionRequest",
        ) -> dict[str, Any]:
            import capo_credentialbroker.types.start_o_auth_session_request

            return capo_credentialbroker.types.start_o_auth_session_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_credentialbroker.types.start_o_auth_session_response.StartOAuthSessionResponse",
        ) -> dict[str, Any]:
            import capo_credentialbroker.types.start_o_auth_session_response

            return capo_credentialbroker.types.start_o_auth_session_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "StartOAuthSession",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_credentialbroker.types.start_o_auth_session_request.StartOAuthSessionRequest = {
            "credential_provider_arn": credential_provider_arn,
            "session_binding_url": session_binding_url,
        }
        if scopes is not None:
            input_["scopes"] = scopes
        if resources is not None:
            input_["resources"] = resources
        if audiences is not None:
            input_["audiences"] = audiences
        if custom_parameters is not None:
            input_["custom_parameters"] = custom_parameters
        if custom_state is not None:
            input_["custom_state"] = custom_state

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
