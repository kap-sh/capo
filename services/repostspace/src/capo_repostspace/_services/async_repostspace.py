"""Generated from Smithy shape ``com.amazonaws.repostspace#RepostSpace``."""

import random
import time
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_repostspace._auth._signers
import capo_repostspace._auth._sigv4
from capo_repostspace._async import anysleep
from capo_repostspace._auth._identity import Credentials
from capo_repostspace._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_repostspace._auth._zapros_handler import AuthMiddleware
from capo_repostspace._pagination import resolve_path as _resolve_path
from capo_repostspace._services._aws_config import aaws_config
from capo_repostspace._services._pipeline import (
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
from capo_repostspace._waiters import path_matches
from capo_repostspace.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_repostspace.types.accessor_id_list
    import capo_repostspace.types.admin_id
    import capo_repostspace.types.arn
    import capo_repostspace.types.batch_add_channel_role_to_accessors_input
    import capo_repostspace.types.batch_add_channel_role_to_accessors_output
    import capo_repostspace.types.batch_add_role_input
    import capo_repostspace.types.batch_add_role_output
    import capo_repostspace.types.batch_remove_channel_role_from_accessors_input
    import capo_repostspace.types.batch_remove_channel_role_from_accessors_output
    import capo_repostspace.types.batch_remove_role_input
    import capo_repostspace.types.batch_remove_role_output
    import capo_repostspace.types.channel_data
    import capo_repostspace.types.channel_description
    import capo_repostspace.types.channel_id
    import capo_repostspace.types.channel_name
    import capo_repostspace.types.channel_role
    import capo_repostspace.types.create_channel_input
    import capo_repostspace.types.create_channel_output
    import capo_repostspace.types.create_space_input
    import capo_repostspace.types.create_space_output
    import capo_repostspace.types.delete_space_input
    import capo_repostspace.types.deregister_admin_input
    import capo_repostspace.types.get_channel_input
    import capo_repostspace.types.get_channel_output
    import capo_repostspace.types.get_space_input
    import capo_repostspace.types.get_space_output
    import capo_repostspace.types.invite_body
    import capo_repostspace.types.invite_title
    import capo_repostspace.types.kms_key
    import capo_repostspace.types.list_channels_input
    import capo_repostspace.types.list_channels_limit
    import capo_repostspace.types.list_channels_output
    import capo_repostspace.types.list_spaces_input
    import capo_repostspace.types.list_spaces_limit
    import capo_repostspace.types.list_spaces_output
    import capo_repostspace.types.list_tags_for_resource_request
    import capo_repostspace.types.list_tags_for_resource_response
    import capo_repostspace.types.register_admin_input
    import capo_repostspace.types.role
    import capo_repostspace.types.send_invites_input
    import capo_repostspace.types.space_data
    import capo_repostspace.types.space_description
    import capo_repostspace.types.space_id
    import capo_repostspace.types.space_name
    import capo_repostspace.types.space_subdomain
    import capo_repostspace.types.supported_email_domains_parameters
    import capo_repostspace.types.tag_key_list
    import capo_repostspace.types.tag_resource_request
    import capo_repostspace.types.tag_resource_response
    import capo_repostspace.types.tags
    import capo_repostspace.types.tier_level
    import capo_repostspace.types.untag_resource_request
    import capo_repostspace.types.untag_resource_response
    import capo_repostspace.types.update_channel_input
    import capo_repostspace.types.update_channel_output
    import capo_repostspace.types.update_space_input


class AsyncrepostspaceClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncrepostspaceClient:
    """A client for the ``repostspace`` service.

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
        self._config = AsyncrepostspaceClientConfig(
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

    def operation_options(
        self,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncrepostspaceClientConfig = config_overrides or {}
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

    async def batch_add_channel_role_to_accessors(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        channel_id: "capo_repostspace.types.channel_id.ChannelId",
        accessor_ids: "capo_repostspace.types.accessor_id_list.AccessorIdList",
        channel_role: "capo_repostspace.types.channel_role.ChannelRole",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.batch_add_channel_role_to_accessors_output.BatchAddChannelRoleToAccessorsOutput":
        """<p>Add role to multiple users or groups in a private re:Post channel.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            channel_id (str): <p>The unique ID of the private re:Post channel.</p>
            accessor_ids (list[str]): <p>The user or group identifiers to add the role to.</p>
            channel_role (capo_repostspace.types.channel_role.ChannelRole): <p>The channel role to add to the users or groups.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            BatchAddChannelRoleToAccessors

            >>> await client.batch_add_channel_role_to_accessors(space_id='SP1234567890abcdefghijkl', channel_id='WS1234567890abcdefghijkl', accessor_ids=['12345678-1234-1234-1234-1234567890ab'], channel_role='MODERATOR')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.batch_add_channel_role_to_accessors_input.BatchAddChannelRoleToAccessorsInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.batch_add_channel_role_to_accessors_output.BatchAddChannelRoleToAccessorsOutput"
        ]:
            import capo_repostspace._operations.repost_space.batch_add_channel_role_to_accessors

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.batch_add_channel_role_to_accessors.async_batch_add_channel_role_to_accessors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("BatchAddChannelRoleToAccessors")
        )
        input_: capo_repostspace.types.batch_add_channel_role_to_accessors_input.BatchAddChannelRoleToAccessorsInput = {
            "space_id": space_id,
            "channel_id": channel_id,
            "accessor_ids": accessor_ids,
            "channel_role": channel_role,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_add_role(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        accessor_ids: "capo_repostspace.types.accessor_id_list.AccessorIdList",
        role: "capo_repostspace.types.role.Role",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.batch_add_role_output.BatchAddRoleOutput":
        """<p>Add a role to multiple users or groups in a private re:Post.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            accessor_ids (list[str]): <p>The user or group accessor identifiers to add the role to.</p>
            role (capo_repostspace.types.role.Role): <p>The role to add to the users or groups.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            BatchAddRole

            >>> await client.batch_add_role(space_id='SP1234567890abcdefghijkl', accessor_ids=['12345678-1234-1234-1234-1234567890ab'], role='EXPERT')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.batch_add_role_input.BatchAddRoleInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.batch_add_role_output.BatchAddRoleOutput"
        ]:
            import capo_repostspace._operations.repost_space.batch_add_role

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.batch_add_role.async_batch_add_role(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("BatchAddRole")
        )
        input_: capo_repostspace.types.batch_add_role_input.BatchAddRoleInput = {
            "space_id": space_id,
            "accessor_ids": accessor_ids,
            "role": role,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_remove_channel_role_from_accessors(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        channel_id: "capo_repostspace.types.channel_id.ChannelId",
        accessor_ids: "capo_repostspace.types.accessor_id_list.AccessorIdList",
        channel_role: "capo_repostspace.types.channel_role.ChannelRole",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.batch_remove_channel_role_from_accessors_output.BatchRemoveChannelRoleFromAccessorsOutput":
        """<p>Remove a role from multiple users or groups in a private re:Post channel.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            channel_id (str): <p>The unique ID of the private re:Post channel.</p>
            accessor_ids (list[str]): <p>The users or groups identifiers to remove the role from.</p>
            channel_role (capo_repostspace.types.channel_role.ChannelRole): <p>The channel role to remove from the users or groups.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            BatchRemoveChannelRoleFromAccessors

            >>> await client.batch_remove_channel_role_from_accessors(space_id='SP1234567890abcdefghijkl', channel_id='WS1234567890abcdefghijkl', accessor_ids=['12345678-1234-1234-1234-1234567890ab'], channel_role='MODERATOR')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.batch_remove_channel_role_from_accessors_input.BatchRemoveChannelRoleFromAccessorsInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.batch_remove_channel_role_from_accessors_output.BatchRemoveChannelRoleFromAccessorsOutput"
        ]:
            import capo_repostspace._operations.repost_space.batch_remove_channel_role_from_accessors

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.batch_remove_channel_role_from_accessors.async_batch_remove_channel_role_from_accessors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("BatchRemoveChannelRoleFromAccessors")
        )
        input_: capo_repostspace.types.batch_remove_channel_role_from_accessors_input.BatchRemoveChannelRoleFromAccessorsInput = {
            "space_id": space_id,
            "channel_id": channel_id,
            "accessor_ids": accessor_ids,
            "channel_role": channel_role,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_remove_role(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        accessor_ids: "capo_repostspace.types.accessor_id_list.AccessorIdList",
        role: "capo_repostspace.types.role.Role",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.batch_remove_role_output.BatchRemoveRoleOutput":
        """<p>Remove a role from multiple users or groups in a private re:Post.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            accessor_ids (list[str]): <p>The user or group accessor identifiers to remove the role from.</p>
            role (capo_repostspace.types.role.Role): <p>The role to remove from the users or groups.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            BatchRemoveRole

            >>> await client.batch_remove_role(space_id='SP1234567890abcdefghijkl', accessor_ids=['12345678-1234-1234-1234-1234567890ab'], role='EXPERT')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.batch_remove_role_input.BatchRemoveRoleInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.batch_remove_role_output.BatchRemoveRoleOutput"
        ]:
            import capo_repostspace._operations.repost_space.batch_remove_role

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.batch_remove_role.async_batch_remove_role(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("BatchRemoveRole")
        )
        input_: capo_repostspace.types.batch_remove_role_input.BatchRemoveRoleInput = {
            "space_id": space_id,
            "accessor_ids": accessor_ids,
            "role": role,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_channel(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        channel_name: "capo_repostspace.types.channel_name.ChannelName",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        channel_description: Optional[
            "capo_repostspace.types.channel_description.ChannelDescription"
        ] = None,
    ) -> "capo_repostspace.types.create_channel_output.CreateChannelOutput":
        """<p>Creates a channel in an AWS re:Post Private private re:Post.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            channel_name (str): <p>The name for the channel. This must be unique per private re:Post.</p>
            channel_description (str, optional): <p>A description for the channel. This is used only to help you identify this channel.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Request would cause a service quota to be exceeded.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            CreateChannel

            >>> await client.create_channel(space_id='SP1234567890abcdefghijkl', channel_name='My First Channel', channel_description='Useful channel description')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.create_channel_input.CreateChannelInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.create_channel_output.CreateChannelOutput"
        ]:
            import capo_repostspace._operations.repost_space.create_channel

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.create_channel.async_create_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_repostspace.types.create_channel_input.CreateChannelInput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.create_channel_input

            return capo_repostspace.types.create_channel_input.redact_sensitive(input_)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("CreateChannel", redact_input=_redact_input),
        )
        input_: capo_repostspace.types.create_channel_input.CreateChannelInput = {
            "space_id": space_id,
            "channel_name": channel_name,
        }
        if channel_description is not None:
            input_["channel_description"] = channel_description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_space(
        self,
        name: "capo_repostspace.types.space_name.SpaceName",
        subdomain: "capo_repostspace.types.space_subdomain.SpaceSubdomain",
        tier: "capo_repostspace.types.tier_level.TierLevel",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        description: Optional[
            "capo_repostspace.types.space_description.SpaceDescription"
        ] = None,
        user_kms_key: Optional["capo_repostspace.types.kms_key.KMSKey"] = None,
        tags: Optional["capo_repostspace.types.tags.Tags"] = None,
        role_arn: Optional["capo_repostspace.types.arn.Arn"] = None,
        supported_email_domains: Optional[
            "capo_repostspace.types.supported_email_domains_parameters.SupportedEmailDomainsParameters"
        ] = None,
    ) -> "capo_repostspace.types.create_space_output.CreateSpaceOutput":
        """<p>Creates an AWS re:Post Private private re:Post.</p>

        Args:
            name (str): <p>The name for the private re:Post. This must be unique in your account.</p>
            subdomain (str): <p>The subdomain that you use to access your AWS re:Post Private private re:Post. All custom subdomains must be approved by AWS before use. In addition to your custom subdomain, all private re:Posts are issued an AWS generated subdomain for immediate use.</p>
            tier (capo_repostspace.types.tier_level.TierLevel): <p>The pricing tier for the private re:Post.</p>
            description (str, optional): <p>A description for the private re:Post. This is used only to help you identify this private re:Post.</p>
            user_kms_key (str, optional): <p>The AWS KMS key ARN that’s used for the AWS KMS encryption. If you don't provide a key, your data is encrypted by default with a key that AWS owns and manages for you.</p>
            tags (dict[str, str], optional): <p>The list of tags associated with the private re:Post.</p>
            role_arn (str, optional): <p>The IAM role that grants permissions to the private re:Post to convert unanswered questions into AWS support tickets.</p>
            supported_email_domains (capo_repostspace.types.supported_email_domains_parameters.SupportedEmailDomainsParameters, optional): <p/>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Request would cause a service quota to be exceeded.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.create_space_input.CreateSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.create_space_output.CreateSpaceOutput"
        ]:
            import capo_repostspace._operations.repost_space.create_space

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.create_space.async_create_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_repostspace.types.create_space_input.CreateSpaceInput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.create_space_input

            return capo_repostspace.types.create_space_input.redact_sensitive(input_)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("CreateSpace", redact_input=_redact_input),
        )
        input_: capo_repostspace.types.create_space_input.CreateSpaceInput = {
            "name": name,
            "subdomain": subdomain,
            "tier": tier,
        }
        if description is not None:
            input_["description"] = description
        if user_kms_key is not None:
            input_["user_kms_key"] = user_kms_key
        if tags is not None:
            input_["tags"] = tags
        if role_arn is not None:
            input_["role_arn"] = role_arn
        if supported_email_domains is not None:
            input_["supported_email_domains"] = supported_email_domains

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_space(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> None:
        """<p>Deletes an AWS re:Post Private private re:Post.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.delete_space_input.DeleteSpaceInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_repostspace._operations.repost_space.delete_space

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.delete_space.async_delete_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("DeleteSpace")
        )
        input_: capo_repostspace.types.delete_space_input.DeleteSpaceInput = {
            "space_id": space_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deregister_admin(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        admin_id: "capo_repostspace.types.admin_id.AdminId",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> None:
        """<p>Removes the user or group from the list of administrators of the private re:Post.</p>

        Args:
            space_id (str): <p>The ID of the private re:Post to remove the admin from.</p>
            admin_id (str): <p>The ID of the admin to remove.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.deregister_admin_input.DeregisterAdminInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_repostspace._operations.repost_space.deregister_admin

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.deregister_admin.async_deregister_admin(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("DeregisterAdmin")
        )
        input_: capo_repostspace.types.deregister_admin_input.DeregisterAdminInput = {
            "space_id": space_id,
            "admin_id": admin_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_channel(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        channel_id: "capo_repostspace.types.channel_id.ChannelId",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.get_channel_output.GetChannelOutput":
        """<p>Displays information about a channel in a private re:Post.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            channel_id (str): <p>The unique ID of the private re:Post channel.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            GetChannel

            >>> await client.get_channel(space_id='SP1234567890abcdefghijkl', channel_id='WS1234567890abcdefghijkl')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.get_channel_input.GetChannelInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.get_channel_output.GetChannelOutput"
        ]:
            import capo_repostspace._operations.repost_space.get_channel

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.get_channel.async_get_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_repostspace.types.get_channel_output.GetChannelOutput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.get_channel_output

            return capo_repostspace.types.get_channel_output.redact_sensitive(output)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("GetChannel", redact_output=_redact_output),
        )
        input_: capo_repostspace.types.get_channel_input.GetChannelInput = {
            "space_id": space_id,
            "channel_id": channel_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_channel_created(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        channel_id: "capo_repostspace.types.channel_id.ChannelId",
        *,
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.get_channel_output.GetChannelOutput":
        """Wait for channel_created.

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            channel_id (str): <p>The unique ID of the private re:Post channel.</p>
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_repostspace.types.get_channel_output.GetChannelOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_channel(  # noqa: F841
                    space_id=space_id,
                    channel_id=channel_id,
                    config_overrides=config_overrides,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("channel_status", op_output), "stringEquals", "CREATED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("channel_status", op_output),
                "stringEquals",
                "CREATE_FAILED",
            ):
                raise WaiterFailedError(
                    "channel_created",
                    "output channelStatus stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("channel_status", op_output), "stringEquals", "CREATING"
            ):
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("channel_created", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_channel_deleted(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        channel_id: "capo_repostspace.types.channel_id.ChannelId",
        *,
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.get_channel_output.GetChannelOutput | ServiceError":
        """Wait for channel_deleted.

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            channel_id (str): <p>The unique ID of the private re:Post channel.</p>
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_repostspace.types.get_channel_output.GetChannelOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_channel(  # noqa: F841
                    space_id=space_id,
                    channel_id=channel_id,
                    config_overrides=config_overrides,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("channel_status", op_output), "stringEquals", "DELETED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("channel_status", op_output),
                "stringEquals",
                "DELETE_FAILED",
            ):
                raise WaiterFailedError(
                    "channel_deleted",
                    "output channelStatus stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("channel_status", op_output), "stringEquals", "DELETING"
            ):
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("channel_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_space(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.get_space_output.GetSpaceOutput":
        """<p>Displays information about the AWS re:Post Private private re:Post.</p>

        Args:
            space_id (str): <p>The ID of the private re:Post.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.get_space_input.GetSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.get_space_output.GetSpaceOutput"
        ]:
            import capo_repostspace._operations.repost_space.get_space

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.get_space.async_get_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_repostspace.types.get_space_output.GetSpaceOutput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.get_space_output

            return capo_repostspace.types.get_space_output.redact_sensitive(output)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("GetSpace", redact_output=_redact_output)
        )
        input_: capo_repostspace.types.get_space_input.GetSpaceInput = {
            "space_id": space_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_space_created(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        *,
        max_wait_time: float,
        min_delay: float = 300,
        max_delay: float = 7200,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.get_space_output.GetSpaceOutput":
        """Wait for space_created.

        Args:
            space_id (str): <p>The ID of the private re:Post.</p>
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_repostspace.types.get_space_output.GetSpaceOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_space(  # noqa: F841
                    space_id=space_id, config_overrides=config_overrides
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "space_created",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATING"
            ):
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("space_created", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_space_deleted(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        *,
        max_wait_time: float,
        min_delay: float = 300,
        max_delay: float = 7200,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.get_space_output.GetSpaceOutput | ServiceError":
        """Wait for space_deleted.

        Args:
            space_id (str): <p>The ID of the private re:Post.</p>
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_repostspace.types.get_space_output.GetSpaceOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_space(  # noqa: F841
                    space_id=space_id, config_overrides=config_overrides
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "space_deleted",
                    "output status stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETING"
            ):
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("space_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def list_channels(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[
            "capo_repostspace.types.list_channels_limit.ListChannelsLimit"
        ] = None,
    ) -> "capo_repostspace.types.list_channels_output.ListChannelsOutput":
        """<p>Returns the list of channel within a private re:Post with some information about each channel.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            next_token (str, optional): <p>The token for the next set of channel to return. You receive this token from a previous ListChannels operation.</p>
            max_results (int, optional): <p>The maximum number of channels to include in the results.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            ListChannels

            >>> await client.list_channels(space_id='SP1234567890abcdefghijkl')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.list_channels_input.ListChannelsInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.list_channels_output.ListChannelsOutput"
        ]:
            import capo_repostspace._operations.repost_space.list_channels

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.list_channels.async_list_channels(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_repostspace.types.list_channels_output.ListChannelsOutput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.list_channels_output

            return capo_repostspace.types.list_channels_output.redact_sensitive(output)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("ListChannels", redact_output=_redact_output),
        )
        input_: capo_repostspace.types.list_channels_input.ListChannelsInput = {
            "space_id": space_id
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

    async def iter_list_channels(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[
            "capo_repostspace.types.list_channels_limit.ListChannelsLimit"
        ] = None,
    ) -> "AsyncIterator[capo_repostspace.types.channel_data.ChannelData]":
        _token = next_token
        while True:
            _response = await self.list_channels(
                space_id=space_id,
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("channels",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_spaces(
        self,
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[
            "capo_repostspace.types.list_spaces_limit.ListSpacesLimit"
        ] = None,
    ) -> "capo_repostspace.types.list_spaces_output.ListSpacesOutput":
        """<p>Returns a list of AWS re:Post Private private re:Posts in the account with some information about each private re:Post.</p>

        Args:
            next_token (str, optional): <p>The token for the next set of private re:Posts to return. You receive this token from a previous ListSpaces operation.</p>
            max_results (int, optional): <p>The maximum number of private re:Posts to include in the results.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.list_spaces_input.ListSpacesInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.list_spaces_output.ListSpacesOutput"
        ]:
            import capo_repostspace._operations.repost_space.list_spaces

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.list_spaces.async_list_spaces(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_repostspace.types.list_spaces_output.ListSpacesOutput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.list_spaces_output

            return capo_repostspace.types.list_spaces_output.redact_sensitive(output)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("ListSpaces", redact_output=_redact_output),
        )
        input_: capo_repostspace.types.list_spaces_input.ListSpacesInput = {}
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

    async def iter_list_spaces(
        self,
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[
            "capo_repostspace.types.list_spaces_limit.ListSpacesLimit"
        ] = None,
    ) -> "AsyncIterator[capo_repostspace.types.space_data.SpaceData]":
        _token = next_token
        while True:
            _response = await self.list_spaces(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("spaces",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        resource_arn: "capo_repostspace.types.arn.Arn",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Returns the tags that are associated with the AWS re:Post Private resource specified by the resourceArn. The only resource that can be tagged is a private re:Post.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource that the tags are associated with.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_repostspace._operations.repost_space.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_repostspace.types.list_tags_for_resource_response.ListTagsForResourceResponse",
        ) -> dict[str, Any]:
            import capo_repostspace.types.list_tags_for_resource_response

            return (
                capo_repostspace.types.list_tags_for_resource_response.redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("ListTagsForResource", redact_output=_redact_output),
        )
        input_: capo_repostspace.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def register_admin(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        admin_id: "capo_repostspace.types.admin_id.AdminId",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> None:
        """<p>Adds a user or group to the list of administrators of the private re:Post.</p>

        Args:
            space_id (str): <p>The ID of the private re:Post.</p>
            admin_id (str): <p>The ID of the administrator.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.register_admin_input.RegisterAdminInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_repostspace._operations.repost_space.register_admin

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.register_admin.async_register_admin(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("RegisterAdmin")
        )
        input_: capo_repostspace.types.register_admin_input.RegisterAdminInput = {
            "space_id": space_id,
            "admin_id": admin_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def send_invites(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        accessor_ids: "capo_repostspace.types.accessor_id_list.AccessorIdList",
        title: "capo_repostspace.types.invite_title.InviteTitle",
        body: "capo_repostspace.types.invite_body.InviteBody",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> None:
        """<p>Sends an invitation email to selected users and groups.</p>

        Args:
            space_id (str): <p>The ID of the private re:Post.</p>
            accessor_ids (list[str]): <p>The array of identifiers for the users and groups.</p>
            title (str): <p>The title of the invite.</p>
            body (str): <p>The body of the invite.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.send_invites_input.SendInvitesInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_repostspace._operations.repost_space.send_invites

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.send_invites.async_send_invites(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_repostspace.types.send_invites_input.SendInvitesInput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.send_invites_input

            return capo_repostspace.types.send_invites_input.redact_sensitive(input_)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("SendInvites", redact_input=_redact_input),
        )
        input_: capo_repostspace.types.send_invites_input.SendInvitesInput = {
            "space_id": space_id,
            "accessor_ids": accessor_ids,
            "title": title,
            "body": body,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        resource_arn: "capo_repostspace.types.arn.Arn",
        tags: "capo_repostspace.types.tags.Tags",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.tag_resource_response.TagResourceResponse":
        """<p>Associates tags with an AWS re:Post Private resource. Currently, the only resource that can be tagged is the private re:Post. If you specify a new tag key for the resource, the tag is appended to the list of tags that are associated with the resource. If you specify a tag key that’s already associated with the resource, the new tag value that you specify replaces the previous value for that tag.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource that the tag is associated with.</p>
            tags (dict[str, str]): <p>The list of tag keys and values that must be associated with the resource. You can associate tag keys only, tags (key and values) only, or a combination of tag keys and tags.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_repostspace._operations.repost_space.tag_resource

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_repostspace.types.tag_resource_request.TagResourceRequest",
        ) -> dict[str, Any]:
            import capo_repostspace.types.tag_resource_request

            return capo_repostspace.types.tag_resource_request.redact_sensitive(input_)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("TagResource", redact_input=_redact_input),
        )
        input_: capo_repostspace.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_repostspace.types.arn.Arn",
        tag_keys: "capo_repostspace.types.tag_key_list.TagKeyList",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
    ) -> "capo_repostspace.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes the association of the tag with the AWS re:Post Private resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource.</p>
            tag_keys (list[str]): <p>The key values of the tag.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_repostspace._operations.repost_space.untag_resource

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_repostspace.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_channel(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        channel_id: "capo_repostspace.types.channel_id.ChannelId",
        channel_name: "capo_repostspace.types.channel_name.ChannelName",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        channel_description: Optional[
            "capo_repostspace.types.channel_description.ChannelDescription"
        ] = None,
    ) -> "capo_repostspace.types.update_channel_output.UpdateChannelOutput":
        """<p>Modifies an existing channel.</p>

        Args:
            space_id (str): <p>The unique ID of the private re:Post.</p>
            channel_id (str): <p>The unique ID of the private re:Post channel.</p>
            channel_name (str): <p>The name for the channel. This must be unique per private re:Post.</p>
            channel_description (str, optional): <p>A description for the channel. This is used only to help you identify this channel.</p>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            UpdateChannel

            >>> await client.update_channel(space_id='SP1234567890abcdefghijkl', channel_id='WS1234567890abcdefghijkl', channel_name='Better Channel', channel_description='Better channel description')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.update_channel_input.UpdateChannelInput]",
        ) -> AsyncOperationResponse[
            "capo_repostspace.types.update_channel_output.UpdateChannelOutput"
        ]:
            import capo_repostspace._operations.repost_space.update_channel

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.update_channel.async_update_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_repostspace.types.update_channel_input.UpdateChannelInput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.update_channel_input

            return capo_repostspace.types.update_channel_input.redact_sensitive(input_)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("UpdateChannel", redact_input=_redact_input),
        )
        input_: capo_repostspace.types.update_channel_input.UpdateChannelInput = {
            "space_id": space_id,
            "channel_id": channel_id,
            "channel_name": channel_name,
        }
        if channel_description is not None:
            input_["channel_description"] = channel_description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_space(
        self,
        space_id: "capo_repostspace.types.space_id.SpaceId",
        *,
        config_overrides: Optional[AsyncrepostspaceClientConfig] = None,
        description: Optional[
            "capo_repostspace.types.space_description.SpaceDescription"
        ] = None,
        tier: Optional["capo_repostspace.types.tier_level.TierLevel"] = None,
        role_arn: Optional["capo_repostspace.types.arn.Arn"] = None,
        supported_email_domains: Optional[
            "capo_repostspace.types.supported_email_domains_parameters.SupportedEmailDomainsParameters"
        ] = None,
    ) -> None:
        """<p>Modifies an existing AWS re:Post Private private re:Post.</p>

        Args:
            space_id (str): <p>The unique ID of this private re:Post.</p>
            description (str, optional): <p>A description for the private re:Post. This is used only to help you identify this private re:Post.</p>
            tier (capo_repostspace.types.tier_level.TierLevel, optional): <p>The pricing tier of this private re:Post.</p>
            role_arn (str, optional): <p>The IAM role that grants permissions to the private re:Post to convert unanswered questions into AWS support tickets.</p>
            supported_email_domains (capo_repostspace.types.supported_email_domains_parameters.SupportedEmailDomainsParameters, optional): <p/>

        Raises:
            capo_repostspace.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_repostspace.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_repostspace.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_repostspace.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_repostspace.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_repostspace.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_repostspace.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_repostspace.types.update_space_input.UpdateSpaceInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_repostspace._operations.repost_space.update_space

            (
                output,
                http_response,
            ) = await capo_repostspace._operations.repost_space.update_space.async_update_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_repostspace.types.update_space_input.UpdateSpaceInput",
        ) -> dict[str, Any]:
            import capo_repostspace.types.update_space_input

            return capo_repostspace.types.update_space_input.redact_sensitive(input_)

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("UpdateSpace", redact_input=_redact_input),
        )
        input_: capo_repostspace.types.update_space_input.UpdateSpaceInput = {
            "space_id": space_id
        }
        if description is not None:
            input_["description"] = description
        if tier is not None:
            input_["tier"] = tier
        if role_arn is not None:
            input_["role_arn"] = role_arn
        if supported_email_domains is not None:
            input_["supported_email_domains"] = supported_email_domains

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
