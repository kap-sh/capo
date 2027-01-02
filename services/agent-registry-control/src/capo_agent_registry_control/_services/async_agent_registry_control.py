"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AgentRegistryControl``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_agent_registry_control._auth._signers
import capo_agent_registry_control._auth._sigv4
from capo_agent_registry_control._async import anysleep
from capo_agent_registry_control._auth._identity import Credentials
from capo_agent_registry_control._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_agent_registry_control._auth._zapros_handler import AuthMiddleware
from capo_agent_registry_control._pagination import resolve_path as _resolve_path
from capo_agent_registry_control._resources.agent_registry_control.association_resource import (
    AsyncAssociationResource,
)
from capo_agent_registry_control._resources.agent_registry_control.publisher_resource import (
    AsyncPublisherResource,
)
from capo_agent_registry_control._resources.agent_registry_control.registry_record_resource import (
    AsyncRegistryRecordResource,
)
from capo_agent_registry_control._resources.agent_registry_control.registry_resource import (
    AsyncRegistryResource,
)
from capo_agent_registry_control._services._aws_config import aaws_config
from capo_agent_registry_control._services._pipeline import (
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
from capo_agent_registry_control._waiters import path_matches
from capo_agent_registry_control.errors import (
    ServiceError,
    WaiterFailedError,
    WaiterTimeoutError,
)

if TYPE_CHECKING:
    import capo_agent_registry_control.types.approval_configuration
    import capo_agent_registry_control.types.associate_publisher_request
    import capo_agent_registry_control.types.associate_publisher_response
    import capo_agent_registry_control.types.association_approval_status
    import capo_agent_registry_control.types.auto_detection_configuration
    import capo_agent_registry_control.types.category_list
    import capo_agent_registry_control.types.client_token
    import capo_agent_registry_control.types.create_publisher_request
    import capo_agent_registry_control.types.create_publisher_response
    import capo_agent_registry_control.types.create_registry_record_request
    import capo_agent_registry_control.types.create_registry_record_response
    import capo_agent_registry_control.types.create_registry_request
    import capo_agent_registry_control.types.create_registry_response
    import capo_agent_registry_control.types.custom_metadata_document
    import capo_agent_registry_control.types.custom_metadata_schema_configuration
    import capo_agent_registry_control.types.delete_publisher_request
    import capo_agent_registry_control.types.delete_registry_record_request
    import capo_agent_registry_control.types.delete_registry_record_response
    import capo_agent_registry_control.types.delete_registry_request
    import capo_agent_registry_control.types.delete_registry_response
    import capo_agent_registry_control.types.description
    import capo_agent_registry_control.types.descriptors
    import capo_agent_registry_control.types.disassociate_publisher_request
    import capo_agent_registry_control.types.discovery_configuration
    import capo_agent_registry_control.types.encryption_configuration
    import capo_agent_registry_control.types.get_publisher_request
    import capo_agent_registry_control.types.get_registry_record_request
    import capo_agent_registry_control.types.get_registry_record_response
    import capo_agent_registry_control.types.get_registry_request
    import capo_agent_registry_control.types.get_registry_response
    import capo_agent_registry_control.types.identifier
    import capo_agent_registry_control.types.list_publisher_associations_request
    import capo_agent_registry_control.types.list_publisher_associations_response
    import capo_agent_registry_control.types.list_publishers_request
    import capo_agent_registry_control.types.list_publishers_response
    import capo_agent_registry_control.types.list_registries_request
    import capo_agent_registry_control.types.list_registries_response
    import capo_agent_registry_control.types.list_registry_records_request
    import capo_agent_registry_control.types.list_registry_records_response
    import capo_agent_registry_control.types.list_tags_for_resource_request
    import capo_agent_registry_control.types.list_tags_for_resource_response
    import capo_agent_registry_control.types.max_results
    import capo_agent_registry_control.types.next_token
    import capo_agent_registry_control.types.provenance_list
    import capo_agent_registry_control.types.publisher
    import capo_agent_registry_control.types.publisher_association
    import capo_agent_registry_control.types.publisher_identifier_arn
    import capo_agent_registry_control.types.publisher_summary
    import capo_agent_registry_control.types.quarantine_action_reason
    import capo_agent_registry_control.types.quarantine_registered_workload_request
    import capo_agent_registry_control.types.quarantine_registered_workload_response
    import capo_agent_registry_control.types.record_identifier
    import capo_agent_registry_control.types.record_type
    import capo_agent_registry_control.types.record_visibility_configuration_document
    import capo_agent_registry_control.types.record_visibility_configuration_update
    import capo_agent_registry_control.types.registry_filter_list
    import capo_agent_registry_control.types.registry_identifier
    import capo_agent_registry_control.types.registry_name
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.registry_record_artifact_upload
    import capo_agent_registry_control.types.registry_record_display_name
    import capo_agent_registry_control.types.registry_record_filter_list
    import capo_agent_registry_control.types.registry_record_name
    import capo_agent_registry_control.types.registry_record_status
    import capo_agent_registry_control.types.registry_record_summary
    import capo_agent_registry_control.types.registry_record_version
    import capo_agent_registry_control.types.registry_summary
    import capo_agent_registry_control.types.resource_arn
    import capo_agent_registry_control.types.status_reason
    import capo_agent_registry_control.types.subdomain
    import capo_agent_registry_control.types.submit_registry_record_for_approval_request
    import capo_agent_registry_control.types.submit_registry_record_for_approval_response
    import capo_agent_registry_control.types.tag_key_list
    import capo_agent_registry_control.types.tag_map
    import capo_agent_registry_control.types.tag_resource_request
    import capo_agent_registry_control.types.tag_resource_response
    import capo_agent_registry_control.types.tags_map
    import capo_agent_registry_control.types.unquarantine_registered_workload_request
    import capo_agent_registry_control.types.unquarantine_registered_workload_response
    import capo_agent_registry_control.types.untag_resource_request
    import capo_agent_registry_control.types.untag_resource_response
    import capo_agent_registry_control.types.update_publisher_association_approval_status_request
    import capo_agent_registry_control.types.update_publisher_association_approval_status_response
    import capo_agent_registry_control.types.update_registry_record_request
    import capo_agent_registry_control.types.update_registry_record_response
    import capo_agent_registry_control.types.update_registry_record_status_request
    import capo_agent_registry_control.types.update_registry_record_status_response
    import capo_agent_registry_control.types.update_registry_request
    import capo_agent_registry_control.types.update_registry_response
    import capo_agent_registry_control.types.updated_approval_configuration
    import capo_agent_registry_control.types.updated_auto_detection_configuration
    import capo_agent_registry_control.types.updated_custom_metadata_map
    import capo_agent_registry_control.types.updated_custom_metadata_schema_configuration
    import capo_agent_registry_control.types.updated_description
    import capo_agent_registry_control.types.updated_descriptors
    import capo_agent_registry_control.types.updated_discovery_configuration
    import capo_agent_registry_control.types.updated_display_name
    import capo_agent_registry_control.types.updated_registry_record_artifact
    import capo_agent_registry_control.types.validate_publisher_request
    import capo_agent_registry_control.types.validate_publisher_response


class AsyncAgentRegistryControlClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAgentRegistryControlClient:
    """A client for the ``AgentRegistryControl`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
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
        self._config = AsyncAgentRegistryControlClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.association_resource = AsyncAssociationResource(self)
        self.publisher_resource = AsyncPublisherResource(self)
        self.registry_record_resource = AsyncRegistryRecordResource(self)
        self.registry_resource = AsyncRegistryResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAgentRegistryControlClientConfig = config_overrides or {}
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
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_agent_registry_control.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists the tags associated with the specified Amazon Web Services Agent Registry resource. Returns the current tag key-value pairs on the resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to list tags for. Supported resources include registries and registry records.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_agent_registry_control.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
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
        *,
        resource_arn: "capo_agent_registry_control.types.resource_arn.ResourceArn",
        tags: "capo_agent_registry_control.types.tags_map.TagsMap",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.tag_resource_response.TagResourceResponse":
        """<p>Adds or overwrites one or more tags for the specified Amazon Web Services Agent Registry resource. Tags are key-value pairs that you can use to categorize and manage Amazon Web Services resources. If a tag with the same key already exists on the resource, the service replaces its value with the value you specify.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to tag. Supported resources include registries and registry records.</p>
            tags (dict[str, str]): <p>The tags to apply to the resource, as a map of tag keys to tag values. Tag keys must be unique within the request.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.tag_resource

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_agent_registry_control.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_agent_registry_control.types.resource_arn.ResourceArn",
        tag_keys: "capo_agent_registry_control.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes one or more tags from the specified Amazon Web Services Agent Registry resource. The operation removes only the tags whose keys you supply; other tags on the resource remain unchanged.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to remove tags from. Supported resources include registries and registry records.</p>
            tag_keys (list[str]): <p>The keys of the tags to remove from the resource. Tags with keys not included in this list remain on the resource.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.untag_resource

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_agent_registry_control.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_publisher_association_approval_status(
        self,
        *,
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        approval_status: "capo_agent_registry_control.types.association_approval_status.AssociationApprovalStatus",
        approval_status_reason: "capo_agent_registry_control.types.status_reason.StatusReason",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.update_publisher_association_approval_status_response.UpdatePublisherAssociationApprovalStatusResponse":
        """<p>Records a curator's decision, <code>APPROVED</code> or <code>REJECTED</code>, on the publisher association of a registry record. Repeating the decision that the association already has changes nothing. The same <code>approvalStatus</code> with a different <code>approvalStatusReason</code> updates the reason. If you have no access to a publisher association for the registry record, the request fails with <code>AccessDeniedException</code>. The request fails with <code>ConflictException</code> if the association isn't in a status that accepts the decision, such as <code>SUSPENDED</code>, or if it changed while the request was being applied. Get the association again before you decide whether to resubmit.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record whose publisher association you're deciding on.</p>
            approval_status (capo_agent_registry_control.types.association_approval_status.AssociationApprovalStatus): <p>The decision on the association: <code>APPROVED</code> or <code>REJECTED</code>.</p>
            approval_status_reason (str): <p>The reason for the decision. Can be an empty string, and can be up to 255 characters long.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.update_publisher_association_approval_status_response.UpdatePublisherAssociationApprovalStatusResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.update_publisher_association_approval_status

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.update_publisher_association_approval_status.async_update_publisher_association_approval_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.update_publisher_association_approval_status_request

            return capo_agent_registry_control.types.update_publisher_association_approval_status_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdatePublisherAssociationApprovalStatus", redact_input=_redact_input
            ),
        )
        input_: capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest = {
            "record_arn": record_arn,
            "approval_status": approval_status,
            "approval_status_reason": approval_status_reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_publisher(
        self,
        *,
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> None:
        """<p>Removes the publisher association from a registry record and releases the record's public identifier. Disassociating a registry record that has no association succeeds. If another account created the association, the request fails with <code>AccessDeniedException</code>.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record to disassociate from its publisher.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.disassociate_publisher_request.DisassociatePublisherRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_agent_registry_control._operations.agent_registry_control.disassociate_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.disassociate_publisher.async_disassociate_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociatePublisher")
        )
        input_: capo_agent_registry_control.types.disassociate_publisher_request.DisassociatePublisherRequest = {
            "record_arn": record_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_publisher_associations(
        self,
        *,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        publisher_arn: Optional[
            "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
        ] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse":
        """<p>Lists the registry record associations that your account created. Specify <code>publisherArn</code> to list only the associations for that publisher, or omit it to list associations across all of your publishers. Results are eventually consistent, so an association that you just created or removed can take a few seconds to appear in or disappear from the list.</p>

        Args:
            publisher_arn (str, optional): <p>The Amazon Resource Name (ARN) of a publisher. If you specify it, only the associations for this publisher are returned.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>The token for the next page of results. Use the value returned in the previous response.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.list_publisher_associations_request.ListPublisherAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_publisher_associations

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.list_publisher_associations.async_list_publisher_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.list_publisher_associations_response

            return capo_agent_registry_control.types.list_publisher_associations_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListPublisherAssociations", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.list_publisher_associations_request.ListPublisherAssociationsRequest = {}
        if publisher_arn is not None:
            input_["publisher_arn"] = publisher_arn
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

    async def iter_list_publisher_associations(
        self,
        *,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        publisher_arn: Optional[
            "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
        ] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_agent_registry_control.types.publisher_association.PublisherAssociation]":
        _token = next_token
        while True:
            _response = await self.list_publisher_associations(
                config_overrides=config_overrides,
                publisher_arn=publisher_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_publisher(
        self,
        *,
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        subdomain: Optional[
            "capo_agent_registry_control.types.subdomain.Subdomain"
        ] = None,
        categories: Optional[
            "capo_agent_registry_control.types.category_list.CategoryList"
        ] = None,
        client_token: Optional[
            "capo_agent_registry_control.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse":
        """<p>Associates a registry record in Amazon Web Services Agent Registry with a publisher and assigns the record a public identifier under the publisher's verified domain. The registry record must be <code>APPROVED</code>, and the publisher must be <code>ACTIVE</code>. A registry record supports only one publisher association. The new association starts in <code>PENDING_APPROVAL</code>. A curator approves or rejects it by calling <code>UpdatePublisherAssociationApprovalStatus</code>.</p> <p>The request fails with <code>ConflictException</code> in these cases:</p> <ul> <li> <p>The publisher isn't <code>ACTIVE</code>. Call <code>GetPublisher</code> to check its status.</p> </li> <li> <p>The registry record already has an association. To change it, call <code>DisassociatePublisher</code> first.</p> </li> <li> <p>Another registry record already uses the same public identifier. Specify a different <code>subdomain</code> or different <code>categories</code>.</p> </li> </ul> <p>To retry safely, repeat the request with the same <code>clientToken</code>. A retry returns the original association instead of failing.</p> <p>If the publisher has reached its association quota, the request fails with <code>ServiceQuotaExceededException</code>. You can remove an unused association or request a quota increase.</p> <p>If your account doesn't own the registry record, the request fails with <code>AccessDeniedException</code>. Call the operation from the account that owns the registry record.</p> <p>If a service that the request depends on is temporarily unavailable, the request fails with <code>DependencyException</code>. Retry the request.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record to associate with the publisher. The registry record must be <code>APPROVED</code>.</p>
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to associate the registry record with. The publisher must be <code>ACTIVE</code>.</p>
            subdomain (str, optional): <p>An optional Domain Name System (DNS) label to place in front of the publisher's domain in the public identifier. For example, <code>agents</code> with the domain <code>example.com</code> produces the authority <code>agents.example.com</code>. If you omit it, the public identifier uses the publisher's domain. The label can contain letters, digits, and hyphens, can't start or end with a hyphen, and can be up to 63 characters long.</p>
            categories (list[str], optional): <p>An optional ordered list of categories to include in the public identifier, after the domain. You can specify up to 8 categories. Each category can be up to 64 characters long and can contain lowercase letters, digits, periods (.), underscores (_), and hyphens (-).</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the service returns the original association instead of creating a new one.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.dependency_exception.DependencyException: <p>A service that the request depends on returned an error or was unavailable. Retry the request.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.associate_publisher_request.AssociatePublisherRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.associate_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.associate_publisher.async_associate_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.associate_publisher_response

            return capo_agent_registry_control.types.associate_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("AssociatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.associate_publisher_request.AssociatePublisherRequest = {
            "record_arn": record_arn,
            "publisher_arn": publisher_arn,
        }
        if subdomain is not None:
            input_["subdomain"] = subdomain
        if categories is not None:
            input_["categories"] = categories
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

    async def create_publisher(
        self,
        *,
        value: "capo_agent_registry_control.types.identifier.Identifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        tags: Optional["capo_agent_registry_control.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_agent_registry_control.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse":
        """<p>Creates a publisher for a domain that you control. With a publisher, you can assign public identifiers under your domain to registry records. The publisher starts in <code>ACTION_REQUIRED</code> and becomes <code>ACTIVE</code> after you complete the <code>domainChallenge</code> in the response.</p> <p>Your account can have one publisher for each domain. Creating a second publisher for the same domain fails with <code>ConflictException</code>, unless the request repeats the original <code>clientToken</code>, which returns the existing publisher. The request also fails with <code>ConflictException</code> if another account has already verified the domain. If your account has reached its publisher quota, the request fails with <code>ServiceQuotaExceededException</code>. You can delete an unused publisher or request a quota increase.</p>

        Args:
            value (capo_agent_registry_control.types.identifier.Identifier): <p>The domain that the publisher represents.</p>
            tags (dict[str, str], optional): <p>The tags to attach to the publisher. Each tag is a key-value pair. You can attach up to 50 tags.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the service returns the existing publisher instead of creating a new one.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.create_publisher_request.CreatePublisherRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.create_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.create_publisher.async_create_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.create_publisher_response

            return capo_agent_registry_control.types.create_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.create_publisher_request.CreatePublisherRequest = {
            "value": value
        }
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

    async def get_publisher(
        self,
        *,
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.publisher.Publisher":
        """<p>Gets a publisher, including its domain verification status and the Domain Name System (DNS) challenge for its domain. If the publisher ARN is in your account and the publisher doesn't exist, the request fails with <code>ResourceNotFoundException</code>.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to get.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.get_publisher_request.GetPublisherRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.publisher.Publisher"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.get_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.get_publisher.async_get_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.publisher.Publisher",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.publisher

            return capo_agent_registry_control.types.publisher._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetPublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.get_publisher_request.GetPublisherRequest = {
            "publisher_arn": publisher_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_publisher(
        self,
        *,
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> None:
        """<p>Deletes a publisher. You can't delete a publisher that has registry record associations. Call <code>DisassociatePublisher</code> for each associated registry record first. The request fails with <code>ConflictException</code> while the publisher has associations or while another delete of the publisher is in progress. Association removals can take a few seconds to take effect, so a delete that follows a disassociation can briefly fail with <code>ConflictException</code>. Retry after a short wait. If the publisher ARN is in your account and the publisher doesn't exist, the request fails with <code>ResourceNotFoundException</code>.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to delete.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.delete_publisher_request.DeletePublisherRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_agent_registry_control._operations.agent_registry_control.delete_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.delete_publisher.async_delete_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePublisher")
        )
        input_: capo_agent_registry_control.types.delete_publisher_request.DeletePublisherRequest = {
            "publisher_arn": publisher_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_publishers(
        self,
        *,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.list_publishers_response.ListPublishersResponse":
        """<p>Lists the publishers that your account owns, followed by the <code>ACTIVE</code> publishers that are shared with your account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>The token for the next page of results. Use the value returned in the previous response.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.list_publishers_request.ListPublishersRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.list_publishers_response.ListPublishersResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_publishers

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.list_publishers.async_list_publishers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPublishers")
        )
        input_: capo_agent_registry_control.types.list_publishers_request.ListPublishersRequest = {}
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

    async def iter_list_publishers(
        self,
        *,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_agent_registry_control.types.publisher_summary.PublisherSummary]":
        _token = next_token
        while True:
            _response = await self.list_publishers(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def validate_publisher(
        self,
        *,
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse":
        """<p>Restarts domain verification for a publisher that is <code>FAILED</code> or <code>SUSPENDED</code>. The publisher returns to <code>ACTION_REQUIRED</code> with a new <code>domainChallenge</code>, which the response includes. Update the Domain Name System (DNS) TXT record with the new <code>recordValue</code>. The previous value no longer verifies the domain. The request fails with <code>ConflictException</code> if the publisher is <code>ACTIVE</code>, verification is already in progress (<code>ACTION_REQUIRED</code>), or the publisher is being deleted.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to verify again.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.validate_publisher_request.ValidatePublisherRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.validate_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.validate_publisher.async_validate_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.validate_publisher_response

            return capo_agent_registry_control.types.validate_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ValidatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.validate_publisher_request.ValidatePublisherRequest = {
            "publisher_arn": publisher_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_registry_record(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        name: "capo_agent_registry_control.types.registry_record_name.RegistryRecordName",
        record_type: "capo_agent_registry_control.types.record_type.RecordType",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        display_name: Optional[
            "capo_agent_registry_control.types.registry_record_display_name.RegistryRecordDisplayName"
        ] = None,
        description: Optional[
            "capo_agent_registry_control.types.description.Description"
        ] = None,
        descriptors: Optional[
            "capo_agent_registry_control.types.descriptors.Descriptors"
        ] = None,
        artifact: Optional[
            "capo_agent_registry_control.types.registry_record_artifact_upload.RegistryRecordArtifactUpload"
        ] = None,
        record_version: Optional[
            "capo_agent_registry_control.types.registry_record_version.RegistryRecordVersion"
        ] = None,
        client_token: Optional[
            "capo_agent_registry_control.types.client_token.ClientToken"
        ] = None,
        provenance: Optional[
            "capo_agent_registry_control.types.provenance_list.ProvenanceList"
        ] = None,
        custom_metadata: Optional[
            "capo_agent_registry_control.types.custom_metadata_document.CustomMetadataDocument"
        ] = None,
        tags: Optional["capo_agent_registry_control.types.tags_map.TagsMap"] = None,
    ) -> "capo_agent_registry_control.types.create_registry_record_response.CreateRegistryRecordResponse":
        """<p>Creates a registry record within a registry. A registry record describes a discoverable resource, such as an MCP server, an agent, an agent skill, or a custom resource. For an agent skill, you can upload a skill package in <code>artifact</code>, or synchronize the skill from an Amazon S3 or GitHub source. Creation is asynchronous: the operation returns the record with the <code>CREATING</code> status while the registry processes it. If a GitHub user must first authorize access to the source, the operation returns the record with the <code>CREATE_PENDING_AUTH</code> status instead.</p>

        Args:
            registry_id (str): <p>The identifier of the registry in which to create the record (ARN or ID)</p>
            name (str): <p>The name of the registry record</p>
            display_name (str, optional): <p>The human-readable display name of the registry record</p>
            description (str, optional): <p>The description of the registry record</p>
            record_type (capo_agent_registry_control.types.record_type.RecordType): <p>The type of the registry record, which determines the descriptor format</p>
            descriptors (capo_agent_registry_control.types.descriptors.Descriptors, optional): <p>The typed descriptor content for the registry record</p>
            artifact (capo_agent_registry_control.types.registry_record_artifact_upload.RegistryRecordArtifactUpload, optional): <p>The skill package to store with the record, for a record of type <code>SKILL</code> with an <code>agentSkillsDefinition</code> descriptor. The registry validates the package after the operation returns and sets <code>skillMd.data</code> from the package's SKILL.md. A request that uploads a package can't also set a skill source or send new <code>skillMd.data</code>.</p>
            record_version (str, optional): <p>The version of the registry record</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. The Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you. If you call the API directly, you must provide one. If you retry a request with the same client token and the same parameters, the service returns the original record instead of creating a new one.</p>
            provenance (list[capo_agent_registry_control.types.provenance.Provenance], optional): <p>The provenance lineage entries for the registry record. This field is reserved for the Amazon Web Services Agent Registry auto-detection service principal. Requests that include this field from other callers are rejected.</p>
            custom_metadata (object, optional): <p>The custom metadata for the record. Values are strings or JSON booleans.</p>
            tags (dict[str, str], optional): <p>Tags to associate with the registry record</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.create_registry_record_request.CreateRegistryRecordRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.create_registry_record_response.CreateRegistryRecordResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.create_registry_record

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.create_registry_record.async_create_registry_record(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry_control.types.create_registry_record_request.CreateRegistryRecordRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.create_registry_record_request

            return capo_agent_registry_control.types.create_registry_record_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_agent_registry_control.types.create_registry_record_response.CreateRegistryRecordResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.create_registry_record_response

            return capo_agent_registry_control.types.create_registry_record_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateRegistryRecord",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_agent_registry_control.types.create_registry_record_request.CreateRegistryRecordRequest = {
            "registry_id": registry_id,
            "name": name,
            "record_type": record_type,
        }
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if descriptors is not None:
            input_["descriptors"] = descriptors
        if artifact is not None:
            input_["artifact"] = artifact
        if record_version is not None:
            input_["record_version"] = record_version
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if provenance is not None:
            input_["provenance"] = provenance
        if custom_metadata is not None:
            input_["custom_metadata"] = custom_metadata
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_registry_record(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.get_registry_record_response.GetRegistryRecordResponse":
        """<p>Retrieves the details of a registry record. The response describes the record's latest revision, including a revision that isn't approved yet. For a skill record, the operation also returns the skill package in <code>artifact</code> and the source that the registry last synchronized the skill from in <code>synchronizedSource</code>.</p>

        Args:
            registry_id (str): <p>The identifier of the registry containing the record (ARN or ID)</p>
            record_id (str): <p>The identifier of the registry record to retrieve (ARN or ID)</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.get_registry_record_request.GetRegistryRecordRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.get_registry_record_response.GetRegistryRecordResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.get_registry_record

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.get_registry_record.async_get_registry_record(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.get_registry_record_response.GetRegistryRecordResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.get_registry_record_response

            return capo_agent_registry_control.types.get_registry_record_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetRegistryRecord", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.get_registry_record_request.GetRegistryRecordRequest = {
            "registry_id": registry_id,
            "record_id": record_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_registry_record_approved(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.get_registry_record_response.GetRegistryRecordResponse":
        """Wait for registry_record_approved.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            registry_id (str): <p>The identifier of the registry containing the record (ARN or ID)</p>
            record_id (str): <p>The identifier of the registry record to retrieve (ARN or ID)</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_agent_registry_control.types.get_registry_record_response.GetRegistryRecordResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_registry_record(  # noqa: F841
                    config_overrides=config_overrides,
                    registry_id=registry_id,
                    record_id=record_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "APPROVED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "REJECTED"
            ):
                raise WaiterFailedError(
                    "registry_record_approved",
                    "output status stringEquals REJECTED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "registry_record_approved",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "UPDATE_FAILED"
            ):
                raise WaiterFailedError(
                    "registry_record_approved",
                    "output status stringEquals UPDATE_FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("registry_record_approved", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_registry_record(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        name: Optional[
            "capo_agent_registry_control.types.registry_record_name.RegistryRecordName"
        ] = None,
        display_name: Optional[
            "capo_agent_registry_control.types.updated_display_name.UpdatedDisplayName"
        ] = None,
        description: Optional[
            "capo_agent_registry_control.types.updated_description.UpdatedDescription"
        ] = None,
        record_type: Optional[
            "capo_agent_registry_control.types.record_type.RecordType"
        ] = None,
        descriptors: Optional[
            "capo_agent_registry_control.types.updated_descriptors.UpdatedDescriptors"
        ] = None,
        artifact: Optional[
            "capo_agent_registry_control.types.updated_registry_record_artifact.UpdatedRegistryRecordArtifact"
        ] = None,
        record_version: Optional[
            "capo_agent_registry_control.types.registry_record_version.RegistryRecordVersion"
        ] = None,
        custom_metadata: Optional[
            "capo_agent_registry_control.types.updated_custom_metadata_map.UpdatedCustomMetadataMap"
        ] = None,
        trigger_synchronization: Optional[bool] = None,
        force_authentication: Optional[bool] = None,
        provenance: Optional[
            "capo_agent_registry_control.types.provenance_list.ProvenanceList"
        ] = None,
    ) -> "capo_agent_registry_control.types.update_registry_record_response.UpdateRegistryRecordResponse":
        """<p>Updates a registry record. The update is asynchronous: the operation returns the record with the <code>UPDATING</code> status while the registry processes it. If a GitHub user must first authorize access to the record's skill source, the operation returns the record with the <code>UPDATE_PENDING_AUTH</code> status instead. Fields that use update wrappers follow PATCH semantics: omit the field to leave it unchanged.</p>

        Args:
            registry_id (str): <p>The identifier of the registry containing the record (ARN or ID)</p>
            record_id (str): <p>The identifier of the registry record to update (ARN or ID)</p>
            name (str, optional): <p>The updated name of the registry record. Omit to leave the name unchanged.</p>
            display_name (capo_agent_registry_control.types.updated_display_name.UpdatedDisplayName, optional): <p>The updated display name of the registry record. Omit to leave the display name unchanged; provide an empty wrapper to unset it.</p>
            description (capo_agent_registry_control.types.updated_description.UpdatedDescription, optional): <p>The updated description of the registry record. Omit to leave the description unchanged; provide an empty wrapper to unset it.</p>
            record_type (capo_agent_registry_control.types.record_type.RecordType, optional): <p>The updated type of the registry record. Omit to leave the record type unchanged.</p>
            descriptors (capo_agent_registry_control.types.updated_descriptors.UpdatedDescriptors, optional): <p>The updated typed descriptor content for the registry record. Omit to leave the descriptors unchanged.</p>
            artifact (capo_agent_registry_control.types.updated_registry_record_artifact.UpdatedRegistryRecordArtifact, optional): <p>The change to the record's uploaded skill package. Omit it to keep the current package, specify an empty object to remove an uploaded package, or specify <code>optionalValue</code> to upload a new package. An empty object doesn't remove a package that the record synchronizes from a source. To stop that synchronization, remove <code>skillPackage</code>. A request that changes <code>skillMd.data</code> replaces the record's package with that text, even if you omit this member.</p>
            record_version (str, optional): <p>The updated version of the registry record. Omit to leave the version unchanged.</p>
            custom_metadata (capo_agent_registry_control.types.updated_custom_metadata_map.UpdatedCustomMetadataMap, optional): <p>The updated custom metadata for the registry record. Values can be strings (maximum 128 characters) or native JSON booleans (<code>true</code> or <code>false</code>). Omit to leave the existing metadata unchanged. Supply the wrapper with a full replacement set to update, or with a null value to clear all metadata.</p>
            trigger_synchronization (bool, optional): <p>Specifies whether to synchronize the record's descriptor content from its source. For a skill record, the registry reads the stored <code>skillMd.source</code> or <code>skillPackage.source</code> again, because it doesn't watch the source for changes. For a GitHub source, the operation also returns a new authorization link when one is needed. An update that sets a different skill source starts a synchronization even if you omit this member.</p>
            force_authentication (bool, optional): <p>Specifies whether to ask a GitHub user to authorize access again, even when the current authorization still works, for example to use a different GitHub account. You can use it only together with <code>triggerSynchronization</code>, for a GitHub source whose credential provider uses the <code>AUTHORIZATION_CODE</code> grant. The new authorization also replaces the one that the same IAM principal's other records in the registry use for the same host, credential provider, scopes, and custom parameters.</p>
            provenance (list[capo_agent_registry_control.types.provenance.Provenance], optional): <p>The provenance lineage re-assertion for the registry record. This field is reserved for the Amazon Web Services Agent Registry auto-detection service principal. Requests that include this field from other callers are rejected. The source identity of an existing lineage is immutable; a re-assertion may only refresh the source details.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.update_registry_record_request.UpdateRegistryRecordRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.update_registry_record_response.UpdateRegistryRecordResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.update_registry_record

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.update_registry_record.async_update_registry_record(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry_control.types.update_registry_record_request.UpdateRegistryRecordRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.update_registry_record_request

            return capo_agent_registry_control.types.update_registry_record_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_agent_registry_control.types.update_registry_record_response.UpdateRegistryRecordResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.update_registry_record_response

            return capo_agent_registry_control.types.update_registry_record_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateRegistryRecord",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_agent_registry_control.types.update_registry_record_request.UpdateRegistryRecordRequest = {
            "registry_id": registry_id,
            "record_id": record_id,
        }
        if name is not None:
            input_["name"] = name
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if record_type is not None:
            input_["record_type"] = record_type
        if descriptors is not None:
            input_["descriptors"] = descriptors
        if artifact is not None:
            input_["artifact"] = artifact
        if record_version is not None:
            input_["record_version"] = record_version
        if custom_metadata is not None:
            input_["custom_metadata"] = custom_metadata
        if trigger_synchronization is not None:
            input_["trigger_synchronization"] = trigger_synchronization
        if force_authentication is not None:
            input_["force_authentication"] = force_authentication
        if provenance is not None:
            input_["provenance"] = provenance

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_registry_record(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.delete_registry_record_response.DeleteRegistryRecordResponse":
        """<p>Deletes a registry record</p>

        Args:
            registry_id (str): <p>The identifier of the registry containing the record (ARN or ID)</p>
            record_id (str): <p>The identifier of the registry record to delete (ARN or ID)</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.delete_registry_record_request.DeleteRegistryRecordRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.delete_registry_record_response.DeleteRegistryRecordResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.delete_registry_record

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.delete_registry_record.async_delete_registry_record(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRegistryRecord")
        )
        input_: capo_agent_registry_control.types.delete_registry_record_request.DeleteRegistryRecordRequest = {
            "registry_id": registry_id,
            "record_id": record_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_registry_records(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
        filters: Optional[
            "capo_agent_registry_control.types.registry_record_filter_list.RegistryRecordFilterList"
        ] = None,
    ) -> "capo_agent_registry_control.types.list_registry_records_response.ListRegistryRecordsResponse":
        """<p>Lists the registry records within a registry, with optional filtering by name, status, and record type</p>

        Args:
            registry_id (str): <p>The identifier of the registry to list records from (ARN or ID)</p>
            max_results (int, optional): <p>Maximum number of records to return</p>
            next_token (str, optional): <p>Token for pagination</p>
            filters (list[capo_agent_registry_control.types.registry_record_filter.RegistryRecordFilter], optional): <p>Filters to apply to the registry record list</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.list_registry_records_request.ListRegistryRecordsRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.list_registry_records_response.ListRegistryRecordsResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_registry_records

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.list_registry_records.async_list_registry_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.list_registry_records_response.ListRegistryRecordsResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.list_registry_records_response

            return capo_agent_registry_control.types.list_registry_records_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListRegistryRecords", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.list_registry_records_request.ListRegistryRecordsRequest = {
            "registry_id": registry_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_registry_records(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
        filters: Optional[
            "capo_agent_registry_control.types.registry_record_filter_list.RegistryRecordFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_agent_registry_control.types.registry_record_summary.RegistryRecordSummary]":
        _token = next_token
        while True:
            _response = await self.list_registry_records(
                config_overrides=config_overrides,
                registry_id=registry_id,
                max_results=max_results,
                next_token=_token,
                filters=filters,
            )
            _page = _resolve_path(_response, ("registry_records",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def quarantine_registered_workload(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier",
        reason: "capo_agent_registry_control.types.quarantine_action_reason.QuarantineActionReason",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.quarantine_registered_workload_response.QuarantineRegisteredWorkloadResponse":
        """<p>Quarantines the workload that a registry record describes. The service denies invocations of the workload and stops its active sessions. The operation is asynchronous, so call <code>GetRegistryRecord</code> to check the quarantine status.</p>

        Args:
            registry_id (str): <p>The identifier of the registry. You can specify:</p> <ul> <li> <p>The registry ARN.</p> </li> <li> <p>The registry ID.</p> </li> </ul>
            record_id (str): <p>The identifier of the registry record. You can specify:</p> <ul> <li> <p>The registry record ARN.</p> </li> <li> <p>The registry record ID.</p> </li> </ul>
            reason (str): <p>The reason for quarantining the workload.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.quarantine_registered_workload_request.QuarantineRegisteredWorkloadRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.quarantine_registered_workload_response.QuarantineRegisteredWorkloadResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.quarantine_registered_workload

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.quarantine_registered_workload.async_quarantine_registered_workload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry_control.types.quarantine_registered_workload_request.QuarantineRegisteredWorkloadRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.quarantine_registered_workload_request

            return capo_agent_registry_control.types.quarantine_registered_workload_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_agent_registry_control.types.quarantine_registered_workload_response.QuarantineRegisteredWorkloadResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.quarantine_registered_workload_response

            return capo_agent_registry_control.types.quarantine_registered_workload_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "QuarantineRegisteredWorkload",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_agent_registry_control.types.quarantine_registered_workload_request.QuarantineRegisteredWorkloadRequest = {
            "registry_id": registry_id,
            "record_id": record_id,
            "reason": reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def submit_registry_record_for_approval(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.submit_registry_record_for_approval_response.SubmitRegistryRecordForApprovalResponse":
        """<p>Submits a DRAFT registry record for approval, moving it into the registry's approval workflow. Depending on the registry's approval configuration, the record is either auto-approved or set to PENDING_APPROVAL for a curator to approve or reject.</p>

        Args:
            registry_id (str): <p>The identifier of the registry containing the record (ARN or ID)</p>
            record_id (str): <p>The identifier of the registry record to submit for approval (ARN or ID)</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.submit_registry_record_for_approval_request.SubmitRegistryRecordForApprovalRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.submit_registry_record_for_approval_response.SubmitRegistryRecordForApprovalResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.submit_registry_record_for_approval

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.submit_registry_record_for_approval.async_submit_registry_record_for_approval(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SubmitRegistryRecordForApproval")
        )
        input_: capo_agent_registry_control.types.submit_registry_record_for_approval_request.SubmitRegistryRecordForApprovalRequest = {
            "registry_id": registry_id,
            "record_id": record_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def unquarantine_registered_workload(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.unquarantine_registered_workload_response.UnquarantineRegisteredWorkloadResponse":
        """<p>Lifts the quarantine on the workload that a registry record describes. You can call this operation from any registry that has auto-detection enabled and whose auto-detected record comes from the quarantined workload. This operation is asynchronous. Call <code>GetRegistryRecord</code> to confirm that the record no longer has a quarantine status.</p>

        Args:
            registry_id (str): <p>The identifier of the registry. You can specify:</p> <ul> <li> <p>The registry ARN.</p> </li> <li> <p>The registry ID.</p> </li> </ul>
            record_id (str): <p>The identifier of the registry record. You can specify:</p> <ul> <li> <p>The registry record ARN.</p> </li> <li> <p>The registry record ID.</p> </li> </ul>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.unquarantine_registered_workload_request.UnquarantineRegisteredWorkloadRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.unquarantine_registered_workload_response.UnquarantineRegisteredWorkloadResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.unquarantine_registered_workload

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.unquarantine_registered_workload.async_unquarantine_registered_workload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UnquarantineRegisteredWorkload")
        )
        input_: capo_agent_registry_control.types.unquarantine_registered_workload_request.UnquarantineRegisteredWorkloadRequest = {
            "registry_id": registry_id,
            "record_id": record_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_registry_record_status(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        record_id: "capo_agent_registry_control.types.record_identifier.RecordIdentifier",
        status: "capo_agent_registry_control.types.registry_record_status.RegistryRecordStatus",
        status_reason: str,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.update_registry_record_status_response.UpdateRegistryRecordStatusResponse":
        """<p>Updates the status of a registry record as part of the registry's curation workflow, for example to approve or reject a record that is pending approval, or to deprecate an approved record so that it is no longer discoverable</p>

        Args:
            registry_id (str): <p>The identifier of the registry containing the record (ARN or ID)</p>
            record_id (str): <p>The identifier of the registry record to update the status of (ARN or ID)</p>
            status (capo_agent_registry_control.types.registry_record_status.RegistryRecordStatus): <p>The target status for the registry record</p>
            status_reason (str): <p>The reason for the status change, for example why the record was approved, rejected, or deprecated</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.update_registry_record_status_request.UpdateRegistryRecordStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.update_registry_record_status_response.UpdateRegistryRecordStatusResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.update_registry_record_status

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.update_registry_record_status.async_update_registry_record_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateRegistryRecordStatus")
        )
        input_: capo_agent_registry_control.types.update_registry_record_status_request.UpdateRegistryRecordStatusRequest = {
            "registry_id": registry_id,
            "record_id": record_id,
            "status": status,
            "status_reason": status_reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_registry(
        self,
        *,
        name: "capo_agent_registry_control.types.registry_name.RegistryName",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        description: Optional[
            "capo_agent_registry_control.types.description.Description"
        ] = None,
        encryption_configuration: Optional[
            "capo_agent_registry_control.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        discovery_configuration: Optional[
            "capo_agent_registry_control.types.discovery_configuration.DiscoveryConfiguration"
        ] = None,
        client_token: Optional[
            "capo_agent_registry_control.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_agent_registry_control.types.tags_map.TagsMap"] = None,
        approval_configuration: Optional[
            "capo_agent_registry_control.types.approval_configuration.ApprovalConfiguration"
        ] = None,
        custom_metadata_schema_configuration: Optional[
            "capo_agent_registry_control.types.custom_metadata_schema_configuration.CustomMetadataSchemaConfiguration"
        ] = None,
        auto_detection_configuration: Optional[
            "capo_agent_registry_control.types.auto_detection_configuration.AutoDetectionConfiguration"
        ] = None,
        record_visibility_configuration: Optional[
            "capo_agent_registry_control.types.record_visibility_configuration_document.RecordVisibilityConfigurationDocument"
        ] = None,
    ) -> "capo_agent_registry_control.types.create_registry_response.CreateRegistryResponse":
        """<p>Creates a new registry, a catalog that organizes registry records and defines their discovery authorization and record approval behavior. Creation is asynchronous: the registry begins in the CREATING status and becomes usable once it reaches READY.</p>

        Args:
            name (str): <p>The name of the registry</p>
            description (str, optional): <p>The description of the registry</p>
            encryption_configuration (capo_agent_registry_control.types.encryption_configuration.EncryptionConfiguration, optional): <p>The optional server-side encryption configuration for the registry. When you provide this field, the specified customer-managed Amazon Web Services KMS key encrypts the registry's content. Omit this field to use an Amazon Web Services-owned encryption key. You cannot change the encryption configuration after registry creation.</p>
            discovery_configuration (capo_agent_registry_control.types.discovery_configuration.DiscoveryConfiguration, optional): <p>Discovery configuration for the registry</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. The Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you. If you call the API directly, you must provide one. If you retry a request with the same client token and the same parameters, the service returns the original registry instead of creating a new one.</p>
            tags (dict[str, str], optional): <p>Tags to associate with the registry</p>
            approval_configuration (capo_agent_registry_control.types.approval_configuration.ApprovalConfiguration, optional): <p>Approval configuration for registry records</p>
            custom_metadata_schema_configuration (capo_agent_registry_control.types.custom_metadata_schema_configuration.CustomMetadataSchemaConfiguration, optional): <p>The optional custom metadata schema configuration for the registry. When provided, registry records can carry structured metadata validated against this schema.</p>
            auto_detection_configuration (capo_agent_registry_control.types.auto_detection_configuration.AutoDetectionConfiguration, optional): <p>The optional auto-detection configuration for the registry. When provided, the registry is automatically populated with resources discovered according to the configuration. Omit this field for registries whose records are managed exclusively through the Agent Registry Control API.</p>
            record_visibility_configuration (str, optional): <p>The registry's record visibility configuration, as a stringified JSON object. It controls which records each caller can discover. To use this field, you must also have the <code>agent-registry:PutRecordVisibilityConfiguration</code> permission on <code>registry/*</code>.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.create_registry_request.CreateRegistryRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.create_registry_response.CreateRegistryResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.create_registry

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.create_registry.async_create_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry_control.types.create_registry_request.CreateRegistryRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.create_registry_request

            return capo_agent_registry_control.types.create_registry_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateRegistry", redact_input=_redact_input),
        )
        input_: capo_agent_registry_control.types.create_registry_request.CreateRegistryRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if discovery_configuration is not None:
            input_["discovery_configuration"] = discovery_configuration
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags
        if approval_configuration is not None:
            input_["approval_configuration"] = approval_configuration
        if custom_metadata_schema_configuration is not None:
            input_["custom_metadata_schema_configuration"] = (
                custom_metadata_schema_configuration
            )
        if auto_detection_configuration is not None:
            input_["auto_detection_configuration"] = auto_detection_configuration
        if record_visibility_configuration is not None:
            input_["record_visibility_configuration"] = record_visibility_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_registry(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.get_registry_response.GetRegistryResponse":
        """<p>Gets a registry by identifier (ARN or ID)</p>

        Args:
            registry_id (str): <p>The identifier of the registry to retrieve (ARN or ID)</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.get_registry_request.GetRegistryRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.get_registry_response.GetRegistryResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.get_registry

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.get_registry.async_get_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.get_registry_response.GetRegistryResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.get_registry_response

            return capo_agent_registry_control.types.get_registry_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetRegistry", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.get_registry_request.GetRegistryRequest = {
            "registry_id": registry_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_registry_ready(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.get_registry_response.GetRegistryResponse":
        """Wait for registry_ready.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            registry_id (str): <p>The identifier of the registry to retrieve (ARN or ID)</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_agent_registry_control.types.get_registry_response.GetRegistryResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_registry(  # noqa: F841
                    config_overrides=config_overrides, registry_id=registry_id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "READY"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "registry_ready",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "UPDATE_FAILED"
            ):
                raise WaiterFailedError(
                    "registry_ready",
                    "output status stringEquals UPDATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "registry_ready",
                    "output status stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("registry_ready", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_registry(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        name: Optional[
            "capo_agent_registry_control.types.registry_name.RegistryName"
        ] = None,
        description: Optional[
            "capo_agent_registry_control.types.updated_description.UpdatedDescription"
        ] = None,
        discovery_configuration: Optional[
            "capo_agent_registry_control.types.updated_discovery_configuration.UpdatedDiscoveryConfiguration"
        ] = None,
        approval_configuration: Optional[
            "capo_agent_registry_control.types.updated_approval_configuration.UpdatedApprovalConfiguration"
        ] = None,
        custom_metadata_schema_configuration: Optional[
            "capo_agent_registry_control.types.updated_custom_metadata_schema_configuration.UpdatedCustomMetadataSchemaConfiguration"
        ] = None,
        auto_detection_configuration: Optional[
            "capo_agent_registry_control.types.updated_auto_detection_configuration.UpdatedAutoDetectionConfiguration"
        ] = None,
        record_visibility_configuration: Optional[
            "capo_agent_registry_control.types.record_visibility_configuration_update.RecordVisibilityConfigurationUpdate"
        ] = None,
    ) -> "capo_agent_registry_control.types.update_registry_response.UpdateRegistryResponse":
        """<p>Updates an existing registry. This operation uses PATCH semantics: specify only the fields you want to change, and omit the rest to leave them unchanged. Updates are applied asynchronously and the registry transitions to the UPDATING status while they are processed.</p>

        Args:
            registry_id (str): <p>The identifier of the registry to update (ARN or ID)</p>
            name (str, optional): <p>The updated name of the registry</p>
            description (capo_agent_registry_control.types.updated_description.UpdatedDescription, optional): <p>The updated description of the registry</p>
            discovery_configuration (capo_agent_registry_control.types.updated_discovery_configuration.UpdatedDiscoveryConfiguration, optional): <p>The updated discovery configuration. Changing the discovery authorization can break existing consumers that rely on the previous authorization type.</p>
            approval_configuration (capo_agent_registry_control.types.updated_approval_configuration.UpdatedApprovalConfiguration, optional): <p>The updated approval configuration. The change applies only to records that move to PENDING_APPROVAL after the update; records already in PENDING_APPROVAL are unaffected.</p>
            custom_metadata_schema_configuration (capo_agent_registry_control.types.updated_custom_metadata_schema_configuration.UpdatedCustomMetadataSchemaConfiguration, optional): <p>The new custom metadata schema configuration, which replaces the current one. You can add fields and allowed values, but you can't remove a field or an allowed value, or change a field's type.</p>
            auto_detection_configuration (capo_agent_registry_control.types.updated_auto_detection_configuration.UpdatedAutoDetectionConfiguration, optional): <p>The updated auto-detection configuration for the registry, with PATCH semantics. Omit this field to leave the current configuration unchanged. Supply an empty wrapper to unset it. Supply <code>optionalValue</code> to replace it.</p>
            record_visibility_configuration (capo_agent_registry_control.types.record_visibility_configuration_update.RecordVisibilityConfigurationUpdate, optional): <p>The change to the registry's record visibility configuration. Omit this field to leave the configuration unchanged, unless a failed update left a <code>pending</code> change. To use this field, you must also have the <code>agent-registry:PutRecordVisibilityConfiguration</code> permission on the registry.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.update_registry_request.UpdateRegistryRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.update_registry_response.UpdateRegistryResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.update_registry

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.update_registry.async_update_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry_control.types.update_registry_request.UpdateRegistryRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.update_registry_request

            return capo_agent_registry_control.types.update_registry_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_agent_registry_control.types.update_registry_response.UpdateRegistryResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.update_registry_response

            return capo_agent_registry_control.types.update_registry_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateRegistry",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_agent_registry_control.types.update_registry_request.UpdateRegistryRequest = {
            "registry_id": registry_id
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if discovery_configuration is not None:
            input_["discovery_configuration"] = discovery_configuration
        if approval_configuration is not None:
            input_["approval_configuration"] = approval_configuration
        if custom_metadata_schema_configuration is not None:
            input_["custom_metadata_schema_configuration"] = (
                custom_metadata_schema_configuration
            )
        if auto_detection_configuration is not None:
            input_["auto_detection_configuration"] = auto_detection_configuration
        if record_visibility_configuration is not None:
            input_["record_visibility_configuration"] = record_visibility_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_registry(
        self,
        *,
        registry_id: "capo_agent_registry_control.types.registry_identifier.RegistryIdentifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.delete_registry_response.DeleteRegistryResponse":
        """<p>Deletes a registry. Deletion is asynchronous: the registry transitions to the DELETING status and is removed along with its registry records.</p>

        Args:
            registry_id (str): <p>The identifier of the registry to delete (ARN or ID)</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.delete_registry_request.DeleteRegistryRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.delete_registry_response.DeleteRegistryResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.delete_registry

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.delete_registry.async_delete_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRegistry")
        )
        input_: capo_agent_registry_control.types.delete_registry_request.DeleteRegistryRequest = {
            "registry_id": registry_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_registries(
        self,
        *,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
        filters: Optional[
            "capo_agent_registry_control.types.registry_filter_list.RegistryFilterList"
        ] = None,
    ) -> "capo_agent_registry_control.types.list_registries_response.ListRegistriesResponse":
        """<p>Lists the registries in the caller's account and Region, with optional filtering by status and discovery authorizer type</p>

        Args:
            max_results (int, optional): <p>Maximum number of results to return</p>
            next_token (str, optional): <p>Token for pagination</p>
            filters (list[capo_agent_registry_control.types.registry_filter.RegistryFilter], optional): <p>Filters to apply to the registry list</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.list_registries_request.ListRegistriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.list_registries_response.ListRegistriesResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_registries

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.list_registries.async_list_registries(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.list_registries_response.ListRegistriesResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.list_registries_response

            return capo_agent_registry_control.types.list_registries_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListRegistries", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.list_registries_request.ListRegistriesRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_registries(
        self,
        *,
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
        filters: Optional[
            "capo_agent_registry_control.types.registry_filter_list.RegistryFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_agent_registry_control.types.registry_summary.RegistrySummary]":
        _token = next_token
        while True:
            _response = await self.list_registries(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                filters=filters,
            )
            _page = _resolve_path(_response, ("registries",))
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
