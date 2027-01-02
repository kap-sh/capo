"""Generated from Smithy shape ``com.amazonaws.iamtoolbox#AuthRequestService``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_iam_toolbox._auth._signers
import capo_iam_toolbox._auth._sigv4
from capo_iam_toolbox._auth._identity import Credentials
from capo_iam_toolbox._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_iam_toolbox._auth._zapros_handler import AuthMiddleware
from capo_iam_toolbox._pagination import resolve_path as _resolve_path
from capo_iam_toolbox._services._aws_config import aaws_config
from capo_iam_toolbox._services._pipeline import (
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
    import capo_iam_toolbox.types.authorization_id
    import capo_iam_toolbox.types.evaluation
    import capo_iam_toolbox.types.get_request_authorization_details_input
    import capo_iam_toolbox.types.get_request_authorization_details_output
    import capo_iam_toolbox.types.get_request_authorization_policy_input
    import capo_iam_toolbox.types.get_request_authorization_policy_output
    import capo_iam_toolbox.types.policy_override_list
    import capo_iam_toolbox.types.policy_uri
    import capo_iam_toolbox.types.test_request_authorization_policies_input
    import capo_iam_toolbox.types.test_request_authorization_policies_output


class AsyncIAMToolboxClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncIAMToolboxClient:
    """A client for the ``IAMToolbox`` service.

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
        self._config = AsyncIAMToolboxClientConfig(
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
        config_overrides: Optional[AsyncIAMToolboxClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncIAMToolboxClientConfig = config_overrides or {}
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

    async def get_request_authorization_details(
        self,
        *,
        authorization_id: "capo_iam_toolbox.types.authorization_id.AuthorizationId",
        config_overrides: Optional[AsyncIAMToolboxClientConfig] = None,
        next_token: Optional[str] = None,
    ) -> "capo_iam_toolbox.types.get_request_authorization_details_output.GetRequestAuthorizationDetailsOutput":
        """<p>Retrieves the authorization details for a specific access denied request. The details include the request context, the evaluations performed, and the policies that were evaluated.</p> <p>Use this operation to understand why a request was denied. Supported services include an authorization ID in the access denied error message. Pass that ID to this operation to retrieve the details.</p> <p>To retrieve the content for a policy in the <code>policies</code> list, call <code>GetRequestAuthorizationPolicy</code>.</p> <p>To test how the request would evaluate with one or more replacement policy documents, call <code>TestRequestAuthorizationPolicies</code>.</p> <p>Authorization details are available for at least 24 hours after the denial.</p> <p>To use this operation, you must have the <code>iam:GetRequestAuthorizationDetails</code> permission.</p>

        Args:
            authorization_id (str): <p>The authorization ID received in the access denied error message. This ID identifies the specific request to retrieve details for.</p>
            next_token (str, optional): <p>The pagination token from a previous call, used to retrieve the next page of evaluations. Omit this value on the first call.</p>

        Raises:
            capo_iam_toolbox.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have sufficient access to perform this action.</p>
            capo_iam_toolbox.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred while processing the request. Try again.</p>
            capo_iam_toolbox.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested policy or authorization details do not exist in this region or have expired. Verify that the authorization ID from the access denied error message is correct and the call is made in the region where the denial occurred. Ensure that the calling principal belongs to the same account or organization as the original denied request. If you specified a policy URI, verify that it is from the <code>policies</code> list that <code>GetRequestAuthorizationDetails</code> returns for the same authorization ID.</p>
            capo_iam_toolbox.errors.validation_exception.ValidationException: <p>The request is malformed or is missing one or more required parameters. Check the request parameters and try again.</p>
            capo_iam_toolbox.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_iam_toolbox.types.get_request_authorization_details_input.GetRequestAuthorizationDetailsInput]",
        ) -> AsyncOperationResponse[
            "capo_iam_toolbox.types.get_request_authorization_details_output.GetRequestAuthorizationDetailsOutput"
        ]:
            import capo_iam_toolbox._operations.auth_request_service.get_request_authorization_details

            (
                output,
                http_response,
            ) = await capo_iam_toolbox._operations.auth_request_service.get_request_authorization_details.async_get_request_authorization_details(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRequestAuthorizationDetails")
        )
        input_: capo_iam_toolbox.types.get_request_authorization_details_input.GetRequestAuthorizationDetailsInput = {
            "authorization_id": authorization_id
        }
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_request_authorization_details(
        self,
        *,
        authorization_id: "capo_iam_toolbox.types.authorization_id.AuthorizationId",
        config_overrides: Optional[AsyncIAMToolboxClientConfig] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_iam_toolbox.types.evaluation.Evaluation]":
        _token = next_token
        while True:
            _response = await self.get_request_authorization_details(
                config_overrides=config_overrides,
                authorization_id=authorization_id,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("evaluations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_request_authorization_policy(
        self,
        *,
        authorization_id: "capo_iam_toolbox.types.authorization_id.AuthorizationId",
        policy_uri: "capo_iam_toolbox.types.policy_uri.PolicyUri",
        config_overrides: Optional[AsyncIAMToolboxClientConfig] = None,
    ) -> "capo_iam_toolbox.types.get_request_authorization_policy_output.GetRequestAuthorizationPolicyOutput":
        """<p>Retrieves a policy that was evaluated for a specific access denied request. The operation returns the structured JSON document of the policy that was captured with the original authorization request. It doesn't retrieve the current version of the policy.</p> <p>For some AWS services and policy types, IAM might internally use an optimized version of the policy. The optimized policy contains only the parts of the policy that are necessary to evaluate the request. The optimization doesn't change the result of the evaluation. The returned policy document can differ from the original policy in the following ways:</p> <ul> <li> <p>Statements that apply to services that aren't involved in the authorization might be missing.</p> </li> <li> <p>In the statements that remain, the <code>Action</code> element might list only the actions required by the service to authorize your request.</p> </li> <li> <p>If no statement is necessary to evaluate the request, IAM might replace the entire content of the policy with a single statement that has the <code>Sid</code> value <code>DummyImplicitDeny</code>. This statement uses <code>"Effect": "Allow"</code> with <code>"NotAction": "*"</code>, so it allows nothing.</p> </li> </ul> <p>A <code>DummyImplicitDeny</code> statement doesn't mean that your policy is empty. Don't conclude from an optimized policy that a statement is missing from your policy, and don't use the returned document as a new version of the policy. To see the complete policy, use its source or its current version.</p> <p>Specify the authorization ID from the access denied error message and the policy URI returned by <code>GetRequestAuthorizationDetails</code> for the same authorization ID.</p> <p>To call <code>GetRequestAuthorizationPolicy</code>, the calling principal must belong to the organization recorded for the principal that made the denied request. If no organization was recorded, the calling principal must belong to the recorded account.</p> <p>To use this operation, you must have the <code>iam:GetRequestAuthorizationPolicy</code> permission.</p>

        Args:
            authorization_id (str): <p>The authorization ID received in the access denied error message. This ID identifies the request whose evaluated policy you want to retrieve.</p>
            policy_uri (str): <p>The URI that identifies the policy to retrieve. Use the <code>uri</code> value from the <code>policies</code> list returned by <code>GetRequestAuthorizationDetails</code> for the same authorization ID. For a managed policy, the URI is the policy ARN. For an inline policy, the URI is an identifier generated by AWS.</p>

        Raises:
            capo_iam_toolbox.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have sufficient access to perform this action.</p>
            capo_iam_toolbox.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred while processing the request. Try again.</p>
            capo_iam_toolbox.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested policy or authorization details do not exist in this region or have expired. Verify that the authorization ID from the access denied error message is correct and the call is made in the region where the denial occurred. Ensure that the calling principal belongs to the same account or organization as the original denied request. If you specified a policy URI, verify that it is from the <code>policies</code> list that <code>GetRequestAuthorizationDetails</code> returns for the same authorization ID.</p>
            capo_iam_toolbox.errors.validation_exception.ValidationException: <p>The request is malformed or is missing one or more required parameters. Check the request parameters and try again.</p>
            capo_iam_toolbox.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve the policy for an explicitly denied request

            >>> await client.get_request_authorization_policy(authorization_id='1a2b3c4d5e6f7g8h9i0j1k2l3', policy_uri='arn:aws:iam::aws:policy/AWSDenyAll')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_iam_toolbox.types.get_request_authorization_policy_input.GetRequestAuthorizationPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_iam_toolbox.types.get_request_authorization_policy_output.GetRequestAuthorizationPolicyOutput"
        ]:
            import capo_iam_toolbox._operations.auth_request_service.get_request_authorization_policy

            (
                output,
                http_response,
            ) = await capo_iam_toolbox._operations.auth_request_service.get_request_authorization_policy.async_get_request_authorization_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRequestAuthorizationPolicy")
        )
        input_: capo_iam_toolbox.types.get_request_authorization_policy_input.GetRequestAuthorizationPolicyInput = {
            "authorization_id": authorization_id,
            "policy_uri": policy_uri,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def test_request_authorization_policies(
        self,
        *,
        authorization_id: "capo_iam_toolbox.types.authorization_id.AuthorizationId",
        policy_overrides: "capo_iam_toolbox.types.policy_override_list.PolicyOverrideList",
        config_overrides: Optional[AsyncIAMToolboxClientConfig] = None,
    ) -> "capo_iam_toolbox.types.test_request_authorization_policies_output.TestRequestAuthorizationPoliciesOutput":
        """<p>Re-evaluates a copy of a captured authorization request after replacing one or more policies that were evaluated for the request. The operation uses the replacement documents that you provide and the captured versions of policies that you don't replace.</p> <p>This operation doesn't update any policy, change the captured authorization data, or make the original AWS API request.</p> <p>For each replacement, specify a policy URI returned by <code>GetRequestAuthorizationDetails</code> for the same authorization ID. For a managed policy, the URI is the policy ARN. For an inline policy, the URI is an identifier generated by AWS. Provide a complete replacement policy document as a JSON object. You can replace up to 10 policies in one request.</p> <p>Returns the request context and the evaluations the service produces with the replacement documents and the captured versions of policies that you don't replace. The response doesn't include the policy list. Call <code>GetRequestAuthorizationDetails</code> to retrieve the original policy list.</p> <p>To call <code>TestRequestAuthorizationPolicies</code>, the calling principal must belong to the organization recorded for the principal that made the denied request. If no organization was recorded, the calling principal must belong to the recorded account.</p> <p>To use this operation, you must have the <code>iam:TestRequestAuthorizationPolicies</code> permission.</p>

        Args:
            authorization_id (str): <p>The authorization ID received in the access denied error message. This ID identifies the request to test.</p>
            policy_overrides (list[capo_iam_toolbox.types.policy_override.PolicyOverride]): <p>One to 10 policy replacements to use for the test. Each policy URI must be unique and must come from <code>GetRequestAuthorizationDetails</code> for the same authorization ID.</p>

        Raises:
            capo_iam_toolbox.errors.access_denied_exception.AccessDeniedException: <p>The caller does not have sufficient access to perform this action.</p>
            capo_iam_toolbox.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred while processing the request. Try again.</p>
            capo_iam_toolbox.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested policy or authorization details do not exist in this region or have expired. Verify that the authorization ID from the access denied error message is correct and the call is made in the region where the denial occurred. Ensure that the calling principal belongs to the same account or organization as the original denied request. If you specified a policy URI, verify that it is from the <code>policies</code> list that <code>GetRequestAuthorizationDetails</code> returns for the same authorization ID.</p>
            capo_iam_toolbox.errors.validation_exception.ValidationException: <p>The request is malformed or is missing one or more required parameters. Check the request parameters and try again.</p>
            capo_iam_toolbox.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_iam_toolbox.types.test_request_authorization_policies_input.TestRequestAuthorizationPoliciesInput]",
        ) -> AsyncOperationResponse[
            "capo_iam_toolbox.types.test_request_authorization_policies_output.TestRequestAuthorizationPoliciesOutput"
        ]:
            import capo_iam_toolbox._operations.auth_request_service.test_request_authorization_policies

            (
                output,
                http_response,
            ) = await capo_iam_toolbox._operations.auth_request_service.test_request_authorization_policies.async_test_request_authorization_policies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TestRequestAuthorizationPolicies")
        )
        input_: capo_iam_toolbox.types.test_request_authorization_policies_input.TestRequestAuthorizationPoliciesInput = {
            "authorization_id": authorization_id,
            "policy_overrides": policy_overrides,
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
