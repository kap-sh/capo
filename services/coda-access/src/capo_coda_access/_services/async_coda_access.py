"""Generated from Smithy shape ``com.amazonaws.codaaccess#CODAAccess_20261007``."""

import warnings
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_coda_access._auth._signers
import capo_coda_access._auth._sigv4
from capo_coda_access._auth._identity import Credentials
from capo_coda_access._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_coda_access._auth._zapros_handler import AuthMiddleware
from capo_coda_access._services._aws_config import aaws_config
from capo_coda_access._services._pipeline import (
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
    import capo_coda_access.types.access_group_arn
    import capo_coda_access.types.capability_grant_arn
    import capo_coda_access.types.issue_grant_context_input
    import capo_coda_access.types.issue_grant_context_output


class AsyncCODAAccessClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCODAAccessClient:
    """A client for the ``CODAAccess`` service.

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
        self._config = AsyncCODAAccessClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncCODAAccessClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCODAAccessClientConfig = config_overrides or {}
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

    async def issue_grant_context(
        self,
        *,
        access_group_arn: "capo_coda_access.types.access_group_arn.AccessGroupArn",
        capability_grant_arn: "capo_coda_access.types.capability_grant_arn.CapabilityGrantArn",
        config_overrides: Optional[AsyncCODAAccessClientConfig] = None,
    ) -> "capo_coda_access.types.issue_grant_context_output.IssueGrantContextOutput":
        """<p>Returns a grant context for a capability grant. To assume the grant's role, call the STS AssumeRole operation with the grant context's <code>RoleArn</code> as the role to assume and its <code>ProvidedContext</code> as an entry in <code>ProvidedContexts</code>. You must have permission for <code>sts:AssumeRole</code> and <code>sts:SetContext</code> on the role.</p> <p>The access group's resource policy must allow you, and the grant must be associated with the access group. The grant must be <code>ACTIVE</code> and of type <code>DELEGATION_AND_ACCESS</code>, and its delegation must be <code>ACCEPTED</code> and not about to expire. Otherwise, or if the access group or the grant does not exist or is not in your account, the operation fails with <code>AccessDeniedException</code>. The session context mapping of your account must set <code>Operator</code> and <code>OperatorEntity</code>, and both must resolve for the calling principal; otherwise, the operation fails with <code>ValidationException</code>.</p> <p>The grant context is valid only for the calling principal and only for the role in its <code>RoleArn</code>. The session that you obtain lasts up to 1 hour and ends no later than the delegation's <code>ExpiresAt</code>. IAM CODA does not issue credentials, and a grant context does not guarantee that the role's trust policy allows you to assume the role. Each call returns a new grant context, and an unused grant context expires.</p>

        Args:
            access_group_arn (str): <p>The ARN of the access group to issue the grant context for.</p>
            capability_grant_arn (str): <p>The ARN of the capability grant to issue the grant context for.</p>

        Raises:
            capo_coda_access.errors.access_denied_exception.AccessDeniedException: <p>You don't have permission to perform this action.</p>
            capo_coda_access.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected server-side error.</p>
            capo_coda_access.errors.throttling_exception.ThrottlingException: <p>The request was rejected because of throttling.</p>
            capo_coda_access.errors.validation_exception.ValidationException: <p>The request was rejected because the input is not valid.</p>
            capo_coda_access.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_coda_access.types.issue_grant_context_input.IssueGrantContextInput]",
        ) -> AsyncOperationResponse[
            "capo_coda_access.types.issue_grant_context_output.IssueGrantContextOutput"
        ]:
            import capo_coda_access._operations.coda_access_20261007.issue_grant_context

            (
                output,
                http_response,
            ) = await capo_coda_access._operations.coda_access_20261007.issue_grant_context.async_issue_grant_context(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_coda_access.types.issue_grant_context_output.IssueGrantContextOutput",
        ) -> dict[str, Any]:
            import capo_coda_access.types.issue_grant_context_output

            return capo_coda_access.types.issue_grant_context_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("IssueGrantContext", redact_output=_redact_output),
        )
        input_: capo_coda_access.types.issue_grant_context_input.IssueGrantContextInput = {
            "access_group_arn": access_group_arn,
            "capability_grant_arn": capability_grant_arn,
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
