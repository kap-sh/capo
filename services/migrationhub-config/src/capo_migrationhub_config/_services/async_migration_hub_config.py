"""Generated from Smithy shape ``com.amazonaws.migrationhubconfig#AWSMigrationHubMultiAccountService``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_migrationhub_config._auth._signers
import capo_migrationhub_config._auth._sigv4
from capo_migrationhub_config._auth._identity import Credentials
from capo_migrationhub_config._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_migrationhub_config._auth._zapros_handler import AuthMiddleware
from capo_migrationhub_config._pagination import resolve_path as _resolve_path
from capo_migrationhub_config._services._aws_config import aaws_config
from capo_migrationhub_config._services._pipeline import (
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
    import capo_migrationhub_config.types.control_id
    import capo_migrationhub_config.types.create_home_region_control_request
    import capo_migrationhub_config.types.create_home_region_control_result
    import capo_migrationhub_config.types.delete_home_region_control_request
    import capo_migrationhub_config.types.delete_home_region_control_result
    import capo_migrationhub_config.types.describe_home_region_controls_max_results
    import capo_migrationhub_config.types.describe_home_region_controls_request
    import capo_migrationhub_config.types.describe_home_region_controls_result
    import capo_migrationhub_config.types.dry_run
    import capo_migrationhub_config.types.get_home_region_request
    import capo_migrationhub_config.types.get_home_region_result
    import capo_migrationhub_config.types.home_region
    import capo_migrationhub_config.types.target
    import capo_migrationhub_config.types.token


class AsyncMigrationHubConfigClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncMigrationHubConfigClient:
    """A client for the ``MigrationHubConfig`` service.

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
        self._config = AsyncMigrationHubConfigClientConfig(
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
        config_overrides: Optional[AsyncMigrationHubConfigClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncMigrationHubConfigClientConfig = config_overrides or {}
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

    async def create_home_region_control(
        self,
        *,
        home_region: "capo_migrationhub_config.types.home_region.HomeRegion",
        target: "capo_migrationhub_config.types.target.Target",
        config_overrides: Optional[AsyncMigrationHubConfigClientConfig] = None,
        dry_run: Optional["capo_migrationhub_config.types.dry_run.DryRun"] = None,
    ) -> "capo_migrationhub_config.types.create_home_region_control_result.CreateHomeRegionControlResult":
        """<p>This API sets up the home region for the calling account only.</p>

        Args:
            home_region (str): <p>The name of the home region of the calling account.</p>
            target (capo_migrationhub_config.types.target.Target): <p>The account for which this command sets up a home region control. The <code>Target</code> is always of type <code>ACCOUNT</code>.</p>
            dry_run (bool, optional): <p>Optional Boolean flag to indicate whether any effect should take place. It tests whether the caller has permission to make the call.</p>

        Raises:
            capo_migrationhub_config.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhub_config.errors.dry_run_operation.DryRunOperation: <p>Exception raised to indicate that authorization of an action was successful, when the <code>DryRun</code> flag is set to true.</p>
            capo_migrationhub_config.errors.internal_server_error.InternalServerError: <p>Exception raised when an internal, configuration, or dependency error is encountered.</p>
            capo_migrationhub_config.errors.invalid_input_exception.InvalidInputException: <p>Exception raised when the provided input violates a policy constraint or is entered in the wrong format or data type.</p>
            capo_migrationhub_config.errors.service_unavailable_exception.ServiceUnavailableException: <p>Exception raised when a request fails due to temporary unavailability of the service.</p>
            capo_migrationhub_config.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhub_config.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_migrationhub_config.types.create_home_region_control_request.CreateHomeRegionControlRequest]",
        ) -> AsyncOperationResponse[
            "capo_migrationhub_config.types.create_home_region_control_result.CreateHomeRegionControlResult"
        ]:
            import capo_migrationhub_config._operations.aws_migration_hub_multi_account_service.create_home_region_control

            (
                output,
                http_response,
            ) = await capo_migrationhub_config._operations.aws_migration_hub_multi_account_service.create_home_region_control.async_create_home_region_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateHomeRegionControl")
        )
        input_: capo_migrationhub_config.types.create_home_region_control_request.CreateHomeRegionControlRequest = {
            "home_region": home_region,
            "target": target,
        }
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_home_region_control(
        self,
        *,
        control_id: "capo_migrationhub_config.types.control_id.ControlId",
        config_overrides: Optional[AsyncMigrationHubConfigClientConfig] = None,
    ) -> "capo_migrationhub_config.types.delete_home_region_control_result.DeleteHomeRegionControlResult":
        """<p>This operation deletes the home region configuration for the calling account. The operation does not delete discovery or migration tracking data in the home region.</p>

        Args:
            control_id (str): <p>A unique identifier that's generated for each home region control. It's always a string that begins with "hrc-" followed by 12 lowercase letters and numbers.</p>

        Raises:
            capo_migrationhub_config.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhub_config.errors.internal_server_error.InternalServerError: <p>Exception raised when an internal, configuration, or dependency error is encountered.</p>
            capo_migrationhub_config.errors.invalid_input_exception.InvalidInputException: <p>Exception raised when the provided input violates a policy constraint or is entered in the wrong format or data type.</p>
            capo_migrationhub_config.errors.service_unavailable_exception.ServiceUnavailableException: <p>Exception raised when a request fails due to temporary unavailability of the service.</p>
            capo_migrationhub_config.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhub_config.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_migrationhub_config.types.delete_home_region_control_request.DeleteHomeRegionControlRequest]",
        ) -> AsyncOperationResponse[
            "capo_migrationhub_config.types.delete_home_region_control_result.DeleteHomeRegionControlResult"
        ]:
            import capo_migrationhub_config._operations.aws_migration_hub_multi_account_service.delete_home_region_control

            (
                output,
                http_response,
            ) = await capo_migrationhub_config._operations.aws_migration_hub_multi_account_service.delete_home_region_control.async_delete_home_region_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteHomeRegionControl")
        )
        input_: capo_migrationhub_config.types.delete_home_region_control_request.DeleteHomeRegionControlRequest = {
            "control_id": control_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_home_region_controls(
        self,
        *,
        config_overrides: Optional[AsyncMigrationHubConfigClientConfig] = None,
        control_id: Optional[
            "capo_migrationhub_config.types.control_id.ControlId"
        ] = None,
        home_region: Optional[
            "capo_migrationhub_config.types.home_region.HomeRegion"
        ] = None,
        target: Optional["capo_migrationhub_config.types.target.Target"] = None,
        max_results: Optional[
            "capo_migrationhub_config.types.describe_home_region_controls_max_results.DescribeHomeRegionControlsMaxResults"
        ] = None,
        next_token: Optional["capo_migrationhub_config.types.token.Token"] = None,
    ) -> "capo_migrationhub_config.types.describe_home_region_controls_result.DescribeHomeRegionControlsResult":
        """<p>This API permits filtering on the <code>ControlId</code> and <code>HomeRegion</code> fields.</p>

        Args:
            control_id (str, optional): <p>The <code>ControlID</code> is a unique identifier string of your <code>HomeRegionControl</code> object.</p>
            home_region (str, optional): <p>The name of the home region you'd like to view.</p>
            target (capo_migrationhub_config.types.target.Target, optional): <p>The target parameter specifies the identifier to which the home region is applied, which is always of type <code>ACCOUNT</code>. It applies the home region to the current <code>ACCOUNT</code>.</p>
            max_results (int, optional): <p>The maximum number of filtering results to display per page. </p>
            next_token (str, optional): <p>If a <code>NextToken</code> was returned by a previous call, more results are available. To retrieve the next page of results, make the call again using the returned token in <code>NextToken</code>.</p>

        Raises:
            capo_migrationhub_config.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhub_config.errors.internal_server_error.InternalServerError: <p>Exception raised when an internal, configuration, or dependency error is encountered.</p>
            capo_migrationhub_config.errors.invalid_input_exception.InvalidInputException: <p>Exception raised when the provided input violates a policy constraint or is entered in the wrong format or data type.</p>
            capo_migrationhub_config.errors.service_unavailable_exception.ServiceUnavailableException: <p>Exception raised when a request fails due to temporary unavailability of the service.</p>
            capo_migrationhub_config.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhub_config.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_migrationhub_config.types.describe_home_region_controls_request.DescribeHomeRegionControlsRequest]",
        ) -> AsyncOperationResponse[
            "capo_migrationhub_config.types.describe_home_region_controls_result.DescribeHomeRegionControlsResult"
        ]:
            import capo_migrationhub_config._operations.aws_migration_hub_multi_account_service.describe_home_region_controls

            (
                output,
                http_response,
            ) = await capo_migrationhub_config._operations.aws_migration_hub_multi_account_service.describe_home_region_controls.async_describe_home_region_controls(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeHomeRegionControls")
        )
        input_: capo_migrationhub_config.types.describe_home_region_controls_request.DescribeHomeRegionControlsRequest = {}
        if control_id is not None:
            input_["control_id"] = control_id
        if home_region is not None:
            input_["home_region"] = home_region
        if target is not None:
            input_["target"] = target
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

    async def iter_describe_home_region_controls(
        self,
        *,
        config_overrides: Optional[AsyncMigrationHubConfigClientConfig] = None,
        control_id: Optional[
            "capo_migrationhub_config.types.control_id.ControlId"
        ] = None,
        home_region: Optional[
            "capo_migrationhub_config.types.home_region.HomeRegion"
        ] = None,
        target: Optional["capo_migrationhub_config.types.target.Target"] = None,
        max_results: Optional[
            "capo_migrationhub_config.types.describe_home_region_controls_max_results.DescribeHomeRegionControlsMaxResults"
        ] = None,
        next_token: Optional["capo_migrationhub_config.types.token.Token"] = None,
    ) -> "AsyncIterator[capo_migrationhub_config.types.describe_home_region_controls_result.DescribeHomeRegionControlsResult]":
        _token = next_token
        while True:
            _response = await self.describe_home_region_controls(
                config_overrides=config_overrides,
                control_id=control_id,
                home_region=home_region,
                target=target,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_home_region(
        self, *, config_overrides: Optional[AsyncMigrationHubConfigClientConfig] = None
    ) -> "capo_migrationhub_config.types.get_home_region_result.GetHomeRegionResult":
        """<p>Returns the calling account’s home region, if configured. This API is used by other AWS services to determine the regional endpoint for calling AWS Application Discovery Service and Migration Hub. You must call <code>GetHomeRegion</code> at least once before you call any other AWS Application Discovery Service and AWS Migration Hub APIs, to obtain the account's Migration Hub home region.</p>

        Raises:
            capo_migrationhub_config.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_migrationhub_config.errors.internal_server_error.InternalServerError: <p>Exception raised when an internal, configuration, or dependency error is encountered.</p>
            capo_migrationhub_config.errors.invalid_input_exception.InvalidInputException: <p>Exception raised when the provided input violates a policy constraint or is entered in the wrong format or data type.</p>
            capo_migrationhub_config.errors.service_unavailable_exception.ServiceUnavailableException: <p>Exception raised when a request fails due to temporary unavailability of the service.</p>
            capo_migrationhub_config.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_migrationhub_config.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_migrationhub_config.types.get_home_region_request.GetHomeRegionRequest]",
        ) -> AsyncOperationResponse[
            "capo_migrationhub_config.types.get_home_region_result.GetHomeRegionResult"
        ]:
            import capo_migrationhub_config._operations.aws_migration_hub_multi_account_service.get_home_region

            (
                output,
                http_response,
            ) = await capo_migrationhub_config._operations.aws_migration_hub_multi_account_service.get_home_region.async_get_home_region(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetHomeRegion")
        )
        input_: capo_migrationhub_config.types.get_home_region_request.GetHomeRegionRequest = {}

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
