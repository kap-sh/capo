"""Generated from Smithy shape ``com.amazonaws.signin#Signin``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_signin._auth._signers
import capo_signin._auth._sigv4
from capo_signin._auth._identity import Credentials
from capo_signin._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_signin._auth._zapros_handler import AuthMiddleware
from capo_signin._pagination import resolve_path as _resolve_path
from capo_signin._services._aws_config import aaws_config
from capo_signin._services._pipeline import (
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
    import capo_signin.types.assertion
    import capo_signin.types.batch_revoke_sessions_input
    import capo_signin.types.batch_revoke_sessions_output
    import capo_signin.types.client_credentials_grant_type
    import capo_signin.types.client_token
    import capo_signin.types.console_permission_max_results
    import capo_signin.types.create_bearer_token_request
    import capo_signin.types.create_bearer_token_response
    import capo_signin.types.create_o_auth2_token_request
    import capo_signin.types.create_o_auth2_token_request_body
    import capo_signin.types.create_o_auth2_token_response
    import capo_signin.types.create_o_auth2_token_with_iam_request
    import capo_signin.types.create_o_auth2_token_with_iam_response
    import capo_signin.types.create_o_auth2_token_with_token_exchange_request
    import capo_signin.types.create_o_auth2_token_with_token_exchange_response
    import capo_signin.types.delete_console_authorization_configuration_input
    import capo_signin.types.delete_console_authorization_configuration_output
    import capo_signin.types.delete_resource_permission_statement_input
    import capo_signin.types.delete_resource_permission_statement_output
    import capo_signin.types.excluded_principal
    import capo_signin.types.get_console_authorization_configuration_input
    import capo_signin.types.get_console_authorization_configuration_output
    import capo_signin.types.get_resource_policy_input
    import capo_signin.types.get_resource_policy_output
    import capo_signin.types.get_session_input
    import capo_signin.types.get_session_output
    import capo_signin.types.introspect_o_auth2_token_with_iam_request
    import capo_signin.types.introspect_o_auth2_token_with_iam_response
    import capo_signin.types.introspection_token
    import capo_signin.types.jwt_bearer_client_id
    import capo_signin.types.list_resource_permission_statements_input
    import capo_signin.types.list_resource_permission_statements_output
    import capo_signin.types.list_sessions_input
    import capo_signin.types.list_sessions_output
    import capo_signin.types.next_token
    import capo_signin.types.permission_statement_summary
    import capo_signin.types.principal_arn_filter
    import capo_signin.types.put_console_authorization_configuration_input
    import capo_signin.types.put_console_authorization_configuration_output
    import capo_signin.types.put_resource_permission_statement_input
    import capo_signin.types.put_resource_permission_statement_output
    import capo_signin.types.requested_region
    import capo_signin.types.resource
    import capo_signin.types.revocation_reason
    import capo_signin.types.revocation_token
    import capo_signin.types.revoke_o_auth2_token_with_iam_request
    import capo_signin.types.revoke_o_auth2_token_with_iam_response
    import capo_signin.types.scope
    import capo_signin.types.session
    import capo_signin.types.session_arn
    import capo_signin.types.session_arn_list
    import capo_signin.types.session_status
    import capo_signin.types.sessions_max_results
    import capo_signin.types.source_ip
    import capo_signin.types.source_vpc
    import capo_signin.types.source_vpce
    import capo_signin.types.statement_id
    import capo_signin.types.subject_token
    import capo_signin.types.subject_token_type
    import capo_signin.types.target_id
    import capo_signin.types.token_duration
    import capo_signin.types.token_exchange_grant_type
    import capo_signin.types.token_type_hint
    import capo_signin.types.vpc_source_ip


class AsyncSigninClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncSigninClient:
    """A client for the ``Signin`` service.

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
        self._config = AsyncSigninClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncSigninClientConfig = config_overrides or {}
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

    async def batch_revoke_sessions(
        self,
        *,
        session_arns: "capo_signin.types.session_arn_list.SessionArnList",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        principal_arn: Optional[
            "capo_signin.types.principal_arn_filter.PrincipalArnFilter"
        ] = None,
        reason: Optional["capo_signin.types.revocation_reason.RevocationReason"] = None,
    ) -> "capo_signin.types.batch_revoke_sessions_output.BatchRevokeSessionsOutput":
        """Revokes up to five sign-in sessions. A revoked session can no longer be refreshed. Revoking a session that is already revoked succeeds. Each session must belong to the identity specified by principalArn, or to the caller if principalArn is omitted. Failures for individual sessions are returned in the errors list and do not fail the whole request.

        Args:
            principal_arn (str, optional): The identity that owns the sessions. Omit to use the caller. Specify arn:aws:iam::{account-id}:* to revoke any session in the account.
            session_arns (list[str]): The ARNs of the sessions to revoke
            reason (str, optional): The reason for revoking the sessions

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.resource_not_found_exception.ResourceNotFoundException: Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Revoke one of your own sessions
            Revokes a session owned by the caller and records the reason.

            >>> await client.batch_revoke_sessions(session_arns=['arn:aws:signin:us-east-1:123456789012:session/3b0a6152-ba23-447d-83cf-b3b3cc7b95f7'], reason='Signed out of a lost device')
            Revoke another identity's session as an account administrator
            Uses the account wildcard principal ARN to revoke another IAM identity's session.

            >>> await client.batch_revoke_sessions(principal_arn='arn:aws:iam::123456789012:*', session_arns=['arn:aws:signin:us-east-1:123456789012:session/5dbdd43b-4135-4c59-ad06-5ddbcc2c1d77'], reason='Revoked by account administrator')
            Revoke a batch of sessions with a partial failure
            Revokes the caller's session and reports a session that was not found in the errors list.

            >>> await client.batch_revoke_sessions(session_arns=['arn:aws:signin:us-east-1:123456789012:session/ac148df8-7f37-48eb-b0cf-8987fc4a55a4', 'arn:aws:signin:us-east-1:123456789012:session/36b6ae9d-4fa9-40d9-8eff-eeeb4d15f79d'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.batch_revoke_sessions_input.BatchRevokeSessionsInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.batch_revoke_sessions_output.BatchRevokeSessionsOutput"
        ]:
            import capo_signin._operations.signin.batch_revoke_sessions

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.batch_revoke_sessions.async_batch_revoke_sessions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchRevokeSessions")
        )
        input_: capo_signin.types.batch_revoke_sessions_input.BatchRevokeSessionsInput = {
            "session_arns": session_arns
        }
        if principal_arn is not None:
            input_["principal_arn"] = principal_arn
        if reason is not None:
            input_["reason"] = reason

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_bearer_token(
        self,
        *,
        grant_type: "capo_signin.types.client_credentials_grant_type.ClientCredentialsGrantType",
        resource: "capo_signin.types.resource.Resource",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        duration_seconds: Optional[
            "capo_signin.types.token_duration.TokenDuration"
        ] = None,
    ) -> "capo_signin.types.create_bearer_token_response.CreateBearerTokenResponse":
        """Creates a bearer token that represents your IAM credentials and can be used to access a supported AWS service. By default, the token is valid for 12 hours.

        Args:
            grant_type (str): The grant type. Must be "client_credentials".
            resource (str): The AWS service the bearer token is for. Example: "ecr.amazonaws.com".
            duration_seconds (int, optional): The requested token lifetime in seconds, from 300 (5 minutes) up to the maximum allowed for the service, currently 43200 (12 hours). If omitted, the token is valid for 12 hours.

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.create_bearer_token_request.CreateBearerTokenRequest]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.create_bearer_token_response.CreateBearerTokenResponse"
        ]:
            import capo_signin._operations.signin.create_bearer_token

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.create_bearer_token.async_create_bearer_token(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_signin.types.create_bearer_token_response.CreateBearerTokenResponse",
        ) -> dict[str, Any]:
            import capo_signin.types.create_bearer_token_response

            return capo_signin.types.create_bearer_token_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateBearerToken", redact_output=_redact_output),
        )
        input_: capo_signin.types.create_bearer_token_request.CreateBearerTokenRequest = {
            "grant_type": grant_type,
            "resource": resource,
        }
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_o_auth2_token(
        self,
        *,
        token_input: "capo_signin.types.create_o_auth2_token_request_body.CreateOAuth2TokenRequestBody",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
    ) -> "capo_signin.types.create_o_auth2_token_response.CreateOAuth2TokenResponse":
        """Exchanges an authorization code or refresh token for an OAuth 2.0 access token and refresh token.

        Args:
            token_input (capo_signin.types.create_o_auth2_token_request_body.CreateOAuth2TokenRequestBody): Flattened token operation inputs. The "grant_type" in the request body determines the specific operation.

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.create_o_auth2_token_request.CreateOAuth2TokenRequest]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.create_o_auth2_token_response.CreateOAuth2TokenResponse"
        ]:
            import capo_signin._operations.signin.create_o_auth2_token

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.create_o_auth2_token.async_create_o_auth2_token(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_signin.types.create_o_auth2_token_request.CreateOAuth2TokenRequest",
        ) -> dict[str, Any]:
            import capo_signin.types.create_o_auth2_token_request

            return capo_signin.types.create_o_auth2_token_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_signin.types.create_o_auth2_token_response.CreateOAuth2TokenResponse",
        ) -> dict[str, Any]:
            import capo_signin.types.create_o_auth2_token_response

            return capo_signin.types.create_o_auth2_token_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateOAuth2Token",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_signin.types.create_o_auth2_token_request.CreateOAuth2TokenRequest = {
            "token_input": token_input
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_o_auth2_token_with_iam(
        self,
        *,
        grant_type: "capo_signin.types.client_credentials_grant_type.ClientCredentialsGrantType",
        resource: "capo_signin.types.resource.Resource",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
    ) -> "capo_signin.types.create_o_auth2_token_with_iam_response.CreateOAuth2TokenWithIAMResponse":
        """Exchanges client credentials for an OAuth 2.0 access token scoped to a resource, which you can use to access AWS services from applications.

        Args:
            grant_type (str): The OAuth 2.0 grant type. Must be "client_credentials".
            resource (str): The OAuth resource for which the access token is requested. Example: "aws-mcp.amazonaws.com".

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.create_o_auth2_token_with_iam_request.CreateOAuth2TokenWithIAMRequest]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.create_o_auth2_token_with_iam_response.CreateOAuth2TokenWithIAMResponse"
        ]:
            import capo_signin._operations.signin.create_o_auth2_token_with_iam

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.create_o_auth2_token_with_iam.async_create_o_auth2_token_with_iam(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_signin.types.create_o_auth2_token_with_iam_response.CreateOAuth2TokenWithIAMResponse",
        ) -> dict[str, Any]:
            import capo_signin.types.create_o_auth2_token_with_iam_response

            return capo_signin.types.create_o_auth2_token_with_iam_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateOAuth2TokenWithIAM", redact_output=_redact_output),
        )
        input_: capo_signin.types.create_o_auth2_token_with_iam_request.CreateOAuth2TokenWithIAMRequest = {
            "grant_type": grant_type,
            "resource": resource,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_o_auth2_token_with_token_exchange(
        self,
        *,
        grant_type: "capo_signin.types.token_exchange_grant_type.TokenExchangeGrantType",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        subject_token: Optional["capo_signin.types.subject_token.SubjectToken"] = None,
        subject_token_type: Optional[
            "capo_signin.types.subject_token_type.SubjectTokenType"
        ] = None,
        assertion: Optional["capo_signin.types.assertion.Assertion"] = None,
        client_id: Optional[
            "capo_signin.types.jwt_bearer_client_id.JwtBearerClientId"
        ] = None,
        resource: Optional["capo_signin.types.resource.Resource"] = None,
        scope: Optional["capo_signin.types.scope.Scope"] = None,
    ) -> "capo_signin.types.create_o_auth2_token_with_token_exchange_response.CreateOAuth2TokenWithTokenExchangeResponse":
        """Exchanges a supported token for an OAuth 2.0 access token scoped to a resource, which you can use to access AWS services from applications.

        Args:
            grant_type (str): The OAuth 2.0 grant type. Currently supports "urn:ietf:params:oauth:grant-type:token-exchange" and "urn:ietf:params:oauth:grant-type:jwt-bearer".
            subject_token (str, optional): The subject token that represents the identity of the party on whose behalf the request is made. Required when "grant_type=urn:ietf:params:oauth:grant-type:token-exchange".
            subject_token_type (str, optional): The token type of the subject token. Currently only supports "urn:ietf:params:oauth:token-type:jwt". Required when "grant_type=urn:ietf:params:oauth:grant-type:token-exchange".
            assertion (str, optional): The JWT authorization grant, as defined in RFC 7523. Required when "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer".
            client_id (str, optional): The OAuth 2.0 client identifier. If provided with "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer", must match the assertion's "client_id" claim.
            resource (str, optional): The OAuth resource for which the access token is requested: - "grant_type=urn:ietf:params:oauth:grant-type:token-exchange": Required. Must be a service principal. Example: "glue.amazonaws.com". - "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer": Required when the assertion has no "resource" claim, otherwise must match it. Must be a URI. Example: "https://aws-mcp.us-east-1.api.aws/mcp".
            scope (str, optional): The IAM managed policy Amazon Resource Names (ARNs) to apply as session policies that further scope down the permissions of the issued access token, provided as a space-delimited list. Example: "arn:aws:iam::444455556666:policy/MyPolicy". If provided with "grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer", must match the assertion's "scope" claim.

        Raises:
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.invalid_grant_exception.InvalidGrantException: The request failed because the provided grant is invalid or expired.
            capo_signin.errors.invalid_scope_exception.InvalidScopeException: The request failed because the requested scope is invalid or exceeds the scope that can be granted.
            capo_signin.errors.service_unavailable_exception.ServiceUnavailableException: The request failed because a dependency is temporarily unavailable. You can retry the request.
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.create_o_auth2_token_with_token_exchange_request.CreateOAuth2TokenWithTokenExchangeRequest]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.create_o_auth2_token_with_token_exchange_response.CreateOAuth2TokenWithTokenExchangeResponse"
        ]:
            import capo_signin._operations.signin.create_o_auth2_token_with_token_exchange

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.create_o_auth2_token_with_token_exchange.async_create_o_auth2_token_with_token_exchange(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_signin.types.create_o_auth2_token_with_token_exchange_request.CreateOAuth2TokenWithTokenExchangeRequest",
        ) -> dict[str, Any]:
            import capo_signin.types.create_o_auth2_token_with_token_exchange_request

            return capo_signin.types.create_o_auth2_token_with_token_exchange_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_signin.types.create_o_auth2_token_with_token_exchange_response.CreateOAuth2TokenWithTokenExchangeResponse",
        ) -> dict[str, Any]:
            import capo_signin.types.create_o_auth2_token_with_token_exchange_response

            return capo_signin.types.create_o_auth2_token_with_token_exchange_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateOAuth2TokenWithTokenExchange",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_signin.types.create_o_auth2_token_with_token_exchange_request.CreateOAuth2TokenWithTokenExchangeRequest = {
            "grant_type": grant_type
        }
        if subject_token is not None:
            input_["subject_token"] = subject_token
        if subject_token_type is not None:
            input_["subject_token_type"] = subject_token_type
        if assertion is not None:
            input_["assertion"] = assertion
        if client_id is not None:
            input_["client_id"] = client_id
        if resource is not None:
            input_["resource"] = resource
        if scope is not None:
            input_["scope"] = scope

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_console_authorization_configuration(
        self,
        *,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        target_id: Optional["capo_signin.types.target_id.TargetId"] = None,
    ) -> "capo_signin.types.delete_console_authorization_configuration_output.DeleteConsoleAuthorizationConfigurationOutput":
        """Delete console authorization configuration with automatic scope detection

        Args:
            target_id (str, optional): Target account identifier

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.resource_not_found_exception.ResourceNotFoundException: Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.delete_console_authorization_configuration_input.DeleteConsoleAuthorizationConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.delete_console_authorization_configuration_output.DeleteConsoleAuthorizationConfigurationOutput"
        ]:
            import capo_signin._operations.signin.delete_console_authorization_configuration

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.delete_console_authorization_configuration.async_delete_console_authorization_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteConsoleAuthorizationConfiguration"),
        )
        input_: capo_signin.types.delete_console_authorization_configuration_input.DeleteConsoleAuthorizationConfigurationInput = {}
        if target_id is not None:
            input_["target_id"] = target_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_permission_statement(
        self,
        *,
        statement_id: "capo_signin.types.statement_id.StatementId",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        client_token: Optional["capo_signin.types.client_token.ClientToken"] = None,
    ) -> "capo_signin.types.delete_resource_permission_statement_output.DeleteResourcePermissionStatementOutput":
        """Remove a permission statement from the account's SignIn resource-based policy

        Args:
            statement_id (str): Unique identifier of the permission statement to delete
            client_token (str, optional): Idempotency token for the request

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.resource_not_found_exception.ResourceNotFoundException: Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.delete_resource_permission_statement_input.DeleteResourcePermissionStatementInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.delete_resource_permission_statement_output.DeleteResourcePermissionStatementOutput"
        ]:
            import capo_signin._operations.signin.delete_resource_permission_statement

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.delete_resource_permission_statement.async_delete_resource_permission_statement(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourcePermissionStatement")
        )
        input_: capo_signin.types.delete_resource_permission_statement_input.DeleteResourcePermissionStatementInput = {
            "statement_id": statement_id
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

    async def get_console_authorization_configuration(
        self,
        *,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        target_id: Optional["capo_signin.types.target_id.TargetId"] = None,
    ) -> "capo_signin.types.get_console_authorization_configuration_output.GetConsoleAuthorizationConfigurationOutput":
        """Get console authorization configuration with automatic scope detection

        Args:
            target_id (str, optional): Target account identifier

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.resource_not_found_exception.ResourceNotFoundException: Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.get_console_authorization_configuration_input.GetConsoleAuthorizationConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.get_console_authorization_configuration_output.GetConsoleAuthorizationConfigurationOutput"
        ]:
            import capo_signin._operations.signin.get_console_authorization_configuration

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.get_console_authorization_configuration.async_get_console_authorization_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConsoleAuthorizationConfiguration")
        )
        input_: capo_signin.types.get_console_authorization_configuration_input.GetConsoleAuthorizationConfigurationInput = {}
        if target_id is not None:
            input_["target_id"] = target_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_policy(
        self, *, config_overrides: Optional[AsyncSigninClientConfig] = None
    ) -> "capo_signin.types.get_resource_policy_output.GetResourcePolicyOutput":
        """Retrieve the account's consolidated SignIn resource-based policy

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.resource_not_found_exception.ResourceNotFoundException: Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.get_resource_policy_input.GetResourcePolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.get_resource_policy_output.GetResourcePolicyOutput"
        ]:
            import capo_signin._operations.signin.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourcePolicy")
        )
        input_: capo_signin.types.get_resource_policy_input.GetResourcePolicyInput = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_session(
        self,
        *,
        session_arn: "capo_signin.types.session_arn.SessionArn",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        principal_arn: Optional[
            "capo_signin.types.principal_arn_filter.PrincipalArnFilter"
        ] = None,
    ) -> "capo_signin.types.get_session_output.GetSessionOutput":
        """Returns the details of a single sign-in session. The session must belong to the identity specified by principalArn, or to the caller if principalArn is omitted. A session that belongs to a different identity or account is reported as not found.

        Args:
            session_arn (str): The ARN of the session to retrieve
            principal_arn (str, optional): The identity that owns the session. Omit to use the caller. Specify arn:aws:iam::{account-id}:* to retrieve any session in the account.

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.resource_not_found_exception.ResourceNotFoundException: Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get one of your own sessions
            Returns a session owned by the caller when principalArn is omitted.

            >>> await client.get_session(session_arn='arn:aws:signin:us-east-1:123456789012:session/3b0a6152-ba23-447d-83cf-b3b3cc7b95f7')
            Get another identity's session as an account administrator
            Uses the account wildcard principal ARN to get a session owned by another IAM identity.

            >>> await client.get_session(principal_arn='arn:aws:iam::123456789012:*', session_arn='arn:aws:signin:us-east-1:123456789012:session/5dbdd43b-4135-4c59-ad06-5ddbcc2c1d77')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.get_session_input.GetSessionInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.get_session_output.GetSessionOutput"
        ]:
            import capo_signin._operations.signin.get_session

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.get_session.async_get_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSession")
        )
        input_: capo_signin.types.get_session_input.GetSessionInput = {
            "session_arn": session_arn
        }
        if principal_arn is not None:
            input_["principal_arn"] = principal_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def introspect_o_auth2_token_with_iam(
        self,
        *,
        token: "capo_signin.types.introspection_token.IntrospectionToken",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        token_type_hint: Optional[
            "capo_signin.types.token_type_hint.TokenTypeHint"
        ] = None,
    ) -> "capo_signin.types.introspect_o_auth2_token_with_iam_response.IntrospectOAuth2TokenWithIAMResponse":
        """Inspects the metadata and active state of an OAuth 2.0 access token or refresh token. Implements RFC 7662 OAuth 2.0 Token Introspection over a SigV4-authenticated endpoint. Returns the claims associated with a token issued by AWS Sign-In.

        Args:
            token (str): The access token or refresh token issued by AWS Sign-In.
            token_type_hint (str, optional): An optional hint about the type of the token submitted for introspection, as defined in RFC 7662 §2.1. The server checks both token types regardless of the hint. Allowed values: "access_token", "refresh_token".

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.introspect_o_auth2_token_with_iam_request.IntrospectOAuth2TokenWithIAMRequest]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.introspect_o_auth2_token_with_iam_response.IntrospectOAuth2TokenWithIAMResponse"
        ]:
            import capo_signin._operations.signin.introspect_o_auth2_token_with_iam

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.introspect_o_auth2_token_with_iam.async_introspect_o_auth2_token_with_iam(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_signin.types.introspect_o_auth2_token_with_iam_request.IntrospectOAuth2TokenWithIAMRequest",
        ) -> dict[str, Any]:
            import capo_signin.types.introspect_o_auth2_token_with_iam_request

            return capo_signin.types.introspect_o_auth2_token_with_iam_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "IntrospectOAuth2TokenWithIAM", redact_input=_redact_input
            ),
        )
        input_: capo_signin.types.introspect_o_auth2_token_with_iam_request.IntrospectOAuth2TokenWithIAMRequest = {
            "token": token
        }
        if token_type_hint is not None:
            input_["token_type_hint"] = token_type_hint

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_resource_permission_statements(
        self,
        *,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        max_results: Optional[
            "capo_signin.types.console_permission_max_results.ConsolePermissionMaxResults"
        ] = None,
        next_token: Optional["capo_signin.types.next_token.NextToken"] = None,
    ) -> "capo_signin.types.list_resource_permission_statements_output.ListResourcePermissionStatementsOutput":
        """Retrieve all permission statements in the account's SignIn resource-based policy

        Args:
            max_results (int, optional): Maximum number of results to return
            next_token (str, optional): Token for pagination

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.resource_not_found_exception.ResourceNotFoundException: Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.list_resource_permission_statements_input.ListResourcePermissionStatementsInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.list_resource_permission_statements_output.ListResourcePermissionStatementsOutput"
        ]:
            import capo_signin._operations.signin.list_resource_permission_statements

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.list_resource_permission_statements.async_list_resource_permission_statements(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResourcePermissionStatements")
        )
        input_: capo_signin.types.list_resource_permission_statements_input.ListResourcePermissionStatementsInput = {}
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

    async def iter_list_resource_permission_statements(
        self,
        *,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        max_results: Optional[
            "capo_signin.types.console_permission_max_results.ConsolePermissionMaxResults"
        ] = None,
        next_token: Optional["capo_signin.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_signin.types.permission_statement_summary.PermissionStatementSummary]":
        _token = next_token
        while True:
            _response = await self.list_resource_permission_statements(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("permission_statements",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_sessions(
        self,
        *,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        principal_arn: Optional[
            "capo_signin.types.principal_arn_filter.PrincipalArnFilter"
        ] = None,
        max_results: Optional[
            "capo_signin.types.sessions_max_results.SessionsMaxResults"
        ] = None,
        next_token: Optional["capo_signin.types.next_token.NextToken"] = None,
        status: Optional["capo_signin.types.session_status.SessionStatus"] = None,
        client_id: Optional[str] = None,
        issued_after: Optional[int] = None,
        issued_before: Optional[int] = None,
    ) -> "capo_signin.types.list_sessions_output.ListSessionsOutput":
        """Lists sign-in sessions for an IAM identity in your account. If you omit principalArn, the operation lists the caller's own sessions. Specify a user or role ARN to list that identity's sessions, or specify arn:aws:iam::{account-id}:* to list all sessions in the account. Filters are combined with a logical AND.

        Args:
            principal_arn (str, optional): The identity whose sessions to list. Omit to list the caller's own sessions. Specify arn:aws:iam::{account-id}:* to list all sessions in the account.
            max_results (int, optional): Maximum number of results to return
            next_token (str, optional): Token for pagination
            status (capo_signin.types.session_status.SessionStatus, optional): Returns only sessions with this status
            client_id (str, optional): Returns only sessions created by this OAuth client
            issued_after (int, optional): Returns only sessions created at or after this time, in Unix epoch seconds
            issued_before (int, optional): Returns only sessions created before this time, in Unix epoch seconds

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List your own sessions
            Lists the caller's sessions when principalArn is omitted.

            >>> await client.list_sessions()
            List active sessions one page at a time
            Returns one active session and a token to request the next page.

            >>> await client.list_sessions(max_results=1, status='ACTIVE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.list_sessions_input.ListSessionsInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.list_sessions_output.ListSessionsOutput"
        ]:
            import capo_signin._operations.signin.list_sessions

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.list_sessions.async_list_sessions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSessions")
        )
        input_: capo_signin.types.list_sessions_input.ListSessionsInput = {}
        if principal_arn is not None:
            input_["principal_arn"] = principal_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if status is not None:
            input_["status"] = status
        if client_id is not None:
            input_["client_id"] = client_id
        if issued_after is not None:
            input_["issued_after"] = issued_after
        if issued_before is not None:
            input_["issued_before"] = issued_before

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_sessions(
        self,
        *,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        principal_arn: Optional[
            "capo_signin.types.principal_arn_filter.PrincipalArnFilter"
        ] = None,
        max_results: Optional[
            "capo_signin.types.sessions_max_results.SessionsMaxResults"
        ] = None,
        next_token: Optional["capo_signin.types.next_token.NextToken"] = None,
        status: Optional["capo_signin.types.session_status.SessionStatus"] = None,
        client_id: Optional[str] = None,
        issued_after: Optional[int] = None,
        issued_before: Optional[int] = None,
    ) -> "AsyncIterator[capo_signin.types.session.Session]":
        _token = next_token
        while True:
            _response = await self.list_sessions(
                config_overrides=config_overrides,
                principal_arn=principal_arn,
                max_results=max_results,
                next_token=_token,
                status=status,
                client_id=client_id,
                issued_after=issued_after,
                issued_before=issued_before,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_console_authorization_configuration(
        self,
        *,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        target_id: Optional["capo_signin.types.target_id.TargetId"] = None,
    ) -> "capo_signin.types.put_console_authorization_configuration_output.PutConsoleAuthorizationConfigurationOutput":
        """Enable console authorization configuration with automatic scope detection

        Args:
            target_id (str, optional): Target account identifier

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.conflict_exception.ConflictException: Error thrown when request conflicts with current state HTTP Status Code: 409 Conflict Used when the request conflicts with the current state of the resource
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.resource_not_found_exception.ResourceNotFoundException: Error thrown when requested resource is not found HTTP Status Code: 404 Not Found Used when the specified resource does not exist
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.put_console_authorization_configuration_input.PutConsoleAuthorizationConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.put_console_authorization_configuration_output.PutConsoleAuthorizationConfigurationOutput"
        ]:
            import capo_signin._operations.signin.put_console_authorization_configuration

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.put_console_authorization_configuration.async_put_console_authorization_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutConsoleAuthorizationConfiguration")
        )
        input_: capo_signin.types.put_console_authorization_configuration_input.PutConsoleAuthorizationConfigurationInput = {}
        if target_id is not None:
            input_["target_id"] = target_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_resource_permission_statement(
        self,
        *,
        config_overrides: Optional[AsyncSigninClientConfig] = None,
        source_vpc: Optional["capo_signin.types.source_vpc.SourceVpc"] = None,
        signin_source_vpce: Optional["capo_signin.types.source_vpce.SourceVpce"] = None,
        console_source_vpce: Optional[
            "capo_signin.types.source_vpce.SourceVpce"
        ] = None,
        vpc_source_ip: Optional["capo_signin.types.vpc_source_ip.VpcSourceIp"] = None,
        source_ip: Optional["capo_signin.types.source_ip.SourceIp"] = None,
        requested_region: Optional[
            "capo_signin.types.requested_region.RequestedRegion"
        ] = None,
        excluded_principal: Optional[
            "capo_signin.types.excluded_principal.ExcludedPrincipal"
        ] = None,
        client_token: Optional["capo_signin.types.client_token.ClientToken"] = None,
    ) -> "capo_signin.types.put_resource_permission_statement_output.PutResourcePermissionStatementOutput":
        """Create a permission statement in the account's SignIn resource-based policy

        Args:
            source_vpc (str, optional): VPC identifier to restrict console access
            signin_source_vpce (str, optional): SignIn VPC endpoint identifier
            console_source_vpce (str, optional): Console VPC endpoint identifier
            vpc_source_ip (str, optional): Source IP address within VPC
            source_ip (str, optional): Source IP address
            requested_region (str, optional): AWS region where the VPC and VPC endpoint reside Required when sourceVpc or signinSourceVpce/consoleSourceVpce is provided
            excluded_principal (str, optional): Principal to exclude from the permission statement
            client_token (str, optional): Idempotency token for the request

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.conflict_exception.ConflictException: Error thrown when request conflicts with current state HTTP Status Code: 409 Conflict Used when the request conflicts with the current state of the resource
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: Error thrown when service quota is exceeded HTTP Status Code: 402 Payment Required (used as quota exceeded indicator) Used when the request would cause a service quota to be exceeded
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.put_resource_permission_statement_input.PutResourcePermissionStatementInput]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.put_resource_permission_statement_output.PutResourcePermissionStatementOutput"
        ]:
            import capo_signin._operations.signin.put_resource_permission_statement

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.put_resource_permission_statement.async_put_resource_permission_statement(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutResourcePermissionStatement")
        )
        input_: capo_signin.types.put_resource_permission_statement_input.PutResourcePermissionStatementInput = {}
        if source_vpc is not None:
            input_["source_vpc"] = source_vpc
        if signin_source_vpce is not None:
            input_["signin_source_vpce"] = signin_source_vpce
        if console_source_vpce is not None:
            input_["console_source_vpce"] = console_source_vpce
        if vpc_source_ip is not None:
            input_["vpc_source_ip"] = vpc_source_ip
        if source_ip is not None:
            input_["source_ip"] = source_ip
        if requested_region is not None:
            input_["requested_region"] = requested_region
        if excluded_principal is not None:
            input_["excluded_principal"] = excluded_principal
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

    async def revoke_o_auth2_token_with_iam(
        self,
        *,
        token: "capo_signin.types.revocation_token.RevocationToken",
        config_overrides: Optional[AsyncSigninClientConfig] = None,
    ) -> "capo_signin.types.revoke_o_auth2_token_with_iam_response.RevokeOAuth2TokenWithIAMResponse":
        """Revokes an OAuth 2.0 refresh token and its associated token chain.

        Args:
            token (str): The refresh token to revoke. Must be a refresh token issued by AWS Sign-In. Access tokens are not accepted for revocation.

        Raises:
            capo_signin.errors.access_denied_exception.AccessDeniedException: You do not have sufficient access to perform this action.
            capo_signin.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_signin.errors.too_many_requests_error.TooManyRequestsError: The request failed because you exceeded the request rate limit for this operation.
            capo_signin.errors.validation_exception.ValidationException: The request failed because it contains a malformed, missing, or invalid parameter.
            capo_signin.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signin.types.revoke_o_auth2_token_with_iam_request.RevokeOAuth2TokenWithIAMRequest]",
        ) -> AsyncOperationResponse[
            "capo_signin.types.revoke_o_auth2_token_with_iam_response.RevokeOAuth2TokenWithIAMResponse"
        ]:
            import capo_signin._operations.signin.revoke_o_auth2_token_with_iam

            (
                output,
                http_response,
            ) = await capo_signin._operations.signin.revoke_o_auth2_token_with_iam.async_revoke_o_auth2_token_with_iam(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_signin.types.revoke_o_auth2_token_with_iam_request.RevokeOAuth2TokenWithIAMRequest",
        ) -> dict[str, Any]:
            import capo_signin.types.revoke_o_auth2_token_with_iam_request

            return capo_signin.types.revoke_o_auth2_token_with_iam_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("RevokeOAuth2TokenWithIAM", redact_input=_redact_input),
        )
        input_: capo_signin.types.revoke_o_auth2_token_with_iam_request.RevokeOAuth2TokenWithIAMRequest = {
            "token": token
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
