"""Generated from Smithy shape ``com.amazonaws.rtbfabric#RTBFabric``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_rtbfabric._auth._signers
import capo_rtbfabric._auth._sigv4
from capo_rtbfabric._async import anysleep
from capo_rtbfabric._auth._identity import Credentials
from capo_rtbfabric._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_rtbfabric._auth._zapros_handler import AuthMiddleware
from capo_rtbfabric._pagination import resolve_path as _resolve_path
from capo_rtbfabric._resources.rtb_fabric.gateway import AsyncGateway
from capo_rtbfabric._resources.rtb_fabric.requester_gateway import AsyncRequesterGateway
from capo_rtbfabric._resources.rtb_fabric.responder_gateway import AsyncResponderGateway
from capo_rtbfabric._services._aws_config import aaws_config
from capo_rtbfabric._services._pipeline import (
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
from capo_rtbfabric._waiters import path_matches
from capo_rtbfabric.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_rtbfabric.types.accept_link_request
    import capo_rtbfabric.types.accept_link_response
    import capo_rtbfabric.types.acm_certificate_arn
    import capo_rtbfabric.types.associate_certificate_request
    import capo_rtbfabric.types.associate_certificate_response
    import capo_rtbfabric.types.available_module_summary
    import capo_rtbfabric.types.available_module_version_summary
    import capo_rtbfabric.types.certificate_association_summary
    import capo_rtbfabric.types.client_routing_policy
    import capo_rtbfabric.types.client_token
    import capo_rtbfabric.types.create_inbound_external_link_request
    import capo_rtbfabric.types.create_inbound_external_link_response
    import capo_rtbfabric.types.create_link_request
    import capo_rtbfabric.types.create_link_response
    import capo_rtbfabric.types.create_link_routing_rule_request
    import capo_rtbfabric.types.create_link_routing_rule_response
    import capo_rtbfabric.types.create_outbound_external_link_request
    import capo_rtbfabric.types.create_outbound_external_link_response
    import capo_rtbfabric.types.create_requester_gateway_request
    import capo_rtbfabric.types.create_requester_gateway_response
    import capo_rtbfabric.types.create_responder_gateway_request
    import capo_rtbfabric.types.create_responder_gateway_response
    import capo_rtbfabric.types.delete_inbound_external_link_request
    import capo_rtbfabric.types.delete_inbound_external_link_response
    import capo_rtbfabric.types.delete_link_request
    import capo_rtbfabric.types.delete_link_response
    import capo_rtbfabric.types.delete_link_routing_rule_request
    import capo_rtbfabric.types.delete_link_routing_rule_response
    import capo_rtbfabric.types.delete_outbound_external_link_request
    import capo_rtbfabric.types.delete_outbound_external_link_response
    import capo_rtbfabric.types.delete_requester_gateway_request
    import capo_rtbfabric.types.delete_requester_gateway_response
    import capo_rtbfabric.types.delete_responder_gateway_request
    import capo_rtbfabric.types.delete_responder_gateway_response
    import capo_rtbfabric.types.disassociate_certificate_request
    import capo_rtbfabric.types.disassociate_certificate_response
    import capo_rtbfabric.types.domain_name
    import capo_rtbfabric.types.flow_list
    import capo_rtbfabric.types.gateway_id
    import capo_rtbfabric.types.gateway_type
    import capo_rtbfabric.types.get_available_module_request
    import capo_rtbfabric.types.get_available_module_response
    import capo_rtbfabric.types.get_available_module_version_request
    import capo_rtbfabric.types.get_available_module_version_response
    import capo_rtbfabric.types.get_certificate_association_request
    import capo_rtbfabric.types.get_certificate_association_response
    import capo_rtbfabric.types.get_inbound_external_link_request
    import capo_rtbfabric.types.get_inbound_external_link_response
    import capo_rtbfabric.types.get_link_request
    import capo_rtbfabric.types.get_link_response
    import capo_rtbfabric.types.get_link_routing_rule_request
    import capo_rtbfabric.types.get_link_routing_rule_response
    import capo_rtbfabric.types.get_outbound_external_link_request
    import capo_rtbfabric.types.get_outbound_external_link_response
    import capo_rtbfabric.types.get_requester_gateway_request
    import capo_rtbfabric.types.get_requester_gateway_response
    import capo_rtbfabric.types.get_responder_gateway_request
    import capo_rtbfabric.types.get_responder_gateway_response
    import capo_rtbfabric.types.get_update_request
    import capo_rtbfabric.types.get_update_response
    import capo_rtbfabric.types.link_attributes
    import capo_rtbfabric.types.link_id
    import capo_rtbfabric.types.link_log_settings
    import capo_rtbfabric.types.link_routing_rule_summary
    import capo_rtbfabric.types.link_timeout_in_millis
    import capo_rtbfabric.types.list_available_module_versions_request
    import capo_rtbfabric.types.list_available_module_versions_response
    import capo_rtbfabric.types.list_available_modules_request
    import capo_rtbfabric.types.list_available_modules_response
    import capo_rtbfabric.types.list_certificate_associations_request
    import capo_rtbfabric.types.list_certificate_associations_response
    import capo_rtbfabric.types.list_link_routing_rules_request
    import capo_rtbfabric.types.list_link_routing_rules_response
    import capo_rtbfabric.types.list_links_request
    import capo_rtbfabric.types.list_links_response
    import capo_rtbfabric.types.list_links_response_structure
    import capo_rtbfabric.types.list_requester_gateways_request
    import capo_rtbfabric.types.list_requester_gateways_response
    import capo_rtbfabric.types.list_responder_gateways_request
    import capo_rtbfabric.types.list_responder_gateways_response
    import capo_rtbfabric.types.list_tags_for_resource_request
    import capo_rtbfabric.types.list_tags_for_resource_response
    import capo_rtbfabric.types.list_updates_request
    import capo_rtbfabric.types.list_updates_response
    import capo_rtbfabric.types.listener_config
    import capo_rtbfabric.types.lock_token
    import capo_rtbfabric.types.managed_endpoint_configuration
    import capo_rtbfabric.types.module_configuration_list
    import capo_rtbfabric.types.module_id
    import capo_rtbfabric.types.module_version_status
    import capo_rtbfabric.types.protocol
    import capo_rtbfabric.types.put_link_flows_request
    import capo_rtbfabric.types.put_link_flows_response
    import capo_rtbfabric.types.reject_link_request
    import capo_rtbfabric.types.reject_link_response
    import capo_rtbfabric.types.rtb_taggable_resource_arn
    import capo_rtbfabric.types.rule_condition
    import capo_rtbfabric.types.rule_id
    import capo_rtbfabric.types.rule_priority
    import capo_rtbfabric.types.security_group_id_list
    import capo_rtbfabric.types.semantic_version
    import capo_rtbfabric.types.subnet_id_list
    import capo_rtbfabric.types.subscription_type
    import capo_rtbfabric.types.tag_key_list
    import capo_rtbfabric.types.tag_resource_request
    import capo_rtbfabric.types.tag_resource_response
    import capo_rtbfabric.types.tags_map
    import capo_rtbfabric.types.trust_store_configuration
    import capo_rtbfabric.types.untag_resource_request
    import capo_rtbfabric.types.untag_resource_response
    import capo_rtbfabric.types.update_id
    import capo_rtbfabric.types.update_link_module_flow_request
    import capo_rtbfabric.types.update_link_module_flow_response
    import capo_rtbfabric.types.update_link_request
    import capo_rtbfabric.types.update_link_response
    import capo_rtbfabric.types.update_link_routing_rule_request
    import capo_rtbfabric.types.update_link_routing_rule_response
    import capo_rtbfabric.types.update_requester_gateway_request
    import capo_rtbfabric.types.update_requester_gateway_response
    import capo_rtbfabric.types.update_responder_gateway_request
    import capo_rtbfabric.types.update_responder_gateway_response
    import capo_rtbfabric.types.update_status
    import capo_rtbfabric.types.update_summary
    import capo_rtbfabric.types.update_type
    import capo_rtbfabric.types.url
    import capo_rtbfabric.types.vpc_id


class AsyncRTBFabricClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncRTBFabricClient:
    """A client for the ``RTBFabric`` service.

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
        self._config = AsyncRTBFabricClientConfig(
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

        # resources
        self.gateway = AsyncGateway(self)
        self.requester_gateway = AsyncRequesterGateway(self)
        self.responder_gateway = AsyncResponderGateway(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncRTBFabricClientConfig = config_overrides or {}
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

    async def get_available_module(
        self,
        *,
        module_id: "capo_rtbfabric.types.module_id.ModuleId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> (
        "capo_rtbfabric.types.get_available_module_response.GetAvailableModuleResponse"
    ):
        """<p>Returns a module that you can attach. If you can't attach the module, the operation returns ResourceNotFoundException, the same as for a missing one.</p>

        Args:
            module_id (str): <p>The module's ID.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a module
            Gets a Marketplace module that you can attach.

            >>> await client.get_available_module(module_id='module-8kq2p9wx3fnv1c5htj7bd0ral')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_available_module_request.GetAvailableModuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_available_module_response.GetAvailableModuleResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_available_module

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_available_module.async_get_available_module(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAvailableModule")
        )
        input_: capo_rtbfabric.types.get_available_module_request.GetAvailableModuleRequest = {
            "module_id": module_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_available_module_version(
        self,
        *,
        module_id: "capo_rtbfabric.types.module_id.ModuleId",
        version: "capo_rtbfabric.types.semantic_version.SemanticVersion",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_available_module_version_response.GetAvailableModuleVersionResponse":
        """<p>Returns an ACTIVE or DEPRECATED version of a module that you can attach. If you can't attach the module, or the version is in another status, the operation returns ResourceNotFoundException, the same as for a missing one.</p>

        Args:
            module_id (str): <p>The module's ID.</p>
            version (str): <p>The version.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a module version
            Gets a version of a module that you can attach, with what it can do and the parameters it accepts.

            >>> await client.get_available_module_version(module_id='module-8kq2p9wx3fnv1c5htj7bd0ral', version='1.2.0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_available_module_version_request.GetAvailableModuleVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_available_module_version_response.GetAvailableModuleVersionResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_available_module_version

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_available_module_version.async_get_available_module_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAvailableModuleVersion")
        )
        input_: capo_rtbfabric.types.get_available_module_version_request.GetAvailableModuleVersionRequest = {
            "module_id": module_id,
            "version": version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_available_modules(
        self,
        *,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        subscription_type: Optional[
            "capo_rtbfabric.types.subscription_type.SubscriptionType"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_rtbfabric.types.list_available_modules_response.ListAvailableModulesResponse":
        """<p>Lists the modules that you can attach, newest first by <code>createdAt</code>. Results are paginated. Use <code>nextToken</code> to get the next page.</p>

        Args:
            subscription_type (capo_rtbfabric.types.subscription_type.SubscriptionType, optional): <p>Lists only modules that you have access to this way.</p>
            max_results (int, optional): <p>The maximum number of results for each page, from 1 to 10. The default is 10.</p>
            next_token (str, optional): <p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours; using an expired token fails with ValidationException.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the modules you subscribe to through AWS Marketplace
            Lists the Marketplace modules that you can attach.

            >>> await client.list_available_modules(subscription_type='MARKETPLACE', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_available_modules_request.ListAvailableModulesRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_available_modules_response.ListAvailableModulesResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_available_modules

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_available_modules.async_list_available_modules(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAvailableModules")
        )
        input_: capo_rtbfabric.types.list_available_modules_request.ListAvailableModulesRequest = {}
        if subscription_type is not None:
            input_["subscription_type"] = subscription_type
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

    async def iter_list_available_modules(
        self,
        *,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        subscription_type: Optional[
            "capo_rtbfabric.types.subscription_type.SubscriptionType"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_rtbfabric.types.available_module_summary.AvailableModuleSummary]":
        _token = next_token
        while True:
            _response = await self.list_available_modules(
                config_overrides=config_overrides,
                subscription_type=subscription_type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("modules",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_available_module_versions(
        self,
        *,
        module_id: "capo_rtbfabric.types.module_id.ModuleId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        status: Optional[
            "capo_rtbfabric.types.module_version_status.ModuleVersionStatus"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_rtbfabric.types.list_available_module_versions_response.ListAvailableModuleVersionsResponse":
        """<p>Lists the ACTIVE and DEPRECATED versions of a module that you can attach, highest version first (numerically by MAJOR, then MINOR, then PATCH). If you can't attach the module, the operation returns ResourceNotFoundException, the same as for a missing one. If the module has no ACTIVE or DEPRECATED versions, the operation returns an empty list. The operation lists DEPRECATED versions so that you can inspect one that you've attached, but you can't attach them. Results are paginated. Use <code>nextToken</code> to get the next page.</p>

        Args:
            module_id (str): <p>The module's ID.</p>
            status (capo_rtbfabric.types.module_version_status.ModuleVersionStatus, optional): <p>Lists only versions in this status. Only ACTIVE and DEPRECATED versions are listed, so another value returns an empty list.</p>
            max_results (int, optional): <p>The maximum number of results for each page, from 1 to 10. The default is 10.</p>
            next_token (str, optional): <p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours; using an expired token fails with ValidationException.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List a module's versions
            Lists the versions of a module that you can attach, highest version first.

            >>> await client.list_available_module_versions(module_id='module-8kq2p9wx3fnv1c5htj7bd0ral', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_available_module_versions_request.ListAvailableModuleVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_available_module_versions_response.ListAvailableModuleVersionsResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_available_module_versions

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_available_module_versions.async_list_available_module_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAvailableModuleVersions")
        )
        input_: capo_rtbfabric.types.list_available_module_versions_request.ListAvailableModuleVersionsRequest = {
            "module_id": module_id
        }
        if status is not None:
            input_["status"] = status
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

    async def iter_list_available_module_versions(
        self,
        *,
        module_id: "capo_rtbfabric.types.module_id.ModuleId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        status: Optional[
            "capo_rtbfabric.types.module_version_status.ModuleVersionStatus"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_rtbfabric.types.available_module_version_summary.AvailableModuleVersionSummary]":
        _token = next_token
        while True:
            _response = await self.list_available_module_versions(
                config_overrides=config_overrides,
                module_id=module_id,
                status=status,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("versions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_requester_gateways(
        self,
        *,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_rtbfabric.types.list_requester_gateways_response.ListRequesterGatewaysResponse":
        """<p>Lists requester gateways.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results that are returned per call. You can use <code>nextToken</code> to obtain further pages of results.</p> <p>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum.</p>
            next_token (str, optional): <p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>

        Raises:
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List requester gateways with default pagination
            Lists requester gateways using default pagination settings

            >>> await client.list_requester_gateways(max_results=10)
            List requester gateways with pagination token
            Lists requester gateways using a pagination token to get the next page

            >>> await client.list_requester_gateways(max_results=5, next_token='eyJsYXN0RXZhbHVhdGVkS2V5Ijp7ImlkIjp7IlMiOiJydGJhcHAtcmVxLTEyMzQ1In19fQ==')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_requester_gateways_request.ListRequesterGatewaysRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_requester_gateways_response.ListRequesterGatewaysResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_requester_gateways

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_requester_gateways.async_list_requester_gateways(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRequesterGateways")
        )
        input_: capo_rtbfabric.types.list_requester_gateways_request.ListRequesterGatewaysRequest = {}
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

    async def iter_list_requester_gateways(
        self,
        *,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_rtbfabric.types.gateway_id.GatewayId]":
        _token = next_token
        while True:
            _response = await self.list_requester_gateways(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("gateway_ids",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_responder_gateways(
        self,
        *,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_rtbfabric.types.list_responder_gateways_response.ListResponderGatewaysResponse":
        """<p>Lists reponder gateways.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results that are returned per call. You can use <code>nextToken</code> to obtain further pages of results.</p> <p>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum.</p>
            next_token (str, optional): <p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>

        Raises:
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List responder gateways with default pagination
            Lists responder gateways using default pagination settings

            >>> await client.list_responder_gateways(max_results=10)
            List responder gateways with pagination token
            Lists responder gateways using a pagination token to get the next page

            >>> await client.list_responder_gateways(max_results=3, next_token='eyJsYXN0RXZhbHVhdGVkS2V5Ijp7ImlkIjp7IlMiOiJydGJhcHAtcmVzcC01NDMyMSJ9fX0=')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_responder_gateways_request.ListResponderGatewaysRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_responder_gateways_response.ListResponderGatewaysResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_responder_gateways

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_responder_gateways.async_list_responder_gateways(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResponderGateways")
        )
        input_: capo_rtbfabric.types.list_responder_gateways_request.ListResponderGatewaysRequest = {}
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

    async def iter_list_responder_gateways(
        self,
        *,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_rtbfabric.types.gateway_id.GatewayId]":
        _token = next_token
        while True:
            _response = await self.list_responder_gateways(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("gateway_ids",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_rtbfabric.types.rtb_taggable_resource_arn.RtbTaggableResourceArn",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists tags for a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource for which you want to retrieve tags.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List tags for a resource
            Lists tags for a resource

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:rtbfabric:us-east-1:123456789012:gateway/rtb-gw-12345678')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_rtbfabric.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: "capo_rtbfabric.types.rtb_taggable_resource_arn.RtbTaggableResourceArn",
        tags: "capo_rtbfabric.types.tags_map.TagsMap",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.tag_resource_response.TagResourceResponse":
        """<p>Assigns one or more tags (key-value pairs) to the specified resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to tag.</p>
            tags (dict[str, str]): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Add tags to a resource
            Adds tags to a resource

            >>> await client.tag_resource(resource_arn='arn:aws:rtbfabric:us-east-1:123456789012:gateway/rtb-gw-12345678', tags={'Environment': 'Production', 'Team': 'RTB'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.tag_resource

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_rtbfabric.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_rtbfabric.types.rtb_taggable_resource_arn.RtbTaggableResourceArn",
        tag_keys: "capo_rtbfabric.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes a tag or tags from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to untag.</p>
            tag_keys (list[str]): <p>The keys of the key-value pairs for the tag or tags you want to remove from the specified resource.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Remove tags from a resource
            Removes tags from a resource

            >>> await client.untag_resource(resource_arn='arn:aws:rtbfabric:us-east-1:123456789012:gateway/rtb-gw-12345678', tag_keys=['Environment', 'Team'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.untag_resource

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_rtbfabric.types.untag_resource_request.UntagResourceRequest = {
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

    async def create_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        peer_gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        log_settings: "capo_rtbfabric.types.link_log_settings.LinkLogSettings",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        attributes: Optional[
            "capo_rtbfabric.types.link_attributes.LinkAttributes"
        ] = None,
        http_responder_allowed: Optional[bool] = None,
        tags: Optional["capo_rtbfabric.types.tags_map.TagsMap"] = None,
        timeout_in_millis: Optional[
            "capo_rtbfabric.types.link_timeout_in_millis.LinkTimeoutInMillis"
        ] = None,
    ) -> "capo_rtbfabric.types.create_link_response.CreateLinkResponse":
        """<p>Creates a new link between gateways.</p> <p>Establishes a connection that allows gateways to communicate and exchange bid requests and responses.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            peer_gateway_id (str): <p>The unique identifier of the peer gateway.</p>
            attributes (capo_rtbfabric.types.link_attributes.LinkAttributes, optional): <p>Attributes of the link.</p>
            http_responder_allowed (bool, optional): <p>Boolean to specify if an HTTP responder is allowed.</p>
            tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>
            log_settings (capo_rtbfabric.types.link_log_settings.LinkLogSettings): <p>Application log settings for the link. This value is required. Under <code>applicationLogs.sampling</code>, the <code>errorLog</code> and <code>filterLog</code> fields set the percentage of eligible events to log. Valid values range from <code>0</code> through <code>100</code>. To turn off application logs, set both fields to <code>0</code>, as in <code>{"applicationLogs":{"sampling":{"errorLog":0,"filterLog":0}}}</code>.</p>
            timeout_in_millis (int, optional): <p>The timeout value in milliseconds.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a standard link between gateways
            Creates a new link between two RTB applications. Requires peerGatewayId to specify the target gateway.

            >>> await client.create_link(gateway_id='rtb-gw-12345678', peer_gateway_id='rtb-gw-87654321', log_settings={'applicationLogs': {'sampling': {'errorLog': 100.0, 'filterLog': 0.0}}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.create_link_request.CreateLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.create_link_response.CreateLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.create_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.create_link.async_create_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateLink")
        )
        input_: capo_rtbfabric.types.create_link_request.CreateLinkRequest = {
            "gateway_id": gateway_id,
            "peer_gateway_id": peer_gateway_id,
            "log_settings": log_settings,
        }
        if attributes is not None:
            input_["attributes"] = attributes
        if http_responder_allowed is not None:
            input_["http_responder_allowed"] = http_responder_allowed
        if tags is not None:
            input_["tags"] = tags
        if timeout_in_millis is not None:
            input_["timeout_in_millis"] = timeout_in_millis

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_link_response.GetLinkResponse":
        """<p>Retrieves information about a link between gateways.</p> <p>Returns detailed information about the link configuration, status, and associated gateways.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get link details
            Retrieves details of a specific link

            >>> await client.get_link(gateway_id='rtb-gw-12345678', link_id='link-87654321')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_link_request.GetLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_link_response.GetLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_link.async_get_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLink")
        )
        input_: capo_rtbfabric.types.get_link_request.GetLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_link_accepted(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_link_response.GetLinkResponse":
        """Wait for link_accepted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_link_response.GetLinkResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_link(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "link_accepted",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACCEPTED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "REJECTED"
            ):
                raise WaiterFailedError(
                    "link_accepted",
                    "output status stringEquals REJECTED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "link_accepted", "output status stringEquals FAILED (state=failure)"
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                raise WaiterFailedError(
                    "link_accepted",
                    "output status stringEquals DELETED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("link_accepted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_link_active(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_link_response.GetLinkResponse":
        """Wait for link_active.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_link_response.GetLinkResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_link(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "link_active",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "REJECTED"
            ):
                raise WaiterFailedError(
                    "link_active", "output status stringEquals REJECTED (state=failure)"
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "link_active", "output status stringEquals FAILED (state=failure)"
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                raise WaiterFailedError(
                    "link_active", "output status stringEquals DELETED (state=failure)"
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("link_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_link_deleted(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_link_response.GetLinkResponse":
        """Wait for link_deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_link_response.GetLinkResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_link(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "link_deleted",
                    "output status stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "link_deleted", "output status stringEquals FAILED (state=failure)"
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "REJECTED"
            ):
                raise WaiterFailedError(
                    "link_deleted",
                    "output status stringEquals REJECTED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("link_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def delete_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.delete_link_response.DeleteLinkResponse":
        """<p>Deletes a link between gateways.</p> <p>Permanently removes the connection between gateways. This action cannot be undone.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a link
            Deletes an existing link

            >>> await client.delete_link(gateway_id='rtb-gw-12345678', link_id='link-87654321')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.delete_link_request.DeleteLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.delete_link_response.DeleteLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.delete_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.delete_link.async_delete_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLink")
        )
        input_: capo_rtbfabric.types.delete_link_request.DeleteLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_links(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_rtbfabric.types.list_links_response.ListLinksResponse":
        """<p>Lists links associated with gateways.</p> <p>Returns a list of all links for the specified gateways, including their status and configuration details.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            next_token (str, optional): <p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>
            max_results (int, optional): <p>The maximum number of results that are returned per call. You can use <code>nextToken</code> to obtain further pages of results.</p> <p>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List links for a gateway
            Lists all links for the specified gateway

            >>> await client.list_links(gateway_id='rtb-gw-12345678', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_links_request.ListLinksRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_links_response.ListLinksResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_links

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_links.async_list_links(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLinks")
        )
        input_: capo_rtbfabric.types.list_links_request.ListLinksRequest = {
            "gateway_id": gateway_id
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

    async def iter_list_links(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_rtbfabric.types.list_links_response_structure.ListLinksResponseStructure]":
        _token = next_token
        while True:
            _response = await self.list_links(
                config_overrides=config_overrides,
                gateway_id=gateway_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("links",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def accept_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        log_settings: "capo_rtbfabric.types.link_log_settings.LinkLogSettings",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        attributes: Optional[
            "capo_rtbfabric.types.link_attributes.LinkAttributes"
        ] = None,
        timeout_in_millis: Optional[
            "capo_rtbfabric.types.link_timeout_in_millis.LinkTimeoutInMillis"
        ] = None,
    ) -> "capo_rtbfabric.types.accept_link_response.AcceptLinkResponse":
        """<p>Accepts a link request between gateways.</p> <p>When a requester gateway requests to link with a responder gateway, the responder can use this operation to accept the link request and establish the connection.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            attributes (capo_rtbfabric.types.link_attributes.LinkAttributes, optional): <p>Attributes of the link.</p>
            log_settings (capo_rtbfabric.types.link_log_settings.LinkLogSettings): <p>Settings for the application logs.</p>
            timeout_in_millis (int, optional): <p>The timeout value in milliseconds.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Accept a link request
            Accepts a link request from requester gateway

            >>> await client.accept_link(gateway_id='rtb-gw-12345678', link_id='link-87654321', log_settings={'applicationLogs': {'sampling': {'errorLog': 100.0, 'filterLog': 0.0}}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.accept_link_request.AcceptLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.accept_link_response.AcceptLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.accept_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.accept_link.async_accept_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AcceptLink")
        )
        input_: capo_rtbfabric.types.accept_link_request.AcceptLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
            "log_settings": log_settings,
        }
        if attributes is not None:
            input_["attributes"] = attributes
        if timeout_in_millis is not None:
            input_["timeout_in_millis"] = timeout_in_millis

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_link_flows(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        lock_token: "capo_rtbfabric.types.lock_token.LockToken",
        flows: "capo_rtbfabric.types.flow_list.FlowList",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional["capo_rtbfabric.types.client_token.ClientToken"] = None,
    ) -> "capo_rtbfabric.types.put_link_flows_response.PutLinkFlowsResponse":
        """<p>Replaces a link's flow configuration. The change applies asynchronously. The call returns once the change is accepted, and the link serves its prior flows until the update commits atomically. RTB Fabric validates the request before accepting it, and a request that fails validation changes nothing. After the call, use GetLink. Once the change completes, the link's status is ACTIVE again and its flows show the change.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry with the same token and parameters, you get the original response without an error. If you retry with the same token but different parameters, the call fails with ValidationException. If you don't provide a token, the SDK generates one, and RTB Fabric remembers it for 8 hours. A retry returns the original <code>updateId</code> before <code>lockToken</code> is checked.</p>
            lock_token (str): <p>The concurrency token that you read from GetLink. If the link changed since that read, by any operation, the call fails with ConflictException.</p>
            flows (list[capo_rtbfabric.types.flow.Flow]): <p>The link's flows, replacing the current ones. An empty list removes every flow.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Attach a filter module in one sequential flow

            >>> await client.put_link_flows(gateway_id='rtb-gw-a1b2c3d4e5', link_id='link-f6g7h8i9j0', client_token='3f1c2a7e-0b5d-4c1e-9a8f-2d6b7e9c0a14', lock_token='c2VxPTQy', flows=[{'name': 'main', 'pipeline': {'sequential': {'modules': [{'name': 'domain-filter', 'moduleVersionArn': 'arn:aws:rtbfabric:us-east-1::modules/module-a1b2c3d4e5f6g7h8i9j0k1l2m/versions/1.2.0', 'selectedActions': ['FILTER']}]}}}])
            Run enrichment modules concurrently in a phased flow
            Filters first, then runs two enrichment modules at the same time. The second phase costs the slower of the two modules rather than their sum. Both enrichment modules fail open, so a slow vendor drops its enrichment instead of losing the bid.

            >>> await client.put_link_flows(gateway_id='rtb-gw-12345678', link_id='link-87654321', client_token='6b1d84f2-0a97-4e53-b8c1-3d5f7a2e9048', lock_token='lt-7f3a9c2e1b', flows=[{'name': 'default', 'pipeline': {'phased': {'phases': [{'modules': [{'name': 'GeoFilter', 'moduleVersionArn': 'arn:aws:rtbfabric:us-east-1::modules/module-openrtbAttributeFilter/versions/2.0.0', 'failureMode': 'CLOSED', 'configurationValues': '{"filterType":"INCLUDE","filterConfiguration":[{"criteria":[{"path":"$.device.geo.country","values":["USA"]}]}]}'}]}, {'modules': [{'name': 'IVTDetection', 'moduleVersionArn': 'arn:aws:rtbfabric:us-east-1::modules/module-0a1b2c3d4e5f/versions/1.0.0', 'failureMode': 'OPEN', 'configurationValues': '{"threshold":0.7}'}, {'name': 'Viewability', 'moduleVersionArn': 'arn:aws:rtbfabric:us-east-1::modules/module-9f8e7d6c5b4a/versions/1.0.0', 'failureMode': 'OPEN'}]}]}}}])
            Detach every module from a link
            Puts an empty set of flows. There is no separate detach operation: removal is expressed by putting the flows the caller wants to keep, and keeping none removes all of them.

            >>> await client.put_link_flows(gateway_id='rtb-gw-12345678', link_id='link-87654321', client_token='9c4e2a71-5d38-4b0f-8e62-7f1a4c9d3b05', lock_token='lt-7f3a9c2e1b', flows=[])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.put_link_flows_request.PutLinkFlowsRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.put_link_flows_response.PutLinkFlowsResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.put_link_flows

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.put_link_flows.async_put_link_flows(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutLinkFlows")
        )
        input_: capo_rtbfabric.types.put_link_flows_request.PutLinkFlowsRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
            "lock_token": lock_token,
            "flows": flows,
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

    async def reject_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.reject_link_response.RejectLinkResponse":
        """<p>Rejects a link request between gateways.</p> <p>When a requester gateway requests to link with a responder gateway, the responder can use this operation to decline the link request.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Reject a link request
            Rejects a requested link request

            >>> await client.reject_link(gateway_id='rtb-gw-12345678', link_id='link-87654321')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.reject_link_request.RejectLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.reject_link_response.RejectLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.reject_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.reject_link.async_reject_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RejectLink")
        )
        input_: capo_rtbfabric.types.reject_link_request.RejectLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        log_settings: Optional[
            "capo_rtbfabric.types.link_log_settings.LinkLogSettings"
        ] = None,
        timeout_in_millis: Optional[
            "capo_rtbfabric.types.link_timeout_in_millis.LinkTimeoutInMillis"
        ] = None,
        client_token: Optional[str] = None,
    ) -> "capo_rtbfabric.types.update_link_response.UpdateLinkResponse":
        """<p>Updates the configuration of a link between gateways.</p> <p>Allows you to modify settings and parameters for an existing link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            log_settings (capo_rtbfabric.types.link_log_settings.LinkLogSettings, optional): <p>Settings for the application logs.</p>
            timeout_in_millis (int, optional): <p>The timeout value in milliseconds.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier for the request. The SDK generates one when you don't.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update link settings
            Updates configuration settings for an existing link

            >>> await client.update_link(gateway_id='rtb-gw-12345678', link_id='link-87654321', log_settings={'applicationLogs': {'sampling': {'errorLog': 100.0, 'filterLog': 10.0}}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.update_link_request.UpdateLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.update_link_response.UpdateLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.update_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.update_link.async_update_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateLink")
        )
        input_: capo_rtbfabric.types.update_link_request.UpdateLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
        }
        if log_settings is not None:
            input_["log_settings"] = log_settings
        if timeout_in_millis is not None:
            input_["timeout_in_millis"] = timeout_in_millis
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

    async def update_link_module_flow(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        modules: "capo_rtbfabric.types.module_configuration_list.ModuleConfigurationList",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional[str] = None,
    ) -> "capo_rtbfabric.types.update_link_module_flow_response.UpdateLinkModuleFlowResponse":
        """<p>Updates a link module flow.</p>

        Args:
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            modules (list[capo_rtbfabric.types.module_configuration.ModuleConfiguration]): <p>The configuration of a module.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update link module flow
            Update link module flow for link

            >>> await client.update_link_module_flow(gateway_id='rtb-gw-12345678', link_id='link-87654321', client_token='randomClientToken', modules=[{'name': 'noBidModule', 'version': '1dot0dot0', 'dependsOn': [], 'moduleParameters': {'noBid': {'reason': 'test', 'reasonCode': 1, 'passThroughPercentage': 50.0}}}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.update_link_module_flow_request.UpdateLinkModuleFlowRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.update_link_module_flow_response.UpdateLinkModuleFlowResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.update_link_module_flow

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.update_link_module_flow.async_update_link_module_flow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateLinkModuleFlow")
        )
        input_: capo_rtbfabric.types.update_link_module_flow_request.UpdateLinkModuleFlowRequest = {
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "gateway_id": gateway_id,
            "link_id": link_id,
            "modules": modules,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_link_routing_rule(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        priority: "capo_rtbfabric.types.rule_priority.RulePriority",
        conditions: "capo_rtbfabric.types.rule_condition.RuleCondition",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional[str] = None,
        tags: Optional["capo_rtbfabric.types.tags_map.TagsMap"] = None,
    ) -> "capo_rtbfabric.types.create_link_routing_rule_response.CreateLinkRoutingRuleResponse":
        """<p>Creates a routing rule for a link.</p> <p>Routing rules use priority-based evaluation where lower priority numbers are evaluated first. Each rule specifies conditions that must all match for the rule to apply.</p>

        Args:
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            priority (int): <p>The priority of the routing rule. Lower numbers are evaluated first. Valid values are 1 to 1000. Priority must be unique among non-deleted rules within a link.</p>
            conditions (capo_rtbfabric.types.rule_condition.RuleCondition): <p>The conditions for the routing rule. All specified fields must match for the rule to apply. At least one condition field must be set.</p>
            tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a link routing rule
            Create a routing rule with host header and path prefix conditions

            >>> await client.create_link_routing_rule(gateway_id='rtb-gw-12345678', link_id='link-87654321', priority=10, conditions={'hostHeader': 'api.customer.com', 'pathPrefix': '/openrtb/'}, client_token='550e8400-e29b-41d4-a716-446655440000')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.create_link_routing_rule_request.CreateLinkRoutingRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.create_link_routing_rule_response.CreateLinkRoutingRuleResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.create_link_routing_rule

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.create_link_routing_rule.async_create_link_routing_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateLinkRoutingRule")
        )
        input_: capo_rtbfabric.types.create_link_routing_rule_request.CreateLinkRoutingRuleRequest = {
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "gateway_id": gateway_id,
            "link_id": link_id,
            "priority": priority,
            "conditions": conditions,
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_link_routing_rule(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        rule_id: "capo_rtbfabric.types.rule_id.RuleId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> (
        "capo_rtbfabric.types.get_link_routing_rule_response.GetLinkRoutingRuleResponse"
    ):
        """<p>Retrieves the details of a routing rule for a link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            rule_id (str): <p>The unique identifier of the routing rule.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get link routing rule details
            Get details of a link routing rule

            >>> await client.get_link_routing_rule(gateway_id='rtb-gw-12345678', link_id='link-87654321', rule_id='rule-abc123def456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_link_routing_rule_request.GetLinkRoutingRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_link_routing_rule_response.GetLinkRoutingRuleResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_link_routing_rule

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_link_routing_rule.async_get_link_routing_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLinkRoutingRule")
        )
        input_: capo_rtbfabric.types.get_link_routing_rule_request.GetLinkRoutingRuleRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
            "rule_id": rule_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_link_routing_rule_active(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        rule_id: "capo_rtbfabric.types.rule_id.RuleId",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> (
        "capo_rtbfabric.types.get_link_routing_rule_response.GetLinkRoutingRuleResponse"
    ):
        """Wait for link_routing_rule_active.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            rule_id (str): <p>The unique identifier of the routing rule.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_link_routing_rule_response.GetLinkRoutingRuleResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_link_routing_rule(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                    rule_id=rule_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "link_routing_rule_active",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "link_routing_rule_active",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                raise WaiterFailedError(
                    "link_routing_rule_active",
                    "output status stringEquals DELETED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("link_routing_rule_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_link_routing_rule_deleted(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        rule_id: "capo_rtbfabric.types.rule_id.RuleId",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_link_routing_rule_response.GetLinkRoutingRuleResponse | ServiceError":
        """Wait for link_routing_rule_deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            rule_id (str): <p>The unique identifier of the routing rule.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_link_routing_rule_response.GetLinkRoutingRuleResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_link_routing_rule(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                    rule_id=rule_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "link_routing_rule_deleted",
                    "output status stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                return op_output
            elif op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "link_routing_rule_deleted",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("link_routing_rule_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_link_routing_rule(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        rule_id: "capo_rtbfabric.types.rule_id.RuleId",
        priority: "capo_rtbfabric.types.rule_priority.RulePriority",
        conditions: "capo_rtbfabric.types.rule_condition.RuleCondition",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional[str] = None,
    ) -> "capo_rtbfabric.types.update_link_routing_rule_response.UpdateLinkRoutingRuleResponse":
        """<p>Updates a routing rule for a link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            rule_id (str): <p>The unique identifier of the routing rule.</p>
            priority (int): <p>The updated priority of the routing rule. Lower numbers are evaluated first. Valid values are 1 to 1000. Priority must be unique among non-deleted rules within a link.</p>
            conditions (capo_rtbfabric.types.rule_condition.RuleCondition): <p>The updated conditions for the routing rule. All specified fields must match for the rule to apply. At least one condition field must be set.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier for the request. The SDK generates one when you don't.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a link routing rule
            Update the conditions of a routing rule

            >>> await client.update_link_routing_rule(gateway_id='rtb-gw-12345678', link_id='link-87654321', rule_id='rule-abc123def456', priority=20, conditions={'hostHeader': 'api.customer.com', 'pathPrefix': '/openrtb/'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.update_link_routing_rule_request.UpdateLinkRoutingRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.update_link_routing_rule_response.UpdateLinkRoutingRuleResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.update_link_routing_rule

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.update_link_routing_rule.async_update_link_routing_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateLinkRoutingRule")
        )
        input_: capo_rtbfabric.types.update_link_routing_rule_request.UpdateLinkRoutingRuleRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
            "rule_id": rule_id,
            "priority": priority,
            "conditions": conditions,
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

    async def delete_link_routing_rule(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        rule_id: "capo_rtbfabric.types.rule_id.RuleId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.delete_link_routing_rule_response.DeleteLinkRoutingRuleResponse":
        """<p>Deletes a routing rule from a link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            rule_id (str): <p>The unique identifier of the routing rule.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a link routing rule
            Delete a link routing rule

            >>> await client.delete_link_routing_rule(gateway_id='rtb-gw-12345678', link_id='link-87654321', rule_id='rule-abc123def456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.delete_link_routing_rule_request.DeleteLinkRoutingRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.delete_link_routing_rule_response.DeleteLinkRoutingRuleResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.delete_link_routing_rule

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.delete_link_routing_rule.async_delete_link_routing_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLinkRoutingRule")
        )
        input_: capo_rtbfabric.types.delete_link_routing_rule_request.DeleteLinkRoutingRuleRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
            "rule_id": rule_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_link_routing_rules(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_rtbfabric.types.list_link_routing_rules_response.ListLinkRoutingRulesResponse":
        """<p>Lists the routing rules for a link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
            next_token (str, optional): <p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>
            max_results (int, optional): <p>The maximum number of results that are returned per call. You can use <code>nextToken</code> to obtain further pages of results.</p> <p>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List link routing rules
            List all routing rules for a link

            >>> await client.list_link_routing_rules(gateway_id='rtb-gw-12345678', link_id='link-87654321', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_link_routing_rules_request.ListLinkRoutingRulesRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_link_routing_rules_response.ListLinkRoutingRulesResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_link_routing_rules

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_link_routing_rules.async_list_link_routing_rules(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLinkRoutingRules")
        )
        input_: capo_rtbfabric.types.list_link_routing_rules_request.ListLinkRoutingRulesRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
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

    async def iter_list_link_routing_rules(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_rtbfabric.types.link_routing_rule_summary.LinkRoutingRuleSummary]":
        _token = next_token
        while True:
            _response = await self.list_link_routing_rules(
                config_overrides=config_overrides,
                gateway_id=gateway_id,
                link_id=link_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("rules",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_update(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        update_id: "capo_rtbfabric.types.update_id.UpdateId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_update_response.GetUpdateResponse":
        """<p>Returns ResourceNotFoundException for an updateId past the 90-day retention window, indistinguishable in the response from an id that never existed.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            update_id (str): <p>The unique identifier of the update.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an update
            Get one routing rule update on a responder gateway

            >>> await client.get_update(gateway_id='rtb-gw-12345678', update_id='update-1a2b3c4d5e6f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_update_request.GetUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_update_response.GetUpdateResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_update

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_update.async_get_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_rtbfabric.types.get_update_response.GetUpdateResponse",
        ) -> dict[str, Any]:
            import capo_rtbfabric.types.get_update_response

            return capo_rtbfabric.types.get_update_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetUpdate", redact_output=_redact_output),
        )
        input_: capo_rtbfabric.types.get_update_request.GetUpdateRequest = {
            "gateway_id": gateway_id,
            "update_id": update_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_updates(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        link_id: Optional["capo_rtbfabric.types.link_id.LinkId"] = None,
        rule_id: Optional["capo_rtbfabric.types.rule_id.RuleId"] = None,
        type: Optional["capo_rtbfabric.types.update_type.UpdateType"] = None,
        status: Optional["capo_rtbfabric.types.update_status.UpdateStatus"] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_rtbfabric.types.list_updates_response.ListUpdatesResponse":
        """<p>Lists the updates on a gateway. Results are paginated. Use <code>nextToken</code> to get the next page.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str, optional): <p>The ID of a link on this gateway, to list only that link's updates. Omit both <code>linkId</code> and <code>ruleId</code> to list the gateway's own updates.</p>
            rule_id (str, optional): <p>The ID of a routing rule, to list only that rule's updates. Requires <code>linkId</code>, because you address a rule through its link. A <code>ruleId</code> without <code>linkId</code> fails with ValidationException.</p>
            type (capo_rtbfabric.types.update_type.UpdateType, optional): <p>Lists only updates of this type.</p>
            status (capo_rtbfabric.types.update_status.UpdateStatus, optional): <p>Lists only updates in this status.</p>
            next_token (str, optional): <p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged.</p>
            max_results (int, optional): <p>The maximum number of results to return for each call.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List a link's updates
            List the updates that targeted one link on a responder gateway

            >>> await client.list_updates(gateway_id='rtb-gw-12345678', link_id='link-87654321', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_updates_request.ListUpdatesRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_updates_response.ListUpdatesResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_updates

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_updates.async_list_updates(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListUpdates")
        )
        input_: capo_rtbfabric.types.list_updates_request.ListUpdatesRequest = {
            "gateway_id": gateway_id
        }
        if link_id is not None:
            input_["link_id"] = link_id
        if rule_id is not None:
            input_["rule_id"] = rule_id
        if type is not None:
            input_["type"] = type
        if status is not None:
            input_["status"] = status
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

    async def iter_list_updates(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        link_id: Optional["capo_rtbfabric.types.link_id.LinkId"] = None,
        rule_id: Optional["capo_rtbfabric.types.rule_id.RuleId"] = None,
        type: Optional["capo_rtbfabric.types.update_type.UpdateType"] = None,
        status: Optional["capo_rtbfabric.types.update_status.UpdateStatus"] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_rtbfabric.types.update_summary.UpdateSummary]":
        _token = next_token
        while True:
            _response = await self.list_updates(
                config_overrides=config_overrides,
                gateway_id=gateway_id,
                link_id=link_id,
                rule_id=rule_id,
                type=type,
                status=status,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("updates",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_requester_gateway(
        self,
        *,
        vpc_id: "capo_rtbfabric.types.vpc_id.VpcId",
        subnet_ids: "capo_rtbfabric.types.subnet_id_list.SubnetIdList",
        security_group_ids: "capo_rtbfabric.types.security_group_id_list.SecurityGroupIdList",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional["capo_rtbfabric.types.tags_map.TagsMap"] = None,
    ) -> "capo_rtbfabric.types.create_requester_gateway_response.CreateRequesterGatewayResponse":
        """<p>Creates a requester gateway.</p>

        Args:
            vpc_id (str): <p>The unique identifier of the Virtual Private Cloud (VPC).</p>
            subnet_ids (list[str]): <p>The unique identifiers of the subnets.</p>
            security_group_ids (list[str]): <p>The unique identifiers of the security groups.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            description (str, optional): <p>An optional description for the requester gateway.</p>
            tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a requester gateway
            Create requester gateway

            >>> await client.create_requester_gateway(description='My requester gateway', vpc_id='vpc-12345678', subnet_ids=['subnet-12345678', 'subnet-87654321'], security_group_ids=['sg-12345678'], client_token='12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.create_requester_gateway_request.CreateRequesterGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.create_requester_gateway_response.CreateRequesterGatewayResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.create_requester_gateway

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.create_requester_gateway.async_create_requester_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateRequesterGateway")
        )
        input_: capo_rtbfabric.types.create_requester_gateway_request.CreateRequesterGatewayRequest = {
            "vpc_id": vpc_id,
            "subnet_ids": subnet_ids,
            "security_group_ids": security_group_ids,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_requester_gateway(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_requester_gateway_response.GetRequesterGatewayResponse":
        """<p>Retrieves information about a requester gateway.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get requester gateway details
            Get requester gateway

            >>> await client.get_requester_gateway(gateway_id='rtb-gw-12345678')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_requester_gateway_request.GetRequesterGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_requester_gateway_response.GetRequesterGatewayResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_requester_gateway

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_requester_gateway.async_get_requester_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRequesterGateway")
        )
        input_: capo_rtbfabric.types.get_requester_gateway_request.GetRequesterGatewayRequest = {
            "gateway_id": gateway_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_requester_gateway_active(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_requester_gateway_response.GetRequesterGatewayResponse":
        """Wait for requester_gateway_active.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_requester_gateway_response.GetRequesterGatewayResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_requester_gateway(  # noqa: F841
                    config_overrides=config_overrides, gateway_id=gateway_id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "requester_gateway_active",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                raise WaiterFailedError(
                    "requester_gateway_active",
                    "output status stringEquals DELETED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ERROR"
            ):
                raise WaiterFailedError(
                    "requester_gateway_active",
                    "output status stringEquals ERROR (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("requester_gateway_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_requester_gateway_deleted(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_requester_gateway_response.GetRequesterGatewayResponse | ServiceError":
        """Wait for requester_gateway_deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_requester_gateway_response.GetRequesterGatewayResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_requester_gateway(  # noqa: F841
                    config_overrides=config_overrides, gateway_id=gateway_id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "requester_gateway_deleted",
                    "output status stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                return op_output
            elif op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ERROR"
            ):
                raise WaiterFailedError(
                    "requester_gateway_deleted",
                    "output status stringEquals ERROR (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("requester_gateway_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def delete_requester_gateway(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.delete_requester_gateway_response.DeleteRequesterGatewayResponse":
        """<p>Deletes a requester gateway.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a requester gateway
            Delete requester gateway

            >>> await client.delete_requester_gateway(gateway_id='rtb-gw-12345678')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.delete_requester_gateway_request.DeleteRequesterGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.delete_requester_gateway_response.DeleteRequesterGatewayResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.delete_requester_gateway

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.delete_requester_gateway.async_delete_requester_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRequesterGateway")
        )
        input_: capo_rtbfabric.types.delete_requester_gateway_request.DeleteRequesterGatewayRequest = {
            "gateway_id": gateway_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_requester_gateway(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional[str] = None,
        description: Optional[str] = None,
    ) -> "capo_rtbfabric.types.update_requester_gateway_response.UpdateRequesterGatewayResponse":
        """<p>Updates a requester gateway.</p>

        Args:
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            description (str, optional): <p>An optional description for the requester gateway.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update requester gateway
            Update requester gateway

            >>> await client.update_requester_gateway(gateway_id='rtb-gw-12345678', description='Updated requester gateway description', client_token='12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.update_requester_gateway_request.UpdateRequesterGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.update_requester_gateway_response.UpdateRequesterGatewayResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.update_requester_gateway

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.update_requester_gateway.async_update_requester_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateRequesterGateway")
        )
        input_: capo_rtbfabric.types.update_requester_gateway_request.UpdateRequesterGatewayRequest = {
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "gateway_id": gateway_id,
        }
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_outbound_external_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        public_endpoint: "capo_rtbfabric.types.url.URL",
        log_settings: "capo_rtbfabric.types.link_log_settings.LinkLogSettings",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional[str] = None,
        attributes: Optional[
            "capo_rtbfabric.types.link_attributes.LinkAttributes"
        ] = None,
        tags: Optional["capo_rtbfabric.types.tags_map.TagsMap"] = None,
    ) -> "capo_rtbfabric.types.create_outbound_external_link_response.CreateOutboundExternalLinkResponse":
        """<p>Creates an outbound external link.</p>

        Args:
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            attributes (capo_rtbfabric.types.link_attributes.LinkAttributes, optional): <p>Attributes of the link.</p>
            public_endpoint (str): <p>The public endpoint of the link.</p>
            log_settings (capo_rtbfabric.types.link_log_settings.LinkLogSettings): <p>Settings for the application logs.</p>
            tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an outbound external link
            Create an outbound external link for a requester gateway to connect to external public responder endpoints

            >>> await client.create_outbound_external_link(gateway_id='rtb-gw-12345678', public_endpoint='https://external-responder.example.com', client_token='12345678-1234-1234-1234-123456789012', log_settings={'applicationLogs': {'sampling': {'errorLog': 100.0, 'filterLog': 0.0}}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.create_outbound_external_link_request.CreateOutboundExternalLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.create_outbound_external_link_response.CreateOutboundExternalLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.create_outbound_external_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.create_outbound_external_link.async_create_outbound_external_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateOutboundExternalLink")
        )
        input_: capo_rtbfabric.types.create_outbound_external_link_request.CreateOutboundExternalLinkRequest = {
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "gateway_id": gateway_id,
            "public_endpoint": public_endpoint,
            "log_settings": log_settings,
        }
        if attributes is not None:
            input_["attributes"] = attributes
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_outbound_external_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.delete_outbound_external_link_response.DeleteOutboundExternalLinkResponse":
        """<p>Deletes an outbound external link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an outbound external link
            Delete an outbound external link

            >>> await client.delete_outbound_external_link(gateway_id='rtb-gw-12345678', link_id='link-87654321')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.delete_outbound_external_link_request.DeleteOutboundExternalLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.delete_outbound_external_link_response.DeleteOutboundExternalLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.delete_outbound_external_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.delete_outbound_external_link.async_delete_outbound_external_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteOutboundExternalLink")
        )
        input_: capo_rtbfabric.types.delete_outbound_external_link_request.DeleteOutboundExternalLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_outbound_external_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_outbound_external_link_response.GetOutboundExternalLinkResponse":
        """<p>Retrieves information about an outbound external link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get outbound external link details
            Get details of a specific outbound external link

            >>> await client.get_outbound_external_link(gateway_id='rtb-gw-12345678', link_id='link-87654321')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_outbound_external_link_request.GetOutboundExternalLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_outbound_external_link_response.GetOutboundExternalLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_outbound_external_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_outbound_external_link.async_get_outbound_external_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOutboundExternalLink")
        )
        input_: capo_rtbfabric.types.get_outbound_external_link_request.GetOutboundExternalLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_outbound_external_link_active(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_outbound_external_link_response.GetOutboundExternalLinkResponse":
        """Wait for outbound_external_link_active.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_outbound_external_link_response.GetOutboundExternalLinkResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_outbound_external_link(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "outbound_external_link_active",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "REJECTED"
            ):
                raise WaiterFailedError(
                    "outbound_external_link_active",
                    "output status stringEquals REJECTED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "outbound_external_link_active",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                raise WaiterFailedError(
                    "outbound_external_link_active",
                    "output status stringEquals DELETED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ISOLATED"
            ):
                raise WaiterFailedError(
                    "outbound_external_link_active",
                    "output status stringEquals ISOLATED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("outbound_external_link_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_outbound_external_link_deleted(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_outbound_external_link_response.GetOutboundExternalLinkResponse":
        """Wait for outbound_external_link_deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_outbound_external_link_response.GetOutboundExternalLinkResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_outbound_external_link(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "outbound_external_link_deleted",
                    "output status stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "outbound_external_link_deleted",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "REJECTED"
            ):
                raise WaiterFailedError(
                    "outbound_external_link_deleted",
                    "output status stringEquals REJECTED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "outbound_external_link_deleted", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def create_responder_gateway(
        self,
        *,
        vpc_id: "capo_rtbfabric.types.vpc_id.VpcId",
        subnet_ids: "capo_rtbfabric.types.subnet_id_list.SubnetIdList",
        security_group_ids: "capo_rtbfabric.types.security_group_id_list.SecurityGroupIdList",
        port: int,
        protocol: "capo_rtbfabric.types.protocol.Protocol",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        domain_name: Optional["capo_rtbfabric.types.domain_name.DomainName"] = None,
        listener_config: Optional[
            "capo_rtbfabric.types.listener_config.ListenerConfig"
        ] = None,
        trust_store_configuration: Optional[
            "capo_rtbfabric.types.trust_store_configuration.TrustStoreConfiguration"
        ] = None,
        managed_endpoint_configuration: Optional[
            "capo_rtbfabric.types.managed_endpoint_configuration.ManagedEndpointConfiguration"
        ] = None,
        client_token: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional["capo_rtbfabric.types.tags_map.TagsMap"] = None,
        gateway_type: Optional["capo_rtbfabric.types.gateway_type.GatewayType"] = None,
        client_routing_policy: Optional[
            "capo_rtbfabric.types.client_routing_policy.ClientRoutingPolicy"
        ] = None,
    ) -> "capo_rtbfabric.types.create_responder_gateway_response.CreateResponderGatewayResponse":
        """<p>Creates a responder gateway.</p> <important> <p>A domain name or managed endpoint is required.</p> </important>

        Args:
            vpc_id (str): <p>The unique identifier of the Virtual Private Cloud (VPC).</p>
            subnet_ids (list[str]): <p>Unique identifiers of the subnets. A service quota for your account sets the number of Availability Zones that your subnets can span. By default, this quota is one Availability Zone. To span more Availability Zones, request a quota increase.</p>
            security_group_ids (list[str]): <p>The unique identifiers of the security groups.</p>
            domain_name (str, optional): <p>The domain name for the responder gateway.</p>
            port (int): <p>The networking port to use.</p>
            protocol (capo_rtbfabric.types.protocol.Protocol): <p>The networking protocol to use.</p>
            trust_store_configuration (capo_rtbfabric.types.trust_store_configuration.TrustStoreConfiguration, optional): <p>The configuration of the trust store.</p>
            managed_endpoint_configuration (capo_rtbfabric.types.managed_endpoint_configuration.ManagedEndpointConfiguration, optional): <p>The configuration for the managed endpoint.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            description (str, optional): <p>An optional description for the responder gateway.</p>
            tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>
            gateway_type (capo_rtbfabric.types.gateway_type.GatewayType, optional): <p>The type of gateway. Valid values are <code>EXTERNAL</code> or <code>INTERNAL</code>.</p>
            client_routing_policy (capo_rtbfabric.types.client_routing_policy.ClientRoutingPolicy, optional): <p>The client routing policy of the gateway. This policy controls which Availability Zones RTB Fabric uses to reach the gateway for the requester gateways that send traffic to it. Valid values are the following:</p> <ul> <li> <p> <code>AVAILABILITY_ZONE_AFFINITY</code>: RTB Fabric routes each requester's traffic to gateway capacity in the requester's own Availability Zone when the gateway has capacity available there. Otherwise, RTB Fabric routes the traffic to gateway capacity in the other Availability Zones of the gateway.</p> </li> <li> <p> <code>ANY_AVAILABILITY_ZONE</code>: RTB Fabric routes each requester's traffic to gateway capacity in every Availability Zone that the subnets of the gateway span. The Availability Zone that the requester is in does not change this.</p> </li> </ul> <p>If you don't specify a value, RTB Fabric uses <code>AVAILABILITY_ZONE_AFFINITY</code>. To get the behavior of <code>ANY_AVAILABILITY_ZONE</code>, create the gateway with subnets in more than one Availability Zone. RTB Fabric does not support partial Availability Zone affinity, so <code>PARTIAL_AVAILABILITY_ZONE_AFFINITY</code> is not a valid value. For more information, see <a href="https://docs.aws.amazon.com/rtb-fabric/latest/userguide/working-with-responder-gateways.html#configuring-availability-zone-affinity">Configuring Availability Zone affinity</a> in the <i>Amazon Web Services RTB Fabric User Guide</i>.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a responder gateway
            Create responder gateway

            >>> await client.create_responder_gateway(description='My responder gateway', vpc_id='vpc-12345678', subnet_ids=['subnet-12345678', 'subnet-87654321'], security_group_ids=['sg-12345678'], port=443, protocol='HTTPS', client_token='12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.create_responder_gateway_request.CreateResponderGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.create_responder_gateway_response.CreateResponderGatewayResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.create_responder_gateway

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.create_responder_gateway.async_create_responder_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_rtbfabric.types.create_responder_gateway_request.CreateResponderGatewayRequest",
        ) -> dict[str, Any]:
            import capo_rtbfabric.types.create_responder_gateway_request

            return (
                capo_rtbfabric.types.create_responder_gateway_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateResponderGateway", redact_input=_redact_input),
        )
        input_: capo_rtbfabric.types.create_responder_gateway_request.CreateResponderGatewayRequest = {
            "vpc_id": vpc_id,
            "subnet_ids": subnet_ids,
            "security_group_ids": security_group_ids,
            "port": port,
            "protocol": protocol,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
        }
        if domain_name is not None:
            input_["domain_name"] = domain_name
        if listener_config is not None:
            input_["listener_config"] = listener_config
        if trust_store_configuration is not None:
            input_["trust_store_configuration"] = trust_store_configuration
        if managed_endpoint_configuration is not None:
            input_["managed_endpoint_configuration"] = managed_endpoint_configuration
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if gateway_type is not None:
            input_["gateway_type"] = gateway_type
        if client_routing_policy is not None:
            input_["client_routing_policy"] = client_routing_policy

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_responder_gateway(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_responder_gateway_response.GetResponderGatewayResponse":
        """<p>Retrieves information about a responder gateway.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get responder gateway details
            Get responder gateway

            >>> await client.get_responder_gateway(gateway_id='rtb-gw-12345678')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_responder_gateway_request.GetResponderGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_responder_gateway_response.GetResponderGatewayResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_responder_gateway

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_responder_gateway.async_get_responder_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_rtbfabric.types.get_responder_gateway_response.GetResponderGatewayResponse",
        ) -> dict[str, Any]:
            import capo_rtbfabric.types.get_responder_gateway_response

            return (
                capo_rtbfabric.types.get_responder_gateway_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetResponderGateway", redact_output=_redact_output),
        )
        input_: capo_rtbfabric.types.get_responder_gateway_request.GetResponderGatewayRequest = {
            "gateway_id": gateway_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_responder_gateway_active(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_responder_gateway_response.GetResponderGatewayResponse":
        """Wait for responder_gateway_active.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_responder_gateway_response.GetResponderGatewayResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_responder_gateway(  # noqa: F841
                    config_overrides=config_overrides, gateway_id=gateway_id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "responder_gateway_active",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                raise WaiterFailedError(
                    "responder_gateway_active",
                    "output status stringEquals DELETED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ERROR"
            ):
                raise WaiterFailedError(
                    "responder_gateway_active",
                    "output status stringEquals ERROR (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("responder_gateway_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_responder_gateway_deleted(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_responder_gateway_response.GetResponderGatewayResponse | ServiceError":
        """Wait for responder_gateway_deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_responder_gateway_response.GetResponderGatewayResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_responder_gateway(  # noqa: F841
                    config_overrides=config_overrides, gateway_id=gateway_id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "responder_gateway_deleted",
                    "output status stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                return op_output
            elif op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ERROR"
            ):
                raise WaiterFailedError(
                    "responder_gateway_deleted",
                    "output status stringEquals ERROR (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("responder_gateway_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def delete_responder_gateway(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.delete_responder_gateway_response.DeleteResponderGatewayResponse":
        """<p>Deletes a responder gateway.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a responder gateway
            Delete responder gateway

            >>> await client.delete_responder_gateway(gateway_id='rtb-gw-12345678')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.delete_responder_gateway_request.DeleteResponderGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.delete_responder_gateway_response.DeleteResponderGatewayResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.delete_responder_gateway

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.delete_responder_gateway.async_delete_responder_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResponderGateway")
        )
        input_: capo_rtbfabric.types.delete_responder_gateway_request.DeleteResponderGatewayRequest = {
            "gateway_id": gateway_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_certificate(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        acm_certificate_arn: "capo_rtbfabric.types.acm_certificate_arn.AcmCertificateArn",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional[str] = None,
    ) -> "capo_rtbfabric.types.associate_certificate_response.AssociateCertificateResponse":
        """<p>Associates an ACM certificate with a responder gateway.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            acm_certificate_arn (str): <p>The Amazon Resource Name (ARN) of the ACM certificate to associate.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Associate a certificate with a responder gateway
            Associate an ACM certificate with a responder gateway

            >>> await client.associate_certificate(gateway_id='rtb-gw-12345678', acm_certificate_arn='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012', client_token='550e8400-e29b-41d4-a716-446655440000')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.associate_certificate_request.AssociateCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.associate_certificate_response.AssociateCertificateResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.associate_certificate

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.associate_certificate.async_associate_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateCertificate")
        )
        input_: capo_rtbfabric.types.associate_certificate_request.AssociateCertificateRequest = {
            "gateway_id": gateway_id,
            "acm_certificate_arn": acm_certificate_arn,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_certificate(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        acm_certificate_arn: "capo_rtbfabric.types.acm_certificate_arn.AcmCertificateArn",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.disassociate_certificate_response.DisassociateCertificateResponse":
        """<p>Removes a certificate association from a responder gateway.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            acm_certificate_arn (str): <p>The Amazon Resource Name (ARN) of the ACM certificate to disassociate.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Disassociate a certificate from a responder gateway
            Remove an ACM certificate association from a responder gateway

            >>> await client.disassociate_certificate(gateway_id='rtb-gw-12345678', acm_certificate_arn='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.disassociate_certificate_request.DisassociateCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.disassociate_certificate_response.DisassociateCertificateResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.disassociate_certificate

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.disassociate_certificate.async_disassociate_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateCertificate")
        )
        input_: capo_rtbfabric.types.disassociate_certificate_request.DisassociateCertificateRequest = {
            "gateway_id": gateway_id,
            "acm_certificate_arn": acm_certificate_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_certificate_association(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        acm_certificate_arn: "capo_rtbfabric.types.acm_certificate_arn.AcmCertificateArn",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_certificate_association_response.GetCertificateAssociationResponse":
        """<p>Retrieves the details of a certificate association with a responder gateway.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            acm_certificate_arn (str): <p>The Amazon Resource Name (ARN) of the ACM certificate.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get certificate association details from a responder gateway
            Retrieve details of an ACM certificate association with a responder gateway

            >>> await client.get_certificate_association(gateway_id='rtb-gw-12345678', acm_certificate_arn='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_certificate_association_request.GetCertificateAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_certificate_association_response.GetCertificateAssociationResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_certificate_association

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_certificate_association.async_get_certificate_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCertificateAssociation")
        )
        input_: capo_rtbfabric.types.get_certificate_association_request.GetCertificateAssociationRequest = {
            "gateway_id": gateway_id,
            "acm_certificate_arn": acm_certificate_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_certificate_associated(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        acm_certificate_arn: "capo_rtbfabric.types.acm_certificate_arn.AcmCertificateArn",
        max_wait_time: float,
        min_delay: float = 15,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_certificate_association_response.GetCertificateAssociationResponse":
        """Wait for certificate_associated.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            acm_certificate_arn (str): <p>The Amazon Resource Name (ARN) of the ACM certificate.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_certificate_association_response.GetCertificateAssociationResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_certificate_association(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    acm_certificate_arn=acm_certificate_arn,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ASSOCIATED"
            ):
                return op_output
            elif op_error is not None and op_error.code == "ResourceNotFoundException":
                raise WaiterFailedError(
                    "certificate_associated",
                    "errorType=ResourceNotFoundException (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "certificate_associated",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DISASSOCIATED"
            ):
                raise WaiterFailedError(
                    "certificate_associated",
                    "output status stringEquals DISASSOCIATED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output),
                "stringEquals",
                "PENDING_DISASSOCIATION",
            ):
                raise WaiterFailedError(
                    "certificate_associated",
                    "output status stringEquals PENDING_DISASSOCIATION (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("certificate_associated", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_certificate_disassociated(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        acm_certificate_arn: "capo_rtbfabric.types.acm_certificate_arn.AcmCertificateArn",
        max_wait_time: float,
        min_delay: float = 15,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_certificate_association_response.GetCertificateAssociationResponse | ServiceError":
        """Wait for certificate_disassociated.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            acm_certificate_arn (str): <p>The Amazon Resource Name (ARN) of the ACM certificate.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_certificate_association_response.GetCertificateAssociationResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_certificate_association(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    acm_certificate_arn=acm_certificate_arn,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DISASSOCIATED"
            ):
                return op_output
            elif op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "certificate_disassociated",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output),
                "stringEquals",
                "PENDING_ASSOCIATION",
            ):
                raise WaiterFailedError(
                    "certificate_disassociated",
                    "output status stringEquals PENDING_ASSOCIATION (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("certificate_disassociated", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def list_certificate_associations(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_rtbfabric.types.list_certificate_associations_response.ListCertificateAssociationsResponse":
        """<p>Lists the certificate associations for a responder gateway.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            next_token (str, optional): <p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>
            max_results (int, optional): <p>The maximum number of results that are returned per call. You can use <code>nextToken</code> to obtain further pages of results.</p> <p>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List certificate associations for a responder gateway
            Retrieve all certificate associations for a responder gateway

            >>> await client.list_certificate_associations(gateway_id='rtb-gw-12345678', max_results=5)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.list_certificate_associations_request.ListCertificateAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.list_certificate_associations_response.ListCertificateAssociationsResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.list_certificate_associations

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.list_certificate_associations.async_list_certificate_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCertificateAssociations")
        )
        input_: capo_rtbfabric.types.list_certificate_associations_request.ListCertificateAssociationsRequest = {
            "gateway_id": gateway_id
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

    async def iter_list_certificate_associations(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_rtbfabric.types.certificate_association_summary.CertificateAssociationSummary]":
        _token = next_token
        while True:
            _response = await self.list_certificate_associations(
                config_overrides=config_overrides,
                gateway_id=gateway_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("certificate_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_responder_gateway(
        self,
        *,
        port: int,
        protocol: "capo_rtbfabric.types.protocol.Protocol",
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        domain_name: Optional["capo_rtbfabric.types.domain_name.DomainName"] = None,
        listener_config: Optional[
            "capo_rtbfabric.types.listener_config.ListenerConfig"
        ] = None,
        trust_store_configuration: Optional[
            "capo_rtbfabric.types.trust_store_configuration.TrustStoreConfiguration"
        ] = None,
        managed_endpoint_configuration: Optional[
            "capo_rtbfabric.types.managed_endpoint_configuration.ManagedEndpointConfiguration"
        ] = None,
        client_token: Optional[str] = None,
        description: Optional[str] = None,
        client_routing_policy: Optional[
            "capo_rtbfabric.types.client_routing_policy.ClientRoutingPolicy"
        ] = None,
    ) -> "capo_rtbfabric.types.update_responder_gateway_response.UpdateResponderGatewayResponse":
        """<p>Updates the description, Auto Scaling group managed endpoint configuration, trust store configuration, and client routing policy of a responder gateway. This operation also updates the <code>protocols</code> list in the listener configuration.</p> <p>You cannot change the <code>domainName</code>, <code>port</code>, and <code>protocol</code> values that you set when you create a responder gateway. To change any of them, delete the gateway and create a new one.</p>

        Args:
            domain_name (str, optional): <p>Domain name for the responder gateway. This operation does not change the domain name of an existing gateway. To use a different domain name, delete the gateway and create a new one.</p>
            port (int): <p>Networking port to use. This operation does not change the port of an existing gateway. To use a different port, delete the gateway and create a new one.</p>
            protocol (capo_rtbfabric.types.protocol.Protocol): <p>Networking protocol to use. This operation does not change the protocol of an existing gateway. To use a different protocol, delete the gateway and create a new one.</p>
            listener_config (capo_rtbfabric.types.listener_config.ListenerConfig, optional): <p>The listener configuration for the responder gateway.</p>
            trust_store_configuration (capo_rtbfabric.types.trust_store_configuration.TrustStoreConfiguration, optional): <p>The configuration of the trust store.</p>
            managed_endpoint_configuration (capo_rtbfabric.types.managed_endpoint_configuration.ManagedEndpointConfiguration, optional): <p>The configuration for the managed endpoint.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            description (str, optional): <p>An optional description for the responder gateway.</p>
            client_routing_policy (capo_rtbfabric.types.client_routing_policy.ClientRoutingPolicy, optional): <p>The client routing policy of the gateway. This policy controls which Availability Zones RTB Fabric uses to reach the gateway for the requester gateways that send traffic to it. Valid values are the following:</p> <ul> <li> <p> <code>AVAILABILITY_ZONE_AFFINITY</code>: RTB Fabric routes each requester's traffic to gateway capacity in the requester's own Availability Zone when the gateway has capacity available there. Otherwise, RTB Fabric routes the traffic to gateway capacity in the other Availability Zones of the gateway.</p> </li> <li> <p> <code>ANY_AVAILABILITY_ZONE</code>: RTB Fabric routes each requester's traffic to gateway capacity in every Availability Zone that the subnets of the gateway span. The Availability Zone that the requester is in does not change this.</p> </li> </ul> <p>If you don't specify a value, the gateway keeps its current client routing policy. Changing the policy sets the gateway status to <code>PENDING_UPDATE</code> until the change is complete. RTB Fabric does not support partial Availability Zone affinity, so <code>PARTIAL_AVAILABILITY_ZONE_AFFINITY</code> is not a valid value. For more information, see <a href="https://docs.aws.amazon.com/rtb-fabric/latest/userguide/working-with-responder-gateways.html#configuring-availability-zone-affinity">Configuring Availability Zone affinity</a> in the <i>Amazon Web Services RTB Fabric User Guide</i>.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update responder gateway
            Update responder gateway

            >>> await client.update_responder_gateway(gateway_id='rtb-gw-12345678', description='Updated responder gateway description', port=8080, protocol='HTTP', client_token='12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.update_responder_gateway_request.UpdateResponderGatewayRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.update_responder_gateway_response.UpdateResponderGatewayResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.update_responder_gateway

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.update_responder_gateway.async_update_responder_gateway(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_rtbfabric.types.update_responder_gateway_request.UpdateResponderGatewayRequest",
        ) -> dict[str, Any]:
            import capo_rtbfabric.types.update_responder_gateway_request

            return (
                capo_rtbfabric.types.update_responder_gateway_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateResponderGateway", redact_input=_redact_input),
        )
        input_: capo_rtbfabric.types.update_responder_gateway_request.UpdateResponderGatewayRequest = {
            "port": port,
            "protocol": protocol,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "gateway_id": gateway_id,
        }
        if domain_name is not None:
            input_["domain_name"] = domain_name
        if listener_config is not None:
            input_["listener_config"] = listener_config
        if trust_store_configuration is not None:
            input_["trust_store_configuration"] = trust_store_configuration
        if managed_endpoint_configuration is not None:
            input_["managed_endpoint_configuration"] = managed_endpoint_configuration
        if description is not None:
            input_["description"] = description
        if client_routing_policy is not None:
            input_["client_routing_policy"] = client_routing_policy

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_inbound_external_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        log_settings: "capo_rtbfabric.types.link_log_settings.LinkLogSettings",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
        client_token: Optional[str] = None,
        attributes: Optional[
            "capo_rtbfabric.types.link_attributes.LinkAttributes"
        ] = None,
        tags: Optional["capo_rtbfabric.types.tags_map.TagsMap"] = None,
    ) -> "capo_rtbfabric.types.create_inbound_external_link_response.CreateInboundExternalLinkResponse":
        """<p>Creates an inbound external link.</p>

        Args:
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>clientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            attributes (capo_rtbfabric.types.link_attributes.LinkAttributes, optional): <p>Attributes of the link.</p>
            log_settings (capo_rtbfabric.types.link_log_settings.LinkLogSettings): <p>Settings for the application logs.</p>
            tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request could not be completed because you exceeded a service quota.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an inbound external link
            Create an inbound external link for a responder gateway

            >>> await client.create_inbound_external_link(gateway_id='rtb-gw-12345678', client_token='randomClientToken', log_settings={'applicationLogs': {'sampling': {'errorLog': 100.0, 'filterLog': 0.0}}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.create_inbound_external_link_request.CreateInboundExternalLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.create_inbound_external_link_response.CreateInboundExternalLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.create_inbound_external_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.create_inbound_external_link.async_create_inbound_external_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateInboundExternalLink")
        )
        input_: capo_rtbfabric.types.create_inbound_external_link_request.CreateInboundExternalLinkRequest = {
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "gateway_id": gateway_id,
            "log_settings": log_settings,
        }
        if attributes is not None:
            input_["attributes"] = attributes
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_inbound_external_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.delete_inbound_external_link_response.DeleteInboundExternalLinkResponse":
        """<p>Deletes an inbound external link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.conflict_exception.ConflictException: <p>The request could not be completed because of a conflict in the current state of the resource.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an inbound external link
            Delete an inbound external link

            >>> await client.delete_inbound_external_link(gateway_id='rtb-gw-12345678', link_id='link-87654321')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.delete_inbound_external_link_request.DeleteInboundExternalLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.delete_inbound_external_link_response.DeleteInboundExternalLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.delete_inbound_external_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.delete_inbound_external_link.async_delete_inbound_external_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteInboundExternalLink")
        )
        input_: capo_rtbfabric.types.delete_inbound_external_link_request.DeleteInboundExternalLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_inbound_external_link(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_inbound_external_link_response.GetInboundExternalLinkResponse":
        """<p>Retrieves information about an inbound external link.</p>

        Args:
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>

        Raises:
            capo_rtbfabric.errors.access_denied_exception.AccessDeniedException: <p>The request could not be completed because you do not have sufficient access to perform this action.</p>
            capo_rtbfabric.errors.internal_server_exception.InternalServerException: <p>The request could not be completed because of an internal server error. Try your call again.</p>
            capo_rtbfabric.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request could not be completed because the resource does not exist.</p>
            capo_rtbfabric.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_rtbfabric.errors.validation_exception.ValidationException: <p>The request could not be completed because it fails satisfy the constraints specified by the service.</p>
            capo_rtbfabric.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get inbound external link details
            Get details of an inbound external link

            >>> await client.get_inbound_external_link(gateway_id='rtb-gw-12345678', link_id='link-87654321')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rtbfabric.types.get_inbound_external_link_request.GetInboundExternalLinkRequest]",
        ) -> AsyncOperationResponse[
            "capo_rtbfabric.types.get_inbound_external_link_response.GetInboundExternalLinkResponse"
        ]:
            import capo_rtbfabric._operations.rtb_fabric.get_inbound_external_link

            (
                output,
                http_response,
            ) = await capo_rtbfabric._operations.rtb_fabric.get_inbound_external_link.async_get_inbound_external_link(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetInboundExternalLink")
        )
        input_: capo_rtbfabric.types.get_inbound_external_link_request.GetInboundExternalLinkRequest = {
            "gateway_id": gateway_id,
            "link_id": link_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_inbound_external_link_active(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_inbound_external_link_response.GetInboundExternalLinkResponse":
        """Wait for inbound_external_link_active.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_inbound_external_link_response.GetInboundExternalLinkResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_inbound_external_link(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "inbound_external_link_active",
                    "output status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "REJECTED"
            ):
                raise WaiterFailedError(
                    "inbound_external_link_active",
                    "output status stringEquals REJECTED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "inbound_external_link_active",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                raise WaiterFailedError(
                    "inbound_external_link_active",
                    "output status stringEquals DELETED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ISOLATED"
            ):
                raise WaiterFailedError(
                    "inbound_external_link_active",
                    "output status stringEquals ISOLATED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("inbound_external_link_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_inbound_external_link_deleted(
        self,
        *,
        gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId",
        link_id: "capo_rtbfabric.types.link_id.LinkId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncRTBFabricClientConfig] = None,
    ) -> "capo_rtbfabric.types.get_inbound_external_link_response.GetInboundExternalLinkResponse":
        """Wait for inbound_external_link_deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            gateway_id (str): <p>The unique identifier of the gateway.</p>
            link_id (str): <p>The unique identifier of the link.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_rtbfabric.types.get_inbound_external_link_response.GetInboundExternalLinkResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_inbound_external_link(  # noqa: F841
                    config_overrides=config_overrides,
                    gateway_id=gateway_id,
                    link_id=link_id,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETE_FAILED"
            ):
                raise WaiterFailedError(
                    "inbound_external_link_deleted",
                    "output status stringEquals DELETE_FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "DELETED"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "inbound_external_link_deleted",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "REJECTED"
            ):
                raise WaiterFailedError(
                    "inbound_external_link_deleted",
                    "output status stringEquals REJECTED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("inbound_external_link_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
