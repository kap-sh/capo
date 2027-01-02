"""Generated from Smithy shape ``com.amazonaws.grafana#AWSGrafanaControlPlane``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_grafana._auth._signers
import capo_grafana._auth._sigv4
from capo_grafana._auth._identity import Credentials
from capo_grafana._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_grafana._auth._zapros_handler import AuthMiddleware
from capo_grafana._pagination import resolve_path as _resolve_path
from capo_grafana._resources.aws_grafana_control_plane.api_key import AsyncApiKey
from capo_grafana._resources.aws_grafana_control_plane.authentication import (
    AsyncAuthentication,
)
from capo_grafana._resources.aws_grafana_control_plane.configuration import (
    AsyncConfiguration,
)
from capo_grafana._resources.aws_grafana_control_plane.license import AsyncLicense
from capo_grafana._resources.aws_grafana_control_plane.permission import AsyncPermission
from capo_grafana._resources.aws_grafana_control_plane.service_account import (
    AsyncServiceAccount,
)
from capo_grafana._resources.aws_grafana_control_plane.service_account_token import (
    AsyncServiceAccountToken,
)
from capo_grafana._resources.aws_grafana_control_plane.workspace import AsyncWorkspace
from capo_grafana._services._aws_config import aaws_config
from capo_grafana._services._pipeline import (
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
    import capo_grafana.types.account_access_type
    import capo_grafana.types.api_key_name
    import capo_grafana.types.associate_license_request
    import capo_grafana.types.associate_license_response
    import capo_grafana.types.authentication_providers
    import capo_grafana.types.client_token
    import capo_grafana.types.create_workspace_api_key_request
    import capo_grafana.types.create_workspace_api_key_response
    import capo_grafana.types.create_workspace_request
    import capo_grafana.types.create_workspace_response
    import capo_grafana.types.create_workspace_service_account_request
    import capo_grafana.types.create_workspace_service_account_response
    import capo_grafana.types.create_workspace_service_account_token_request
    import capo_grafana.types.create_workspace_service_account_token_response
    import capo_grafana.types.data_source_types_list
    import capo_grafana.types.delete_workspace_api_key_request
    import capo_grafana.types.delete_workspace_api_key_response
    import capo_grafana.types.delete_workspace_request
    import capo_grafana.types.delete_workspace_response
    import capo_grafana.types.delete_workspace_service_account_request
    import capo_grafana.types.delete_workspace_service_account_response
    import capo_grafana.types.delete_workspace_service_account_token_request
    import capo_grafana.types.delete_workspace_service_account_token_response
    import capo_grafana.types.describe_workspace_authentication_request
    import capo_grafana.types.describe_workspace_authentication_response
    import capo_grafana.types.describe_workspace_configuration_request
    import capo_grafana.types.describe_workspace_configuration_response
    import capo_grafana.types.describe_workspace_request
    import capo_grafana.types.describe_workspace_response
    import capo_grafana.types.description
    import capo_grafana.types.disassociate_license_request
    import capo_grafana.types.disassociate_license_response
    import capo_grafana.types.grafana_token
    import capo_grafana.types.grafana_version
    import capo_grafana.types.iam_role_arn
    import capo_grafana.types.ip_address_type
    import capo_grafana.types.kms_key_id
    import capo_grafana.types.license_type
    import capo_grafana.types.list_permissions_request
    import capo_grafana.types.list_permissions_response
    import capo_grafana.types.list_tags_for_resource_request
    import capo_grafana.types.list_tags_for_resource_response
    import capo_grafana.types.list_versions_request
    import capo_grafana.types.list_versions_response
    import capo_grafana.types.list_workspace_service_account_tokens_request
    import capo_grafana.types.list_workspace_service_account_tokens_response
    import capo_grafana.types.list_workspace_service_accounts_request
    import capo_grafana.types.list_workspace_service_accounts_response
    import capo_grafana.types.list_workspaces_request
    import capo_grafana.types.list_workspaces_response
    import capo_grafana.types.network_access_configuration
    import capo_grafana.types.notification_destinations_list
    import capo_grafana.types.organization_role_name
    import capo_grafana.types.organizational_unit_list
    import capo_grafana.types.overridable_configuration_json
    import capo_grafana.types.pagination_token
    import capo_grafana.types.permission_entry
    import capo_grafana.types.permission_type
    import capo_grafana.types.role
    import capo_grafana.types.saml_configuration
    import capo_grafana.types.service_account_name
    import capo_grafana.types.service_account_summary
    import capo_grafana.types.service_account_token_name
    import capo_grafana.types.service_account_token_summary
    import capo_grafana.types.sso_id
    import capo_grafana.types.stack_set_name
    import capo_grafana.types.tag_keys
    import capo_grafana.types.tag_map
    import capo_grafana.types.tag_resource_request
    import capo_grafana.types.tag_resource_response
    import capo_grafana.types.untag_resource_request
    import capo_grafana.types.untag_resource_response
    import capo_grafana.types.update_instruction_batch
    import capo_grafana.types.update_permissions_request
    import capo_grafana.types.update_permissions_response
    import capo_grafana.types.update_workspace_authentication_request
    import capo_grafana.types.update_workspace_authentication_response
    import capo_grafana.types.update_workspace_configuration_request
    import capo_grafana.types.update_workspace_configuration_response
    import capo_grafana.types.update_workspace_request
    import capo_grafana.types.update_workspace_response
    import capo_grafana.types.user_type
    import capo_grafana.types.vpc_configuration
    import capo_grafana.types.workspace_id
    import capo_grafana.types.workspace_name
    import capo_grafana.types.workspace_summary


class AsyncgrafanaClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncgrafanaClient:
    """A client for the ``grafana`` service.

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
        self._config = AsyncgrafanaClientConfig(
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

        # resources
        self.api_key = AsyncApiKey(self)
        self.authentication = AsyncAuthentication(self)
        self.configuration = AsyncConfiguration(self)
        self.license = AsyncLicense(self)
        self.permission = AsyncPermission(self)
        self.service_account = AsyncServiceAccount(self)
        self.service_account_token = AsyncServiceAccountToken(self)
        self.workspace = AsyncWorkspace(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncgrafanaClientConfig = config_overrides or {}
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: str,
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> (
        "capo_grafana.types.list_tags_for_resource_response.ListTagsForResourceResponse"
    ):
        """<p>The <code>ListTagsForResource</code> operation returns the tags that are associated with the Amazon Managed Service for Grafana resource specified by the <code>resourceArn</code>. Currently, the only resource that can be tagged is a workspace. </p>

        Args:
            resource_arn (str): <p>The ARN of the resource the list of tags are associated with.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_grafana.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_versions(
        self,
        *,
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
        workspace_id: Optional["capo_grafana.types.workspace_id.WorkspaceId"] = None,
    ) -> "capo_grafana.types.list_versions_response.ListVersionsResponse":
        """<p>Lists available versions of Grafana. These are available when calling <code>CreateWorkspace</code>. Optionally, include a workspace to list the versions to which it can be upgraded.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to include in the response.</p>
            next_token (str, optional): <p>The token to use when requesting the next set of results. You receive this token from a previous <code>ListVersions</code> operation.</p>
            workspace_id (str, optional): <p>The ID of the workspace to list the available upgrade versions. If not included, lists all versions of Grafana that are supported for <code>CreateWorkspace</code>.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.list_versions_request.ListVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.list_versions_response.ListVersionsResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.list_versions

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.list_versions.async_list_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVersions")
        )
        input_: capo_grafana.types.list_versions_request.ListVersionsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if workspace_id is not None:
            input_["workspace_id"] = workspace_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_versions(
        self,
        *,
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
        workspace_id: Optional["capo_grafana.types.workspace_id.WorkspaceId"] = None,
    ) -> "AsyncIterator[capo_grafana.types.grafana_version.GrafanaVersion]":
        _token = next_token
        while True:
            _response = await self.list_versions(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                workspace_id=workspace_id,
            )
            _page = _resolve_path(_response, ("grafana_versions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def tag_resource(
        self,
        *,
        resource_arn: str,
        tags: "capo_grafana.types.tag_map.TagMap",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.tag_resource_response.TagResourceResponse":
        """<p>The <code>TagResource</code> operation associates tags with an Amazon Managed Grafana resource. Currently, the only resource that can be tagged is workspaces. </p> <p>If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource the tag is associated with.</p>
            tags (dict[str, str]): <p>The list of tag keys and values to associate with the resource. You can associate tag keys only, tags (key and values) only or a combination of tag keys and tags.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.tag_resource

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_grafana.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: str,
        tag_keys: "capo_grafana.types.tag_keys.TagKeys",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.untag_resource_response.UntagResourceResponse":
        """<p>The <code>UntagResource</code> operation removes the association of the tag with the Amazon Managed Grafana resource. </p>

        Args:
            resource_arn (str): <p>The ARN of the resource the tag association is removed from. </p>
            tag_keys (list[str]): <p>The key values of the tag to be removed from the resource.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.untag_resource

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_grafana.types.untag_resource_request.UntagResourceRequest = {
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

    async def create_workspace_api_key(
        self,
        *,
        key_name: "capo_grafana.types.api_key_name.ApiKeyName",
        key_role: str,
        seconds_to_live: int,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.create_workspace_api_key_response.CreateWorkspaceApiKeyResponse":
        """<p>Creates a Grafana API key for the workspace. This key can be used to authenticate requests sent to the workspace's HTTP API. See <a href="https://docs.aws.amazon.com/grafana/latest/userguide/Using-Grafana-APIs.html"/> for available APIs and example requests.</p> <note> <p>In workspaces compatible with Grafana version 9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.</p> </note>

        Args:
            key_name (str): <p>Specifies the name of the key. Keynames must be unique to the workspace.</p>
            key_role (str): <p>Specifies the permission level of the key.</p> <p> Valid values: <code>ADMIN</code>|<code>EDITOR</code>|<code>VIEWER</code> </p>
            seconds_to_live (int): <p>Specifies the time in seconds until the key expires. Keys can be valid for up to 30 days.</p>
            workspace_id (str): <p>The ID of the workspace to create an API key.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would cause a service quota to be exceeded.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.create_workspace_api_key_request.CreateWorkspaceApiKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.create_workspace_api_key_response.CreateWorkspaceApiKeyResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.create_workspace_api_key

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.create_workspace_api_key.async_create_workspace_api_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_grafana.types.create_workspace_api_key_response.CreateWorkspaceApiKeyResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.create_workspace_api_key_response

            return (
                capo_grafana.types.create_workspace_api_key_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateWorkspaceApiKey", redact_output=_redact_output),
        )
        input_: capo_grafana.types.create_workspace_api_key_request.CreateWorkspaceApiKeyRequest = {
            "key_name": key_name,
            "key_role": key_role,
            "seconds_to_live": seconds_to_live,
            "workspace_id": workspace_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workspace_api_key(
        self,
        *,
        key_name: "capo_grafana.types.api_key_name.ApiKeyName",
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.delete_workspace_api_key_response.DeleteWorkspaceApiKeyResponse":
        """<p>Deletes a Grafana API key for the workspace.</p> <note> <p>In workspaces compatible with Grafana version 9 or above, use workspace service accounts instead of API keys. API keys will be removed in a future release.</p> </note>

        Args:
            key_name (str): <p>The name of the API key to delete.</p>
            workspace_id (str): <p>The ID of the workspace to delete.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.delete_workspace_api_key_request.DeleteWorkspaceApiKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.delete_workspace_api_key_response.DeleteWorkspaceApiKeyResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.delete_workspace_api_key

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.delete_workspace_api_key.async_delete_workspace_api_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkspaceApiKey")
        )
        input_: capo_grafana.types.delete_workspace_api_key_request.DeleteWorkspaceApiKeyRequest = {
            "key_name": key_name,
            "workspace_id": workspace_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspace_authentication(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.describe_workspace_authentication_response.DescribeWorkspaceAuthenticationResponse":
        """<p>Displays information about the authentication methods used in one Amazon Managed Grafana workspace.</p>

        Args:
            workspace_id (str): <p>The ID of the workspace to return authentication information about.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.describe_workspace_authentication_request.DescribeWorkspaceAuthenticationRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.describe_workspace_authentication_response.DescribeWorkspaceAuthenticationResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.describe_workspace_authentication

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.describe_workspace_authentication.async_describe_workspace_authentication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_grafana.types.describe_workspace_authentication_response.DescribeWorkspaceAuthenticationResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.describe_workspace_authentication_response

            return capo_grafana.types.describe_workspace_authentication_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeWorkspaceAuthentication", redact_output=_redact_output
            ),
        )
        input_: capo_grafana.types.describe_workspace_authentication_request.DescribeWorkspaceAuthenticationRequest = {
            "workspace_id": workspace_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_workspace_authentication(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        authentication_providers: "capo_grafana.types.authentication_providers.AuthenticationProviders",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        saml_configuration: Optional[
            "capo_grafana.types.saml_configuration.SamlConfiguration"
        ] = None,
    ) -> "capo_grafana.types.update_workspace_authentication_response.UpdateWorkspaceAuthenticationResponse":
        """<p>Use this operation to define the identity provider (IdP) that this workspace authenticates users from, using SAML. You can also map SAML assertion attributes to workspace user information and define which groups in the assertion attribute are to have the <code>Admin</code> and <code>Editor</code> roles in the workspace.</p> <note> <p>Changes to the authentication method for a workspace may take a few minutes to take effect.</p> </note>

        Args:
            workspace_id (str): <p>The ID of the workspace to update the authentication for.</p>
            authentication_providers (list[str]): <p>Specifies whether this workspace uses SAML 2.0, IAM Identity Center, or both to authenticate users for using the Grafana console within a workspace. For more information, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/authentication-in-AMG.html">User authentication in Amazon Managed Grafana </a>.</p>
            saml_configuration (capo_grafana.types.saml_configuration.SamlConfiguration, optional): <p>If the workspace uses SAML, use this structure to map SAML assertion attributes to workspace user information and define which groups in the assertion attribute are to have the <code>Admin</code> and <code>Editor</code> roles in the workspace.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.update_workspace_authentication_request.UpdateWorkspaceAuthenticationRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.update_workspace_authentication_response.UpdateWorkspaceAuthenticationResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.update_workspace_authentication

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.update_workspace_authentication.async_update_workspace_authentication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_grafana.types.update_workspace_authentication_request.UpdateWorkspaceAuthenticationRequest",
        ) -> dict[str, Any]:
            import capo_grafana.types.update_workspace_authentication_request

            return capo_grafana.types.update_workspace_authentication_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_grafana.types.update_workspace_authentication_response.UpdateWorkspaceAuthenticationResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.update_workspace_authentication_response

            return capo_grafana.types.update_workspace_authentication_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateWorkspaceAuthentication",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_grafana.types.update_workspace_authentication_request.UpdateWorkspaceAuthenticationRequest = {
            "workspace_id": workspace_id,
            "authentication_providers": authentication_providers,
        }
        if saml_configuration is not None:
            input_["saml_configuration"] = saml_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspace_configuration(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.describe_workspace_configuration_response.DescribeWorkspaceConfigurationResponse":
        """<p>Gets the current configuration string for the given workspace.</p>

        Args:
            workspace_id (str): <p>The ID of the workspace to get configuration information for.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.describe_workspace_configuration_request.DescribeWorkspaceConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.describe_workspace_configuration_response.DescribeWorkspaceConfigurationResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.describe_workspace_configuration

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.describe_workspace_configuration.async_describe_workspace_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeWorkspaceConfiguration")
        )
        input_: capo_grafana.types.describe_workspace_configuration_request.DescribeWorkspaceConfigurationRequest = {
            "workspace_id": workspace_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_workspace_configuration(
        self,
        *,
        configuration: "capo_grafana.types.overridable_configuration_json.OverridableConfigurationJson",
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        grafana_version: Optional[
            "capo_grafana.types.grafana_version.GrafanaVersion"
        ] = None,
    ) -> "capo_grafana.types.update_workspace_configuration_response.UpdateWorkspaceConfigurationResponse":
        """<p>Updates the configuration string for the given workspace</p>

        Args:
            configuration (str): <p>The new configuration string for the workspace. For more information about the format and configuration options available, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-workspace.html">Working in your Grafana workspace</a>.</p>
            workspace_id (str): <p>The ID of the workspace to update.</p>
            grafana_version (str, optional): <p>Specifies the version of Grafana to support in the workspace. If not specified, keeps the current version of the workspace.</p> <p>Can only be used to upgrade (for example, from 8.4 to 9.4), not downgrade (for example, from 9.4 to 8.4).</p> <p>To know what versions are available to upgrade to for a specific workspace, see the <a href="https://docs.aws.amazon.com/grafana/latest/APIReference/API_ListVersions.html">ListVersions</a> operation.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.update_workspace_configuration_request.UpdateWorkspaceConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.update_workspace_configuration_response.UpdateWorkspaceConfigurationResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.update_workspace_configuration

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.update_workspace_configuration.async_update_workspace_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateWorkspaceConfiguration")
        )
        input_: capo_grafana.types.update_workspace_configuration_request.UpdateWorkspaceConfigurationRequest = {
            "configuration": configuration,
            "workspace_id": workspace_id,
        }
        if grafana_version is not None:
            input_["grafana_version"] = grafana_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_license(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        license_type: "capo_grafana.types.license_type.LicenseType",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        grafana_token: Optional["capo_grafana.types.grafana_token.GrafanaToken"] = None,
    ) -> "capo_grafana.types.associate_license_response.AssociateLicenseResponse":
        """<p>Assigns a Grafana Enterprise license to a workspace. To upgrade, you must use <code>ENTERPRISE</code> for the <code>licenseType</code>, and pass in a valid Grafana Labs token for the <code>grafanaToken</code>. Upgrading to Grafana Enterprise incurs additional fees. For more information, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/upgrade-to-Grafana-Enterprise.html">Upgrade a workspace to Grafana Enterprise</a>.</p>

        Args:
            workspace_id (str): <p>The ID of the workspace to associate the license with.</p>
            license_type (str): <p>The type of license to associate with the workspace.</p> <note> <p> Amazon Managed Grafana workspaces no longer support Grafana Enterprise free trials.</p> </note>
            grafana_token (str, optional): <p>A token from Grafana Labs that ties your Amazon Web Services account with a Grafana Labs account. For more information, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/upgrade-to-Grafana-Enterprise.html#AMG-workspace-register-enterprise">Link your account with Grafana Labs</a>.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.associate_license_request.AssociateLicenseRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.associate_license_response.AssociateLicenseResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.associate_license

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.associate_license.async_associate_license(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_grafana.types.associate_license_response.AssociateLicenseResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.associate_license_response

            return capo_grafana.types.associate_license_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("AssociateLicense", redact_output=_redact_output),
        )
        input_: capo_grafana.types.associate_license_request.AssociateLicenseRequest = {
            "workspace_id": workspace_id,
            "license_type": license_type,
        }
        if grafana_token is not None:
            input_["grafana_token"] = grafana_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_license(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        license_type: "capo_grafana.types.license_type.LicenseType",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.disassociate_license_response.DisassociateLicenseResponse":
        """<p>Removes the Grafana Enterprise license from a workspace.</p>

        Args:
            workspace_id (str): <p>The ID of the workspace to remove the Grafana Enterprise license from.</p>
            license_type (str): <p>The type of license to remove from the workspace.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.disassociate_license_request.DisassociateLicenseRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.disassociate_license_response.DisassociateLicenseResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.disassociate_license

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.disassociate_license.async_disassociate_license(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_grafana.types.disassociate_license_response.DisassociateLicenseResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.disassociate_license_response

            return capo_grafana.types.disassociate_license_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DisassociateLicense", redact_output=_redact_output),
        )
        input_: capo_grafana.types.disassociate_license_request.DisassociateLicenseRequest = {
            "workspace_id": workspace_id,
            "license_type": license_type,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_permissions(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
        user_type: Optional["capo_grafana.types.user_type.UserType"] = None,
        user_id: Optional["capo_grafana.types.sso_id.SsoId"] = None,
        group_id: Optional["capo_grafana.types.sso_id.SsoId"] = None,
    ) -> "capo_grafana.types.list_permissions_response.ListPermissionsResponse":
        """<p>Lists the users and groups who have the Grafana <code>Admin</code> and <code>Editor</code> roles in this workspace. If you use this operation without specifying <code>userId</code> or <code>groupId</code>, the operation returns the roles of all users and groups. If you specify a <code>userId</code> or a <code>groupId</code>, only the roles for that user or group are returned. If you do this, you can specify only one <code>userId</code> or one <code>groupId</code>.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to include in the response.</p>
            next_token (str, optional): <p>The token to use when requesting the next set of results. You received this token from a previous <code>ListPermissions</code> operation.</p>
            user_type (str, optional): <p>(Optional) If you specify <code>SSO_USER</code>, then only the permissions of IAM Identity Center users are returned. If you specify <code>SSO_GROUP</code>, only the permissions of IAM Identity Center groups are returned.</p>
            user_id (str, optional): <p>(Optional) Limits the results to only the user that matches this ID.</p>
            group_id (str, optional): <p>(Optional) Limits the results to only the group that matches this ID.</p>
            workspace_id (str): <p>The ID of the workspace to list permissions for. This parameter is required.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.list_permissions_request.ListPermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.list_permissions_response.ListPermissionsResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.list_permissions

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.list_permissions.async_list_permissions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPermissions")
        )
        input_: capo_grafana.types.list_permissions_request.ListPermissionsRequest = {
            "workspace_id": workspace_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if user_type is not None:
            input_["user_type"] = user_type
        if user_id is not None:
            input_["user_id"] = user_id
        if group_id is not None:
            input_["group_id"] = group_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_permissions(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
        user_type: Optional["capo_grafana.types.user_type.UserType"] = None,
        user_id: Optional["capo_grafana.types.sso_id.SsoId"] = None,
        group_id: Optional["capo_grafana.types.sso_id.SsoId"] = None,
    ) -> "AsyncIterator[capo_grafana.types.permission_entry.PermissionEntry]":
        _token = next_token
        while True:
            _response = await self.list_permissions(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                user_type=user_type,
                user_id=user_id,
                group_id=group_id,
                workspace_id=workspace_id,
            )
            _page = _resolve_path(_response, ("permissions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_permissions(
        self,
        *,
        update_instruction_batch: "capo_grafana.types.update_instruction_batch.UpdateInstructionBatch",
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.update_permissions_response.UpdatePermissionsResponse":
        """<p>Updates which users in a workspace have the Grafana <code>Admin</code> or <code>Editor</code> roles.</p>

        Args:
            update_instruction_batch (list[capo_grafana.types.update_instruction.UpdateInstruction]): <p>An array of structures that contain the permission updates to make.</p>
            workspace_id (str): <p>The ID of the workspace to update.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.update_permissions_request.UpdatePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.update_permissions_response.UpdatePermissionsResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.update_permissions

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.update_permissions.async_update_permissions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePermissions")
        )
        input_: capo_grafana.types.update_permissions_request.UpdatePermissionsRequest = {
            "update_instruction_batch": update_instruction_batch,
            "workspace_id": workspace_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_workspace_service_account(
        self,
        *,
        name: "capo_grafana.types.service_account_name.ServiceAccountName",
        grafana_role: "capo_grafana.types.role.Role",
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.create_workspace_service_account_response.CreateWorkspaceServiceAccountResponse":
        """<p>Creates a service account for the workspace. A service account can be used to call Grafana HTTP APIs, and run automated workloads. After creating the service account with the correct <code>GrafanaRole</code> for your use case, use <code>CreateWorkspaceServiceAccountToken</code> to create a token that can be used to authenticate and authorize Grafana HTTP API calls.</p> <p>You can only create service accounts for workspaces that are compatible with Grafana version 9 and above.</p> <note> <p>For more information about service accounts, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/service-accounts.html">Service accounts</a> in the <i> Amazon Managed Grafana User Guide</i>.</p> <p>For more information about the Grafana HTTP APIs, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/Using-Grafana-APIs.html">Using Grafana HTTP APIs</a> in the <i> Amazon Managed Grafana User Guide</i>.</p> </note>

        Args:
            name (str): <p>A name for the service account. The name must be unique within the workspace, as it determines the ID associated with the service account.</p>
            grafana_role (str): <p>The permission level to use for this service account.</p> <note> <p>For more information about the roles and the permissions each has, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/Grafana-user-roles.html">User roles</a> in the <i> Amazon Managed Grafana User Guide</i>.</p> </note>
            workspace_id (str): <p>The ID of the workspace within which to create the service account.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would cause a service quota to be exceeded.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.create_workspace_service_account_request.CreateWorkspaceServiceAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.create_workspace_service_account_response.CreateWorkspaceServiceAccountResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.create_workspace_service_account

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.create_workspace_service_account.async_create_workspace_service_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateWorkspaceServiceAccount")
        )
        input_: capo_grafana.types.create_workspace_service_account_request.CreateWorkspaceServiceAccountRequest = {
            "name": name,
            "grafana_role": grafana_role,
            "workspace_id": workspace_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workspace_service_account(
        self,
        *,
        service_account_id: str,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.delete_workspace_service_account_response.DeleteWorkspaceServiceAccountResponse":
        """<p>Deletes a workspace service account from the workspace.</p> <p>This will delete any tokens created for the service account, as well. If the tokens are currently in use, the will fail to authenticate / authorize after they are deleted.</p> <p>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.</p>

        Args:
            service_account_id (str): <p>The ID of the service account to delete.</p>
            workspace_id (str): <p>The ID of the workspace where the service account resides.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.delete_workspace_service_account_request.DeleteWorkspaceServiceAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.delete_workspace_service_account_response.DeleteWorkspaceServiceAccountResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.delete_workspace_service_account

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.delete_workspace_service_account.async_delete_workspace_service_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkspaceServiceAccount")
        )
        input_: capo_grafana.types.delete_workspace_service_account_request.DeleteWorkspaceServiceAccountRequest = {
            "service_account_id": service_account_id,
            "workspace_id": workspace_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_workspace_service_accounts(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_grafana.types.list_workspace_service_accounts_response.ListWorkspaceServiceAccountsResponse":
        """<p>Returns a list of service accounts for a workspace.</p> <p>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.</p>

        Args:
            max_results (int, optional): <p>The maximum number of service accounts to include in the results.</p>
            next_token (str, optional): <p>The token for the next set of service accounts to return. (You receive this token from a previous <code>ListWorkspaceServiceAccounts</code> operation.)</p>
            workspace_id (str): <p>The workspace for which to list service accounts.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.list_workspace_service_accounts_request.ListWorkspaceServiceAccountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.list_workspace_service_accounts_response.ListWorkspaceServiceAccountsResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.list_workspace_service_accounts

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.list_workspace_service_accounts.async_list_workspace_service_accounts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkspaceServiceAccounts")
        )
        input_: capo_grafana.types.list_workspace_service_accounts_request.ListWorkspaceServiceAccountsRequest = {
            "workspace_id": workspace_id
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

    async def iter_list_workspace_service_accounts(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_grafana.types.service_account_summary.ServiceAccountSummary]":
        _token = next_token
        while True:
            _response = await self.list_workspace_service_accounts(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                workspace_id=workspace_id,
            )
            _page = _resolve_path(_response, ("service_accounts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_workspace_service_account_token(
        self,
        *,
        name: "capo_grafana.types.service_account_token_name.ServiceAccountTokenName",
        seconds_to_live: int,
        service_account_id: str,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.create_workspace_service_account_token_response.CreateWorkspaceServiceAccountTokenResponse":
        """<p>Creates a token that can be used to authenticate and authorize Grafana HTTP API operations for the given <a href="https://docs.aws.amazon.com/grafana/latest/userguide/service-accounts.html">workspace service account</a>. The service account acts as a user for the API operations, and defines the permissions that are used by the API.</p> <important> <p>When you create the service account token, you will receive a key that is used when calling Grafana APIs. Do not lose this key, as it will not be retrievable again.</p> <p>If you do lose the key, you can delete the token and recreate it to receive a new key. This will disable the initial key.</p> </important> <p>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.</p>

        Args:
            name (str): <p>A name for the token to create.</p>
            seconds_to_live (int): <p>Sets how long the token will be valid, in seconds. You can set the time up to 30 days in the future.</p>
            service_account_id (str): <p>The ID of the service account for which to create a token.</p>
            workspace_id (str): <p>The ID of the workspace the service account resides within.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would cause a service quota to be exceeded.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.create_workspace_service_account_token_request.CreateWorkspaceServiceAccountTokenRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.create_workspace_service_account_token_response.CreateWorkspaceServiceAccountTokenResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.create_workspace_service_account_token

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.create_workspace_service_account_token.async_create_workspace_service_account_token(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_grafana.types.create_workspace_service_account_token_response.CreateWorkspaceServiceAccountTokenResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.create_workspace_service_account_token_response

            return capo_grafana.types.create_workspace_service_account_token_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateWorkspaceServiceAccountToken", redact_output=_redact_output
            ),
        )
        input_: capo_grafana.types.create_workspace_service_account_token_request.CreateWorkspaceServiceAccountTokenRequest = {
            "name": name,
            "seconds_to_live": seconds_to_live,
            "service_account_id": service_account_id,
            "workspace_id": workspace_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workspace_service_account_token(
        self,
        *,
        token_id: str,
        service_account_id: str,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.delete_workspace_service_account_token_response.DeleteWorkspaceServiceAccountTokenResponse":
        """<p>Deletes a token for the workspace service account.</p> <p>This will disable the key associated with the token. If any automation is currently using the key, it will no longer be authenticated or authorized to perform actions with the Grafana HTTP APIs.</p> <p>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.</p>

        Args:
            token_id (str): <p>The ID of the token to delete.</p>
            service_account_id (str): <p>The ID of the service account from which to delete the token.</p>
            workspace_id (str): <p>The ID of the workspace from which to delete the token.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.delete_workspace_service_account_token_request.DeleteWorkspaceServiceAccountTokenRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.delete_workspace_service_account_token_response.DeleteWorkspaceServiceAccountTokenResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.delete_workspace_service_account_token

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.delete_workspace_service_account_token.async_delete_workspace_service_account_token(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkspaceServiceAccountToken")
        )
        input_: capo_grafana.types.delete_workspace_service_account_token_request.DeleteWorkspaceServiceAccountTokenRequest = {
            "token_id": token_id,
            "service_account_id": service_account_id,
            "workspace_id": workspace_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_workspace_service_account_tokens(
        self,
        *,
        service_account_id: str,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_grafana.types.list_workspace_service_account_tokens_response.ListWorkspaceServiceAccountTokensResponse":
        """<p>Returns a list of tokens for a workspace service account.</p> <note> <p>This does not return the key for each token. You cannot access keys after they are created. To create a new key, delete the token and recreate it.</p> </note> <p>Service accounts are only available for workspaces that are compatible with Grafana version 9 and above.</p>

        Args:
            max_results (int, optional): <p>The maximum number of tokens to include in the results.</p>
            next_token (str, optional): <p>The token for the next set of service accounts to return. (You receive this token from a previous <code>ListWorkspaceServiceAccountTokens</code> operation.)</p>
            service_account_id (str): <p>The ID of the service account for which to return tokens.</p>
            workspace_id (str): <p>The ID of the workspace for which to return tokens.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.list_workspace_service_account_tokens_request.ListWorkspaceServiceAccountTokensRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.list_workspace_service_account_tokens_response.ListWorkspaceServiceAccountTokensResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.list_workspace_service_account_tokens

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.list_workspace_service_account_tokens.async_list_workspace_service_account_tokens(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWorkspaceServiceAccountTokens")
        )
        input_: capo_grafana.types.list_workspace_service_account_tokens_request.ListWorkspaceServiceAccountTokensRequest = {
            "service_account_id": service_account_id,
            "workspace_id": workspace_id,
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

    async def iter_list_workspace_service_account_tokens(
        self,
        *,
        service_account_id: str,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_grafana.types.service_account_token_summary.ServiceAccountTokenSummary]":
        _token = next_token
        while True:
            _response = await self.list_workspace_service_account_tokens(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                service_account_id=service_account_id,
                workspace_id=workspace_id,
            )
            _page = _resolve_path(_response, ("service_account_tokens",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_workspace(
        self,
        *,
        account_access_type: "capo_grafana.types.account_access_type.AccountAccessType",
        permission_type: "capo_grafana.types.permission_type.PermissionType",
        authentication_providers: "capo_grafana.types.authentication_providers.AuthenticationProviders",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        client_token: Optional["capo_grafana.types.client_token.ClientToken"] = None,
        organization_role_name: Optional[
            "capo_grafana.types.organization_role_name.OrganizationRoleName"
        ] = None,
        stack_set_name: Optional[
            "capo_grafana.types.stack_set_name.StackSetName"
        ] = None,
        workspace_data_sources: Optional[
            "capo_grafana.types.data_source_types_list.DataSourceTypesList"
        ] = None,
        workspace_description: Optional[
            "capo_grafana.types.description.Description"
        ] = None,
        workspace_name: Optional[
            "capo_grafana.types.workspace_name.WorkspaceName"
        ] = None,
        workspace_notification_destinations: Optional[
            "capo_grafana.types.notification_destinations_list.NotificationDestinationsList"
        ] = None,
        workspace_organizational_units: Optional[
            "capo_grafana.types.organizational_unit_list.OrganizationalUnitList"
        ] = None,
        workspace_role_arn: Optional[
            "capo_grafana.types.iam_role_arn.IamRoleArn"
        ] = None,
        tags: Optional["capo_grafana.types.tag_map.TagMap"] = None,
        vpc_configuration: Optional[
            "capo_grafana.types.vpc_configuration.VpcConfiguration"
        ] = None,
        configuration: Optional[
            "capo_grafana.types.overridable_configuration_json.OverridableConfigurationJson"
        ] = None,
        network_access_control: Optional[
            "capo_grafana.types.network_access_configuration.NetworkAccessConfiguration"
        ] = None,
        grafana_version: Optional[
            "capo_grafana.types.grafana_version.GrafanaVersion"
        ] = None,
        ip_address_type: Optional[
            "capo_grafana.types.ip_address_type.IPAddressType"
        ] = None,
        kms_key_id: Optional["capo_grafana.types.kms_key_id.KmsKeyId"] = None,
    ) -> "capo_grafana.types.create_workspace_response.CreateWorkspaceResponse":
        r"""<p>Creates a <i>workspace</i>. In a workspace, you can create Grafana dashboards and visualizations to analyze your metrics, logs, and traces. You don't have to build, package, or deploy any hardware to run the Grafana server.</p> <p>Don't use <code>CreateWorkspace</code> to modify an existing workspace. Instead, use <a href="https://docs.aws.amazon.com/grafana/latest/APIReference/API_UpdateWorkspace.html">UpdateWorkspace</a>.</p>

        Args:
            account_access_type (str): <p>Specifies whether the workspace can access Amazon Web Services resources in this Amazon Web Services account only, or whether it can also access Amazon Web Services resources in other accounts in the same organization. If you specify <code>ORGANIZATION</code>, you must specify which organizational units the workspace can access in the <code>workspaceOrganizationalUnits</code> parameter.</p>
            client_token (str, optional): <p>A unique, case-sensitive, user-provided identifier to ensure the idempotency of the request.</p>
            organization_role_name (str, optional): <p>The name of an IAM role that already exists to use with Organizations to access Amazon Web Services data sources and notification channels in other accounts in an organization.</p>
            permission_type (str): <p>When creating a workspace through the Amazon Web Services API, CLI or Amazon Web Services CloudFormation, you must manage IAM roles and provision the permissions that the workspace needs to use Amazon Web Services data sources and notification channels.</p> <p>You must also specify a <code>workspaceRoleArn</code> for a role that you will manage for the workspace to use when accessing those datasources and notification channels.</p> <p>The ability for Amazon Managed Grafana to create and update IAM roles on behalf of the user is supported only in the Amazon Managed Grafana console, where this value may be set to <code>SERVICE_MANAGED</code>.</p> <note> <p>Use only the <code>CUSTOMER_MANAGED</code> permission type when creating a workspace with the API, CLI or Amazon Web Services CloudFormation. </p> </note> <p>For more information, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/AMG-manage-permissions.html"> Amazon Managed Grafana permissions and policies for Amazon Web Services data sources and notification channels</a>.</p>
            stack_set_name (str, optional): <p>The name of the CloudFormation stack set to use to generate IAM roles to be used for this workspace.</p>
            workspace_data_sources (list[str], optional): <p>This parameter is for internal use only, and should not be used.</p>
            workspace_description (str, optional): <p>A description for the workspace. This is used only to help you identify this workspace.</p> <p>Pattern: <code>^[\\p{L}\\p{Z}\\p{N}\\p{P}]{0,2048}$</code> </p>
            workspace_name (str, optional): <p>The name for the workspace. It does not have to be unique.</p>
            workspace_notification_destinations (list[str], optional): <p>Specify the Amazon Web Services notification channels that you plan to use in this workspace. Specifying these data sources here enables Amazon Managed Grafana to create IAM roles and permissions that allow Amazon Managed Grafana to use these channels.</p>
            workspace_organizational_units (list[str], optional): <p>Specifies the organizational units that this workspace is allowed to use data sources from, if this workspace is in an account that is part of an organization.</p>
            workspace_role_arn (str, optional): <p>Specified the IAM role that grants permissions to the Amazon Web Services resources that the workspace will view data from, including both data sources and notification channels. You are responsible for managing the permissions for this role as new data sources or notification channels are added. </p>
            authentication_providers (list[str]): <p>Specifies whether this workspace uses SAML 2.0, IAM Identity Center, or both to authenticate users for using the Grafana console within a workspace. For more information, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/authentication-in-AMG.html">User authentication in Amazon Managed Grafana </a>.</p>
            tags (dict[str, str], optional): <p>The list of tags associated with the workspace.</p>
            vpc_configuration (capo_grafana.types.vpc_configuration.VpcConfiguration, optional): <p>The configuration settings for an Amazon VPC that contains data sources for your Grafana workspace to connect to.</p> <note> <p>Connecting to a private VPC is not yet available in the Asia Pacific (Seoul) Region (ap-northeast-2).</p> </note>
            configuration (str, optional): <p>The configuration string for the workspace that you create. For more information about the format and configuration options available, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-workspace.html">Working in your Grafana workspace</a>.</p>
            network_access_control (capo_grafana.types.network_access_configuration.NetworkAccessConfiguration, optional): <p>Configuration for network access to your workspace.</p> <p>When this is configured, only listed IP addresses and VPC endpoints will be able to access your workspace. Standard Grafana authentication and authorization will still be required.</p> <p>If this is not configured, or is removed, then all IP addresses and VPC endpoints will be allowed. Standard Grafana authentication and authorization will still be required.</p>
            grafana_version (str, optional): <p>Specifies the version of Grafana to support in the new workspace. If not specified, defaults to the latest version (for example, 10.4).</p> <p>To get a list of supported versions, use the <code>ListVersions</code> operation.</p>
            ip_address_type (str, optional): <p>Specifies whether the workspace supports IPv4 only, or IPv4 and IPv6. Valid values are <code>IPv4</code> and <code>DualStack</code>. For more information about IP address types, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-nac.html">Network access control</a>.</p>
            kms_key_id (str, optional): <p>The ID or ARN of the Key Management Service key to use for encrypting workspace data.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would cause a service quota to be exceeded.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.create_workspace_request.CreateWorkspaceRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.create_workspace_response.CreateWorkspaceResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.create_workspace

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.create_workspace.async_create_workspace(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_grafana.types.create_workspace_request.CreateWorkspaceRequest",
        ) -> dict[str, Any]:
            import capo_grafana.types.create_workspace_request

            return capo_grafana.types.create_workspace_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_grafana.types.create_workspace_response.CreateWorkspaceResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.create_workspace_response

            return capo_grafana.types.create_workspace_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateWorkspace",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_grafana.types.create_workspace_request.CreateWorkspaceRequest = {
            "account_access_type": account_access_type,
            "permission_type": permission_type,
            "authentication_providers": authentication_providers,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if organization_role_name is not None:
            input_["organization_role_name"] = organization_role_name
        if stack_set_name is not None:
            input_["stack_set_name"] = stack_set_name
        if workspace_data_sources is not None:
            input_["workspace_data_sources"] = workspace_data_sources
        if workspace_description is not None:
            input_["workspace_description"] = workspace_description
        if workspace_name is not None:
            input_["workspace_name"] = workspace_name
        if workspace_notification_destinations is not None:
            input_["workspace_notification_destinations"] = (
                workspace_notification_destinations
            )
        if workspace_organizational_units is not None:
            input_["workspace_organizational_units"] = workspace_organizational_units
        if workspace_role_arn is not None:
            input_["workspace_role_arn"] = workspace_role_arn
        if tags is not None:
            input_["tags"] = tags
        if vpc_configuration is not None:
            input_["vpc_configuration"] = vpc_configuration
        if configuration is not None:
            input_["configuration"] = configuration
        if network_access_control is not None:
            input_["network_access_control"] = network_access_control
        if grafana_version is not None:
            input_["grafana_version"] = grafana_version
        if ip_address_type is not None:
            input_["ip_address_type"] = ip_address_type
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_workspace(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.describe_workspace_response.DescribeWorkspaceResponse":
        """<p>Displays information about one Amazon Managed Grafana workspace.</p>

        Args:
            workspace_id (str): <p>The ID of the workspace to display information about.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.describe_workspace_request.DescribeWorkspaceRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.describe_workspace_response.DescribeWorkspaceResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.describe_workspace

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.describe_workspace.async_describe_workspace(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_grafana.types.describe_workspace_response.DescribeWorkspaceResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.describe_workspace_response

            return capo_grafana.types.describe_workspace_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeWorkspace", redact_output=_redact_output),
        )
        input_: capo_grafana.types.describe_workspace_request.DescribeWorkspaceRequest = {
            "workspace_id": workspace_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_workspace(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        account_access_type: Optional[
            "capo_grafana.types.account_access_type.AccountAccessType"
        ] = None,
        organization_role_name: Optional[
            "capo_grafana.types.organization_role_name.OrganizationRoleName"
        ] = None,
        permission_type: Optional[
            "capo_grafana.types.permission_type.PermissionType"
        ] = None,
        stack_set_name: Optional[
            "capo_grafana.types.stack_set_name.StackSetName"
        ] = None,
        workspace_data_sources: Optional[
            "capo_grafana.types.data_source_types_list.DataSourceTypesList"
        ] = None,
        workspace_description: Optional[
            "capo_grafana.types.description.Description"
        ] = None,
        workspace_name: Optional[
            "capo_grafana.types.workspace_name.WorkspaceName"
        ] = None,
        workspace_notification_destinations: Optional[
            "capo_grafana.types.notification_destinations_list.NotificationDestinationsList"
        ] = None,
        workspace_organizational_units: Optional[
            "capo_grafana.types.organizational_unit_list.OrganizationalUnitList"
        ] = None,
        workspace_role_arn: Optional[
            "capo_grafana.types.iam_role_arn.IamRoleArn"
        ] = None,
        vpc_configuration: Optional[
            "capo_grafana.types.vpc_configuration.VpcConfiguration"
        ] = None,
        remove_vpc_configuration: Optional[bool] = None,
        network_access_control: Optional[
            "capo_grafana.types.network_access_configuration.NetworkAccessConfiguration"
        ] = None,
        remove_network_access_configuration: Optional[bool] = None,
        ip_address_type: Optional[
            "capo_grafana.types.ip_address_type.IPAddressType"
        ] = None,
    ) -> "capo_grafana.types.update_workspace_response.UpdateWorkspaceResponse":
        """<p>Modifies an existing Amazon Managed Grafana workspace. If you use this operation and omit any optional parameters, the existing values of those parameters are not changed.</p> <p>To modify the user authentication methods that the workspace uses, such as SAML or IAM Identity Center, use <a href="https://docs.aws.amazon.com/grafana/latest/APIReference/API_UpdateWorkspaceAuthentication.html">UpdateWorkspaceAuthentication</a>.</p> <p>To modify which users in the workspace have the <code>Admin</code> and <code>Editor</code> Grafana roles, use <a href="https://docs.aws.amazon.com/grafana/latest/APIReference/API_UpdatePermissions.html">UpdatePermissions</a>.</p>

        Args:
            account_access_type (str, optional): <p>Specifies whether the workspace can access Amazon Web Services resources in this Amazon Web Services account only, or whether it can also access Amazon Web Services resources in other accounts in the same organization. If you specify <code>ORGANIZATION</code>, you must specify which organizational units the workspace can access in the <code>workspaceOrganizationalUnits</code> parameter.</p>
            organization_role_name (str, optional): <p>The name of an IAM role that already exists to use to access resources through Organizations. This can only be used with a workspace that has the <code>permissionType</code> set to <code>CUSTOMER_MANAGED</code>.</p>
            permission_type (str, optional): <p>Use this parameter if you want to change a workspace from <code>SERVICE_MANAGED</code> to <code>CUSTOMER_MANAGED</code>. This allows you to manage the permissions that the workspace uses to access datasources and notification channels. If the workspace is in a member Amazon Web Services account of an organization, and that account is not a delegated administrator account, and you want the workspace to access data sources in other Amazon Web Services accounts in the organization, you must choose <code>CUSTOMER_MANAGED</code>.</p> <p>If you specify this as <code>CUSTOMER_MANAGED</code>, you must also specify a <code>workspaceRoleArn</code> that the workspace will use for accessing Amazon Web Services resources.</p> <p>For more information on the role and permissions needed, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/AMG-manage-permissions.html"> Amazon Managed Grafana permissions and policies for Amazon Web Services data sources and notification channels</a> </p> <note> <p>Do not use this to convert a <code>CUSTOMER_MANAGED</code> workspace to <code>SERVICE_MANAGED</code>. Do not include this parameter if you want to leave the workspace as <code>SERVICE_MANAGED</code>.</p> <p>You can convert a <code>CUSTOMER_MANAGED</code> workspace to <code>SERVICE_MANAGED</code> using the Amazon Managed Grafana console. For more information, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/AMG-datasource-and-notification.html">Managing permissions for data sources and notification channels</a>.</p> </note>
            stack_set_name (str, optional): <p>The name of the CloudFormation stack set to use to generate IAM roles to be used for this workspace.</p>
            workspace_data_sources (list[str], optional): <p>This parameter is for internal use only, and should not be used.</p>
            workspace_description (str, optional): <p>A description for the workspace. This is used only to help you identify this workspace.</p>
            workspace_id (str): <p>The ID of the workspace to update.</p>
            workspace_name (str, optional): <p>A new name for the workspace to update.</p>
            workspace_notification_destinations (list[str], optional): <p>Specify the Amazon Web Services notification channels that you plan to use in this workspace. Specifying these data sources here enables Amazon Managed Grafana to create IAM roles and permissions that allow Amazon Managed Grafana to use these channels.</p>
            workspace_organizational_units (list[str], optional): <p>Specifies the organizational units that this workspace is allowed to use data sources from, if this workspace is in an account that is part of an organization.</p>
            workspace_role_arn (str, optional): <p>Specifies an IAM role that grants permissions to Amazon Web Services resources that the workspace accesses, such as data sources and notification channels. If this workspace has <code>permissionType</code> <code>CUSTOMER_MANAGED</code>, then this role is required.</p>
            vpc_configuration (capo_grafana.types.vpc_configuration.VpcConfiguration, optional): <p>The configuration settings for an Amazon VPC that contains data sources for your Grafana workspace to connect to.</p>
            remove_vpc_configuration (bool, optional): <p>Whether to remove the VPC configuration from the workspace.</p> <p>Setting this to <code>true</code> and providing a <code>vpcConfiguration</code> to set will return an error.</p>
            network_access_control (capo_grafana.types.network_access_configuration.NetworkAccessConfiguration, optional): <p>The configuration settings for network access to your workspace.</p> <p>When this is configured, only listed IP addresses and VPC endpoints will be able to access your workspace. Standard Grafana authentication and authorization will still be required.</p> <p>If this is not configured, or is removed, then all IP addresses and VPC endpoints will be allowed. Standard Grafana authentication and authorization will still be required.</p>
            remove_network_access_configuration (bool, optional): <p>Whether to remove the network access configuration from the workspace.</p> <p>Setting this to <code>true</code> and providing a <code>networkAccessControl</code> to set will return an error.</p> <p>If you remove this configuration by setting this to <code>true</code>, then all IP addresses and VPC endpoints will be allowed. Standard Grafana authentication and authorization will still be required.</p>
            ip_address_type (str, optional): <p>Specifies whether the workspace supports IPv4 only, or IPv4 and IPv6. Valid values are <code>IPv4</code> and <code>DualStack</code>. For more information about IP address types, see <a href="https://docs.aws.amazon.com/grafana/latest/userguide/AMG-configure-nac.html">Network access control</a>.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.update_workspace_request.UpdateWorkspaceRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.update_workspace_response.UpdateWorkspaceResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.update_workspace

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.update_workspace.async_update_workspace(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_grafana.types.update_workspace_request.UpdateWorkspaceRequest",
        ) -> dict[str, Any]:
            import capo_grafana.types.update_workspace_request

            return capo_grafana.types.update_workspace_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_grafana.types.update_workspace_response.UpdateWorkspaceResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.update_workspace_response

            return capo_grafana.types.update_workspace_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateWorkspace",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_grafana.types.update_workspace_request.UpdateWorkspaceRequest = {
            "workspace_id": workspace_id
        }
        if account_access_type is not None:
            input_["account_access_type"] = account_access_type
        if organization_role_name is not None:
            input_["organization_role_name"] = organization_role_name
        if permission_type is not None:
            input_["permission_type"] = permission_type
        if stack_set_name is not None:
            input_["stack_set_name"] = stack_set_name
        if workspace_data_sources is not None:
            input_["workspace_data_sources"] = workspace_data_sources
        if workspace_description is not None:
            input_["workspace_description"] = workspace_description
        if workspace_name is not None:
            input_["workspace_name"] = workspace_name
        if workspace_notification_destinations is not None:
            input_["workspace_notification_destinations"] = (
                workspace_notification_destinations
            )
        if workspace_organizational_units is not None:
            input_["workspace_organizational_units"] = workspace_organizational_units
        if workspace_role_arn is not None:
            input_["workspace_role_arn"] = workspace_role_arn
        if vpc_configuration is not None:
            input_["vpc_configuration"] = vpc_configuration
        if remove_vpc_configuration is not None:
            input_["remove_vpc_configuration"] = remove_vpc_configuration
        if network_access_control is not None:
            input_["network_access_control"] = network_access_control
        if remove_network_access_configuration is not None:
            input_["remove_network_access_configuration"] = (
                remove_network_access_configuration
            )
        if ip_address_type is not None:
            input_["ip_address_type"] = ip_address_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workspace(
        self,
        *,
        workspace_id: "capo_grafana.types.workspace_id.WorkspaceId",
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
    ) -> "capo_grafana.types.delete_workspace_response.DeleteWorkspaceResponse":
        """<p>Deletes an Amazon Managed Grafana workspace.</p>

        Args:
            workspace_id (str): <p>The ID of the workspace to delete.</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.conflict_exception.ConflictException: <p>A resource was in an inconsistent state during an update or a deletion.</p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.validation_exception.ValidationException: <p>The value of a parameter in the request caused an error.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.delete_workspace_request.DeleteWorkspaceRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.delete_workspace_response.DeleteWorkspaceResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.delete_workspace

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.delete_workspace.async_delete_workspace(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_grafana.types.delete_workspace_response.DeleteWorkspaceResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.delete_workspace_response

            return capo_grafana.types.delete_workspace_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteWorkspace", redact_output=_redact_output),
        )
        input_: capo_grafana.types.delete_workspace_request.DeleteWorkspaceRequest = {
            "workspace_id": workspace_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_workspaces(
        self,
        *,
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_grafana.types.list_workspaces_response.ListWorkspacesResponse":
        """<p>Returns a list of Amazon Managed Grafana workspaces in the account, with some information about each workspace. For more complete information about one workspace, use <a href="https://docs.aws.amazon.com/grafana/latest/APIReference/API_DescribeWorkspace.html">DescribeWorkspace</a>.</p>

        Args:
            max_results (int, optional): <p>The maximum number of workspaces to include in the results.</p>
            next_token (str, optional): <p>The token for the next set of workspaces to return. (You receive this token from a previous <code>ListWorkspaces</code> operation.)</p>

        Raises:
            capo_grafana.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. </p>
            capo_grafana.errors.internal_server_exception.InternalServerException: <p>Unexpected error while processing the request. Retry the request.</p>
            capo_grafana.errors.throttling_exception.ThrottlingException: <p>The request was denied because of request throttling. Retry the request.</p>
            capo_grafana.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_grafana.types.list_workspaces_request.ListWorkspacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_grafana.types.list_workspaces_response.ListWorkspacesResponse"
        ]:
            import capo_grafana._operations.aws_grafana_control_plane.list_workspaces

            (
                output,
                http_response,
            ) = await capo_grafana._operations.aws_grafana_control_plane.list_workspaces.async_list_workspaces(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_grafana.types.list_workspaces_response.ListWorkspacesResponse",
        ) -> dict[str, Any]:
            import capo_grafana.types.list_workspaces_response

            return capo_grafana.types.list_workspaces_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListWorkspaces", redact_output=_redact_output),
        )
        input_: capo_grafana.types.list_workspaces_request.ListWorkspacesRequest = {}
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

    async def iter_list_workspaces(
        self,
        *,
        config_overrides: Optional[AsyncgrafanaClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_grafana.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_grafana.types.workspace_summary.WorkspaceSummary]":
        _token = next_token
        while True:
            _response = await self.list_workspaces(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("workspaces",))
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
