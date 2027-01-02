"""Generated from Smithy shape ``com.amazonaws.sso#SWBPortalService``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_sso._auth._signers
import capo_sso._auth._sigv4
from capo_sso._auth._identity import Credentials
from capo_sso._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_sso._auth._zapros_handler import AuthMiddleware
from capo_sso._pagination import resolve_path as _resolve_path
from capo_sso._services._aws_config import aaws_config
from capo_sso._services._pipeline import (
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
    import capo_sso.types.access_token_type
    import capo_sso.types.account_id_type
    import capo_sso.types.account_info
    import capo_sso.types.get_role_credentials_request
    import capo_sso.types.get_role_credentials_response
    import capo_sso.types.list_account_roles_request
    import capo_sso.types.list_account_roles_response
    import capo_sso.types.list_accounts_request
    import capo_sso.types.list_accounts_response
    import capo_sso.types.logout_request
    import capo_sso.types.max_result_type
    import capo_sso.types.next_token_type
    import capo_sso.types.role_info
    import capo_sso.types.role_name_type


class AsyncSSOClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncSSOClient:
    """A client for the ``SSO`` service.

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
                AsyncClient(raw_handler)
            )
        self._config = AsyncSSOClientConfig(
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
        config_overrides: Optional[AsyncSSOClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncSSOClientConfig = config_overrides or {}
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

    async def get_role_credentials(
        self,
        role_name: "capo_sso.types.role_name_type.RoleNameType",
        account_id: "capo_sso.types.account_id_type.AccountIdType",
        access_token: "capo_sso.types.access_token_type.AccessTokenType",
        *,
        config_overrides: Optional[AsyncSSOClientConfig] = None,
    ) -> "capo_sso.types.get_role_credentials_response.GetRoleCredentialsResponse":
        """<p>Returns the STS short-term credentials for a given role name that is assigned to the user.</p>

        Args:
            role_name (str): <p>The friendly name of the role that is assigned to the user.</p>
            account_id (str): <p>The identifier for the AWS account that is assigned to the user.</p>
            access_token (str): <p>The token issued by the <code>CreateToken</code> API call. For more information, see <a href="https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html">CreateToken</a> in the <i>IAM Identity Center OIDC API Reference Guide</i>.</p>

        Raises:
            capo_sso.errors.invalid_request_exception.InvalidRequestException: <p>Indicates that a problem occurred with the input to the request. For example, a required parameter might be missing or out of range.</p>
            capo_sso.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_sso.errors.too_many_requests_exception.TooManyRequestsException: <p>Indicates that the request is being made too frequently and is more than what the server can handle.</p>
            capo_sso.errors.unauthorized_exception.UnauthorizedException: <p>Indicates that the request is not authorized. This can happen due to an invalid access token in the request.</p>
            capo_sso.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sso.types.get_role_credentials_request.GetRoleCredentialsRequest]",
        ) -> AsyncOperationResponse[
            "capo_sso.types.get_role_credentials_response.GetRoleCredentialsResponse"
        ]:
            import capo_sso._operations.swb_portal_service.get_role_credentials

            (
                output,
                http_response,
            ) = await capo_sso._operations.swb_portal_service.get_role_credentials.async_get_role_credentials(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sso.types.get_role_credentials_request.GetRoleCredentialsRequest",
        ) -> dict[str, Any]:
            import capo_sso.types.get_role_credentials_request

            return capo_sso.types.get_role_credentials_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_sso.types.get_role_credentials_response.GetRoleCredentialsResponse",
        ) -> dict[str, Any]:
            import capo_sso.types.get_role_credentials_response

            return capo_sso.types.get_role_credentials_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetRoleCredentials",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_sso.types.get_role_credentials_request.GetRoleCredentialsRequest = {
            "role_name": role_name,
            "account_id": account_id,
            "access_token": access_token,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_account_roles(
        self,
        account_id: "capo_sso.types.account_id_type.AccountIdType",
        *,
        access_token: "capo_sso.types.access_token_type.AccessTokenType",
        config_overrides: Optional[AsyncSSOClientConfig] = None,
        next_token: Optional["capo_sso.types.next_token_type.NextTokenType"] = None,
        max_results: Optional["capo_sso.types.max_result_type.MaxResultType"] = None,
    ) -> "capo_sso.types.list_account_roles_response.ListAccountRolesResponse":
        """<p>Lists all roles that are assigned to the user for a given AWS account.</p>

        Args:
            next_token (str, optional): <p>The page token from the previous response output when you request subsequent pages.</p>
            max_results (int, optional): <p>The number of items that clients can request per page.</p>
            access_token (str): <p>The token issued by the <code>CreateToken</code> API call. For more information, see <a href="https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html">CreateToken</a> in the <i>IAM Identity Center OIDC API Reference Guide</i>.</p>
            account_id (str): <p>The identifier for the AWS account that is assigned to the user.</p>

        Raises:
            capo_sso.errors.invalid_request_exception.InvalidRequestException: <p>Indicates that a problem occurred with the input to the request. For example, a required parameter might be missing or out of range.</p>
            capo_sso.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_sso.errors.too_many_requests_exception.TooManyRequestsException: <p>Indicates that the request is being made too frequently and is more than what the server can handle.</p>
            capo_sso.errors.unauthorized_exception.UnauthorizedException: <p>Indicates that the request is not authorized. This can happen due to an invalid access token in the request.</p>
            capo_sso.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sso.types.list_account_roles_request.ListAccountRolesRequest]",
        ) -> AsyncOperationResponse[
            "capo_sso.types.list_account_roles_response.ListAccountRolesResponse"
        ]:
            import capo_sso._operations.swb_portal_service.list_account_roles

            (
                output,
                http_response,
            ) = await capo_sso._operations.swb_portal_service.list_account_roles.async_list_account_roles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sso.types.list_account_roles_request.ListAccountRolesRequest",
        ) -> dict[str, Any]:
            import capo_sso.types.list_account_roles_request

            return capo_sso.types.list_account_roles_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAccountRoles", redact_input=_redact_input),
        )
        input_: capo_sso.types.list_account_roles_request.ListAccountRolesRequest = {
            "access_token": access_token,
            "account_id": account_id,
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

    async def iter_list_account_roles(
        self,
        account_id: "capo_sso.types.account_id_type.AccountIdType",
        *,
        access_token: "capo_sso.types.access_token_type.AccessTokenType",
        config_overrides: Optional[AsyncSSOClientConfig] = None,
        next_token: Optional["capo_sso.types.next_token_type.NextTokenType"] = None,
        max_results: Optional["capo_sso.types.max_result_type.MaxResultType"] = None,
    ) -> "AsyncIterator[capo_sso.types.role_info.RoleInfo]":
        _token = next_token
        while True:
            _response = await self.list_account_roles(
                account_id=account_id,
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                access_token=access_token,
            )
            _page = _resolve_path(_response, ("role_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_accounts(
        self,
        *,
        access_token: "capo_sso.types.access_token_type.AccessTokenType",
        config_overrides: Optional[AsyncSSOClientConfig] = None,
        next_token: Optional["capo_sso.types.next_token_type.NextTokenType"] = None,
        max_results: Optional["capo_sso.types.max_result_type.MaxResultType"] = None,
    ) -> "capo_sso.types.list_accounts_response.ListAccountsResponse":
        """<p>Lists all AWS accounts assigned to the user. These AWS accounts are assigned by the administrator of the account. For more information, see <a href="https://docs.aws.amazon.com/singlesignon/latest/userguide/useraccess.html#assignusers">Assign User Access</a> in the <i>IAM Identity Center User Guide</i>. This operation returns a paginated response.</p>

        Args:
            next_token (str, optional): <p>(Optional) When requesting subsequent pages, this is the page token from the previous response output.</p>
            max_results (int, optional): <p>This is the number of items clients can request per page.</p>
            access_token (str): <p>The token issued by the <code>CreateToken</code> API call. For more information, see <a href="https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html">CreateToken</a> in the <i>IAM Identity Center OIDC API Reference Guide</i>.</p>

        Raises:
            capo_sso.errors.invalid_request_exception.InvalidRequestException: <p>Indicates that a problem occurred with the input to the request. For example, a required parameter might be missing or out of range.</p>
            capo_sso.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist.</p>
            capo_sso.errors.too_many_requests_exception.TooManyRequestsException: <p>Indicates that the request is being made too frequently and is more than what the server can handle.</p>
            capo_sso.errors.unauthorized_exception.UnauthorizedException: <p>Indicates that the request is not authorized. This can happen due to an invalid access token in the request.</p>
            capo_sso.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sso.types.list_accounts_request.ListAccountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_sso.types.list_accounts_response.ListAccountsResponse"
        ]:
            import capo_sso._operations.swb_portal_service.list_accounts

            (
                output,
                http_response,
            ) = await capo_sso._operations.swb_portal_service.list_accounts.async_list_accounts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sso.types.list_accounts_request.ListAccountsRequest",
        ) -> dict[str, Any]:
            import capo_sso.types.list_accounts_request

            return capo_sso.types.list_accounts_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAccounts", redact_input=_redact_input),
        )
        input_: capo_sso.types.list_accounts_request.ListAccountsRequest = {
            "access_token": access_token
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

    async def iter_list_accounts(
        self,
        *,
        access_token: "capo_sso.types.access_token_type.AccessTokenType",
        config_overrides: Optional[AsyncSSOClientConfig] = None,
        next_token: Optional["capo_sso.types.next_token_type.NextTokenType"] = None,
        max_results: Optional["capo_sso.types.max_result_type.MaxResultType"] = None,
    ) -> "AsyncIterator[capo_sso.types.account_info.AccountInfo]":
        _token = next_token
        while True:
            _response = await self.list_accounts(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                access_token=access_token,
            )
            _page = _resolve_path(_response, ("account_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def logout(
        self,
        access_token: "capo_sso.types.access_token_type.AccessTokenType",
        *,
        config_overrides: Optional[AsyncSSOClientConfig] = None,
    ) -> None:
        """<p>Removes the locally stored SSO tokens from the client-side cache and sends an API call to the IAM Identity Center service to invalidate the corresponding server-side IAM Identity Center sign in session.</p> <note> <p>If a user uses IAM Identity Center to access the AWS CLI, the user’s IAM Identity Center sign in session is used to obtain an IAM session, as specified in the corresponding IAM Identity Center permission set. More specifically, IAM Identity Center assumes an IAM role in the target account on behalf of the user, and the corresponding temporary AWS credentials are returned to the client.</p> <p>After user logout, any existing IAM role sessions that were created by using IAM Identity Center permission sets continue based on the duration configured in the permission set. For more information, see <a href="https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html">User authentications</a> in the <i>IAM Identity Center User Guide</i>.</p> </note>

        Args:
            access_token (str): <p>The token issued by the <code>CreateToken</code> API call. For more information, see <a href="https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html">CreateToken</a> in the <i>IAM Identity Center OIDC API Reference Guide</i>.</p>

        Raises:
            capo_sso.errors.invalid_request_exception.InvalidRequestException: <p>Indicates that a problem occurred with the input to the request. For example, a required parameter might be missing or out of range.</p>
            capo_sso.errors.too_many_requests_exception.TooManyRequestsException: <p>Indicates that the request is being made too frequently and is more than what the server can handle.</p>
            capo_sso.errors.unauthorized_exception.UnauthorizedException: <p>Indicates that the request is not authorized. This can happen due to an invalid access token in the request.</p>
            capo_sso.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_sso.types.logout_request.LogoutRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_sso._operations.swb_portal_service.logout

            (
                output,
                http_response,
            ) = await capo_sso._operations.swb_portal_service.logout.async_logout(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_sso.types.logout_request.LogoutRequest",
        ) -> dict[str, Any]:
            import capo_sso.types.logout_request

            return capo_sso.types.logout_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("Logout", redact_input=_redact_input)
        )
        input_: capo_sso.types.logout_request.LogoutRequest = {
            "access_token": access_token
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
