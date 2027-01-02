"""Generated from Smithy shape ``com.amazonaws.elbproxy#ELBProxy``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_elb_proxy._auth._signers
import capo_elb_proxy._auth._sigv4
from capo_elb_proxy._async import anysleep
from capo_elb_proxy._auth._identity import Credentials
from capo_elb_proxy._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_elb_proxy._auth._zapros_handler import AuthMiddleware
from capo_elb_proxy._pagination import resolve_path as _resolve_path
from capo_elb_proxy._resources.elb_proxy.proxy import AsyncProxy
from capo_elb_proxy._services._aws_config import aaws_config
from capo_elb_proxy._services._pipeline import (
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
from capo_elb_proxy._waiters import path_matches
from capo_elb_proxy.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_elb_proxy.types.amazon_resource_name
    import capo_elb_proxy.types.associate_certificate_request
    import capo_elb_proxy.types.associate_certificate_response
    import capo_elb_proxy.types.certificate_association
    import capo_elb_proxy.types.certificate_identifier
    import capo_elb_proxy.types.client_token
    import capo_elb_proxy.types.configuration_archive
    import capo_elb_proxy.types.configuration_file
    import capo_elb_proxy.types.create_proxy_request
    import capo_elb_proxy.types.create_proxy_response
    import capo_elb_proxy.types.customer_kms_key_arn
    import capo_elb_proxy.types.delete_proxy_request
    import capo_elb_proxy.types.delete_proxy_response
    import capo_elb_proxy.types.disassociate_certificate_request
    import capo_elb_proxy.types.disassociate_certificate_response
    import capo_elb_proxy.types.get_proxy_attributes_request
    import capo_elb_proxy.types.get_proxy_attributes_response
    import capo_elb_proxy.types.get_proxy_configuration_contents_request
    import capo_elb_proxy.types.get_proxy_configuration_contents_response
    import capo_elb_proxy.types.get_proxy_request
    import capo_elb_proxy.types.get_proxy_response
    import capo_elb_proxy.types.get_proxy_update_request
    import capo_elb_proxy.types.get_proxy_update_response
    import capo_elb_proxy.types.iam_role_arn
    import capo_elb_proxy.types.list_certificate_associations_request
    import capo_elb_proxy.types.list_certificate_associations_response
    import capo_elb_proxy.types.list_proxies_request
    import capo_elb_proxy.types.list_proxies_response
    import capo_elb_proxy.types.list_proxy_updates_request
    import capo_elb_proxy.types.list_proxy_updates_response
    import capo_elb_proxy.types.list_proxy_versions_request
    import capo_elb_proxy.types.list_proxy_versions_response
    import capo_elb_proxy.types.list_tags_for_resource_input
    import capo_elb_proxy.types.list_tags_for_resource_output
    import capo_elb_proxy.types.next_token
    import capo_elb_proxy.types.proxy_attribute_list
    import capo_elb_proxy.types.proxy_configuration
    import capo_elb_proxy.types.proxy_identifier
    import capo_elb_proxy.types.proxy_name
    import capo_elb_proxy.types.proxy_network_user_configuration
    import capo_elb_proxy.types.proxy_summary
    import capo_elb_proxy.types.proxy_type
    import capo_elb_proxy.types.proxy_update_identifier
    import capo_elb_proxy.types.proxy_update_summary
    import capo_elb_proxy.types.proxy_version
    import capo_elb_proxy.types.proxy_version_summary
    import capo_elb_proxy.types.tag_key_list
    import capo_elb_proxy.types.tag_map
    import capo_elb_proxy.types.tag_resource_input
    import capo_elb_proxy.types.tag_resource_output
    import capo_elb_proxy.types.untag_resource_input
    import capo_elb_proxy.types.untag_resource_output
    import capo_elb_proxy.types.update_proxy_attributes_request
    import capo_elb_proxy.types.update_proxy_attributes_response
    import capo_elb_proxy.types.update_proxy_configuration_request
    import capo_elb_proxy.types.update_proxy_configuration_response
    import capo_elb_proxy.types.update_proxy_network_configuration_request
    import capo_elb_proxy.types.update_proxy_network_configuration_response
    import capo_elb_proxy.types.update_proxy_vpc_configuration


class AsyncELBProxyClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncELBProxyClient:
    """A client for the ``ELBProxy`` service.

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
        self._config = AsyncELBProxyClientConfig(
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
        self.proxy = AsyncProxy(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncELBProxyClientConfig = config_overrides or {}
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

    async def list_proxy_versions(
        self,
        *,
        type: "capo_elb_proxy.types.proxy_type.ProxyType",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_proxy_versions_response.ListProxyVersionsResponse":
        """Lists the available proxy versions.

        Args:
            type (capo_elb_proxy.types.proxy_type.ProxyType): The type of proxy.
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the proxy versions
            The following example lists the Envoy versions that you can specify when you create a proxy or update its version.

            >>> await client.list_proxy_versions(type='envoy')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.list_proxy_versions_request.ListProxyVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.list_proxy_versions_response.ListProxyVersionsResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_proxy_versions

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.list_proxy_versions.async_list_proxy_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProxyVersions")
        )
        input_: capo_elb_proxy.types.list_proxy_versions_request.ListProxyVersionsRequest = {
            "type": type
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

    async def iter_list_proxy_versions(
        self,
        *,
        type: "capo_elb_proxy.types.proxy_type.ProxyType",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> (
        "AsyncIterator[capo_elb_proxy.types.proxy_version_summary.ProxyVersionSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_proxy_versions(
                config_overrides=config_overrides,
                type=type,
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_elb_proxy.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """Lists the tags for the specified resource.

        Args:
            resource_arn (str): The Amazon Resource Name (ARN) of the resource.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the tags for a proxy
            The following example lists the tags for the specified proxy.

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_elb_proxy.types.list_tags_for_resource_input.ListTagsForResourceInput = {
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
        resource_arn: "capo_elb_proxy.types.amazon_resource_name.AmazonResourceName",
        tags: "capo_elb_proxy.types.tag_map.TagMap",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.tag_resource_output.TagResourceOutput":
        """Adds the specified tags to the specified resource.

        Args:
            resource_arn (str): The Amazon Resource Name (ARN) of the resource.
            tags (dict[str, str]): The tags for the resource.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To add tags to a proxy
            The following example adds the specified tags to the specified proxy.

            >>> await client.tag_resource(resource_arn='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', tags={'Environment': 'production', 'Team': 'networking'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_elb_proxy._operations.elb_proxy.tag_resource

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_elb_proxy.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_elb_proxy.types.amazon_resource_name.AmazonResourceName",
        tag_keys: "capo_elb_proxy.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.untag_resource_output.UntagResourceOutput":
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn (str): The Amazon Resource Name (ARN) of the resource.
            tag_keys (list[str]): The tag keys of the tags to remove.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To remove tags from a proxy
            The following example removes the specified tags from the specified proxy.

            >>> await client.untag_resource(resource_arn='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', tag_keys=['Team'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_elb_proxy._operations.elb_proxy.untag_resource

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_elb_proxy.types.untag_resource_input.UntagResourceInput = {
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

    async def create_proxy(
        self,
        *,
        name: "capo_elb_proxy.types.proxy_name.ProxyName",
        type: "capo_elb_proxy.types.proxy_type.ProxyType",
        proxy_version: "capo_elb_proxy.types.proxy_version.ProxyVersion",
        role_arn: "capo_elb_proxy.types.iam_role_arn.IamRoleArn",
        configuration: "capo_elb_proxy.types.proxy_configuration.ProxyConfiguration",
        network_configuration: "capo_elb_proxy.types.proxy_network_user_configuration.ProxyNetworkUserConfiguration",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        attributes: Optional[
            "capo_elb_proxy.types.proxy_attribute_list.ProxyAttributeList"
        ] = None,
        customer_kms_key_arn: Optional[
            "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
        ] = None,
        tags: Optional["capo_elb_proxy.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_elb_proxy.types.client_token.ClientToken"] = None,
    ) -> "capo_elb_proxy.types.create_proxy_response.CreateProxyResponse":
        """Creates a proxy. A proxy is a fully managed, Envoy-based proxy that runs your Envoy configuration on Amazon EC2 instances inside your own virtual private cloud (VPC). AWS provisions and scales the proxy, upgrades the Envoy version, patches the operating system, and monitors its health.

        Args:
            name (str): The name of the proxy. The name must be unique within your account for the Region. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character.
            type (capo_elb_proxy.types.proxy_type.ProxyType): The type of proxy.
            proxy_version (str): The version of the proxy software, in `major.minor` format.
            role_arn (str): The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services.
            configuration (capo_elb_proxy.types.proxy_configuration.ProxyConfiguration): The configuration for the proxy.
            network_configuration (capo_elb_proxy.types.proxy_network_user_configuration.ProxyNetworkUserConfiguration): The network configuration for the proxy.
            attributes (list[capo_elb_proxy.types.attribute.Attribute], optional): The attributes for the proxy. Attributes can be changed after creation. Attributes that you don't specify are set to their default values.
            customer_kms_key_arn (str, optional): The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. If you don't specify a key, the default service-owned key is used.
            tags (dict[str, str], optional): The tags for the proxy.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.operation_not_permitted_exception.OperationNotPermittedException: The requested operation is not permitted.
            capo_elb_proxy.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create a proxy
            The following example creates a proxy with the specified name, Envoy version, IAM role, and configuration file. The proxy is internet-facing over IPv4, runs in the specified subnets with the specified security group, and has deletion protection enabled.

            >>> await client.create_proxy(name='my-proxy', type='envoy', proxy_version='1.40', role_arn='arn:aws:iam::123456789012:role/my-proxy-role', configuration={'configurationFile': {'configurationBytes': 'c3RhdGljX3Jlc291cmNlczoge30K'}}, network_configuration={'ipConfiguration': {'ipAddressingConfiguration': {'ipv4Addressability': 'internet-facing', 'ipv6Addressability': 'off'}}, 'vpcConfiguration': {'subnets': [{'subnetId': 'subnet-8360a9e7'}, {'subnetId': 'subnet-b7d581c0'}], 'securityGroups': [{'securityGroupId': 'sg-903004f8'}]}}, attributes=[{'key': 'deletion_protection.enabled', 'value': 'true'}], tags={'Environment': 'production'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.create_proxy_request.CreateProxyRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.create_proxy_response.CreateProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.create_proxy

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.create_proxy.async_create_proxy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_elb_proxy.types.create_proxy_request.CreateProxyRequest",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.create_proxy_request

            return capo_elb_proxy.types.create_proxy_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateProxy", redact_input=_redact_input),
        )
        input_: capo_elb_proxy.types.create_proxy_request.CreateProxyRequest = {
            "name": name,
            "type": type,
            "proxy_version": proxy_version,
            "role_arn": role_arn,
            "configuration": configuration,
            "network_configuration": network_configuration,
        }
        if attributes is not None:
            input_["attributes"] = attributes
        if customer_kms_key_arn is not None:
            input_["customer_kms_key_arn"] = customer_kms_key_arn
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

    async def get_proxy(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.get_proxy_response.GetProxyResponse":
        """Retrieves information about the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a proxy
            The following example gets information about the specified proxy.

            >>> await client.get_proxy(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.get_proxy_request.GetProxyRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.get_proxy_response.GetProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.get_proxy.async_get_proxy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProxy")
        )
        input_: capo_elb_proxy.types.get_proxy_request.GetProxyRequest = {
            "proxy_identifier": proxy_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_proxy_active(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        max_wait_time: float,
        min_delay: float = 15,
        max_delay: float = 600,
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.get_proxy_response.GetProxyResponse":
        """Wait for proxy_active.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_elb_proxy.types.get_proxy_response.GetProxyResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_proxy(  # noqa: F841
                    config_overrides=config_overrides, proxy_identifier=proxy_identifier
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status.code", op_output), "stringEquals", "active"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status.code", op_output),
                "stringEquals",
                "create-failed",
            ):
                raise WaiterFailedError(
                    "proxy_active",
                    "output status.code stringEquals create-failed (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status.code", op_output),
                "stringEquals",
                "action-required",
            ):
                raise WaiterFailedError(
                    "proxy_active",
                    "output status.code stringEquals action-required (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("proxy_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_proxy_deleted(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        max_wait_time: float,
        min_delay: float = 15,
        max_delay: float = 600,
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> ServiceError:
        """Wait for proxy_deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_elb_proxy.types.get_proxy_response.GetProxyResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_proxy(  # noqa: F841
                    config_overrides=config_overrides, proxy_identifier=proxy_identifier
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("proxy_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def delete_proxy(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.delete_proxy_response.DeleteProxyResponse":
        """Deletes a proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.operation_not_permitted_exception.OperationNotPermittedException: The requested operation is not permitted.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete a proxy
            The following example deletes the specified proxy. You must turn off deletion protection before you can delete a proxy.

            >>> await client.delete_proxy(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.delete_proxy_request.DeleteProxyRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.delete_proxy_response.DeleteProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.delete_proxy

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.delete_proxy.async_delete_proxy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProxy")
        )
        input_: capo_elb_proxy.types.delete_proxy_request.DeleteProxyRequest = {
            "proxy_identifier": proxy_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_proxies(
        self,
        *,
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_proxies_response.ListProxiesResponse":
        """Lists the proxies owned by the caller account.

        Args:
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list your proxies
            The following example lists the proxies owned by the calling account.

            >>> await client.list_proxies()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.list_proxies_request.ListProxiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.list_proxies_response.ListProxiesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_proxies

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.list_proxies.async_list_proxies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProxies")
        )
        input_: capo_elb_proxy.types.list_proxies_request.ListProxiesRequest = {}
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

    async def iter_list_proxies(
        self,
        *,
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_elb_proxy.types.proxy_summary.ProxySummary]":
        _token = next_token
        while True:
            _response = await self.list_proxies(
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

    async def associate_certificate(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        certificate_identifier: "capo_elb_proxy.types.certificate_identifier.CertificateIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.associate_certificate_response.AssociateCertificateResponse":
        """Associates an ACM certificate with the specified Proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            certificate_identifier (str): The Amazon Resource Name (ARN) of the ACM certificate.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To associate a certificate with a proxy
            The following example associates the specified ACM certificate with the specified proxy.

            >>> await client.associate_certificate(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', certificate_identifier='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.associate_certificate_request.AssociateCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.associate_certificate_response.AssociateCertificateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.associate_certificate

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.associate_certificate.async_associate_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateCertificate")
        )
        input_: capo_elb_proxy.types.associate_certificate_request.AssociateCertificateRequest = {
            "proxy_identifier": proxy_identifier,
            "certificate_identifier": certificate_identifier,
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
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        certificate_identifier: "capo_elb_proxy.types.certificate_identifier.CertificateIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.disassociate_certificate_response.DisassociateCertificateResponse":
        """Disassociates an ACM certificate from the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            certificate_identifier (str): The Amazon Resource Name (ARN) of the ACM certificate.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To disassociate a certificate from a proxy
            The following example disassociates the specified ACM certificate from the specified proxy.

            >>> await client.disassociate_certificate(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', certificate_identifier='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.disassociate_certificate_request.DisassociateCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.disassociate_certificate_response.DisassociateCertificateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.disassociate_certificate

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.disassociate_certificate.async_disassociate_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateCertificate")
        )
        input_: capo_elb_proxy.types.disassociate_certificate_request.DisassociateCertificateRequest = {
            "proxy_identifier": proxy_identifier,
            "certificate_identifier": certificate_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_proxy_attributes(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> (
        "capo_elb_proxy.types.get_proxy_attributes_response.GetProxyAttributesResponse"
    ):
        """Retrieves the attributes for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the attributes for a proxy
            The following example gets the attributes for the specified proxy. The output includes the default value of each attribute that you can update.

            >>> await client.get_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.get_proxy_attributes_request.GetProxyAttributesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.get_proxy_attributes_response.GetProxyAttributesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_attributes

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.get_proxy_attributes.async_get_proxy_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProxyAttributes")
        )
        input_: capo_elb_proxy.types.get_proxy_attributes_request.GetProxyAttributesRequest = {
            "proxy_identifier": proxy_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_proxy_configuration_contents(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        include_config_file: Optional[bool] = None,
        include_config_archive: Optional[bool] = None,
    ) -> "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse":
        """Retrieves the configuration file, the configuration archive, or both for the specified proxy. This operation is separate from GetProxy so that you can grant access to proxy metadata without granting access to the configuration content.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            include_config_file (bool, optional): Indicates whether to include the configuration file contents in the response. The default is `false`.
            include_config_archive (bool, optional): Indicates whether to include the configuration archive contents in the response. The default is `false`.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the configuration for a proxy
            The following example gets the configuration file for the specified proxy. The configuration archive isn't included.

            >>> await client.get_proxy_configuration_contents(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', include_config_file=True, include_config_archive=False)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.get_proxy_configuration_contents_request.GetProxyConfigurationContentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_configuration_contents

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.get_proxy_configuration_contents.async_get_proxy_configuration_contents(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.get_proxy_configuration_contents_response

            return capo_elb_proxy.types.get_proxy_configuration_contents_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetProxyConfigurationContents", redact_output=_redact_output
            ),
        )
        input_: capo_elb_proxy.types.get_proxy_configuration_contents_request.GetProxyConfigurationContentsRequest = {
            "proxy_identifier": proxy_identifier
        }
        if include_config_file is not None:
            input_["include_config_file"] = include_config_file
        if include_config_archive is not None:
            input_["include_config_archive"] = include_config_archive

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_proxy_update(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        update_identifier: "capo_elb_proxy.types.proxy_update_identifier.ProxyUpdateIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.get_proxy_update_response.GetProxyUpdateResponse":
        """Retrieves information about the specified proxy update.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            update_identifier (str): The ID of the update.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a proxy update
            The following example gets information about the specified update for the specified proxy. The configuration is valid and was applied to all proxy nodes.

            >>> await client.get_proxy_update(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', update_identifier='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.get_proxy_update_request.GetProxyUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.get_proxy_update_response.GetProxyUpdateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_update

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.get_proxy_update.async_get_proxy_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProxyUpdate")
        )
        input_: capo_elb_proxy.types.get_proxy_update_request.GetProxyUpdateRequest = {
            "proxy_identifier": proxy_identifier,
            "update_identifier": update_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_proxy_update_complete(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        update_identifier: "capo_elb_proxy.types.proxy_update_identifier.ProxyUpdateIdentifier",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 120,
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.get_proxy_update_response.GetProxyUpdateResponse":
        """Wait for proxy_update_complete.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            update_identifier (str): The ID of the update.
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_elb_proxy.types.get_proxy_update_response.GetProxyUpdateResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_proxy_update(  # noqa: F841
                    config_overrides=config_overrides,
                    proxy_identifier=proxy_identifier,
                    update_identifier=update_identifier,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("state.propagation_status", op_output),
                "stringEquals",
                "complete",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("state.propagation_status", op_output),
                "stringEquals",
                "failed",
            ):
                raise WaiterFailedError(
                    "proxy_update_complete",
                    "output state.propagationStatus stringEquals failed (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("state.propagation_status", op_output),
                "stringEquals",
                "cancelled",
            ):
                raise WaiterFailedError(
                    "proxy_update_complete",
                    "output state.propagationStatus stringEquals cancelled (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("state.propagation_status", op_output),
                "stringEquals",
                "skipped",
            ):
                raise WaiterFailedError(
                    "proxy_update_complete",
                    "output state.propagationStatus stringEquals skipped (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("state.validation_status", op_output),
                "stringEquals",
                "invalid",
            ):
                raise WaiterFailedError(
                    "proxy_update_complete",
                    "output state.validationStatus stringEquals invalid (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("proxy_update_complete", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def list_certificate_associations(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_certificate_associations_response.ListCertificateAssociationsResponse":
        """Lists the ACM certificate associations for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the certificate associations for a proxy
            The following example lists the ACM certificates associated with the specified proxy.

            >>> await client.list_certificate_associations(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.list_certificate_associations_request.ListCertificateAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.list_certificate_associations_response.ListCertificateAssociationsResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_certificate_associations

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.list_certificate_associations.async_list_certificate_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCertificateAssociations")
        )
        input_: capo_elb_proxy.types.list_certificate_associations_request.ListCertificateAssociationsRequest = {
            "proxy_identifier": proxy_identifier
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

    async def iter_list_certificate_associations(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_elb_proxy.types.certificate_association.CertificateAssociation]":
        _token = next_token
        while True:
            _response = await self.list_certificate_associations(
                config_overrides=config_overrides,
                proxy_identifier=proxy_identifier,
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

    async def list_proxy_updates(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_proxy_updates_response.ListProxyUpdatesResponse":
        """Lists the updates for the specified proxy, most recently submitted first.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the updates for a proxy
            The following example lists the updates for the specified proxy.

            >>> await client.list_proxy_updates(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.list_proxy_updates_request.ListProxyUpdatesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.list_proxy_updates_response.ListProxyUpdatesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_proxy_updates

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.list_proxy_updates.async_list_proxy_updates(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProxyUpdates")
        )
        input_: capo_elb_proxy.types.list_proxy_updates_request.ListProxyUpdatesRequest = {
            "proxy_identifier": proxy_identifier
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

    async def iter_list_proxy_updates(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_elb_proxy.types.proxy_update_summary.ProxyUpdateSummary]":
        _token = next_token
        while True:
            _response = await self.list_proxy_updates(
                config_overrides=config_overrides,
                proxy_identifier=proxy_identifier,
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

    async def update_proxy_attributes(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        attributes: "capo_elb_proxy.types.proxy_attribute_list.ProxyAttributeList",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.update_proxy_attributes_response.UpdateProxyAttributesResponse":
        """Updates the attributes for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            attributes (list[capo_elb_proxy.types.attribute.Attribute]): The attributes to update. Attributes that you don't specify are unchanged.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To enable deletion protection
            The following example enables deletion protection for the specified proxy.

            >>> await client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'deletion_protection.enabled', 'value': 'true'}])
            To change the Envoy log level
            The following example changes the Envoy log level for the specified proxy to debug.

            >>> await client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'envoy.log_level', 'value': 'debug'}])
            To change the log level for specific Envoy components
            The following example changes the log level for the http and router Envoy components on the specified proxy to debug. Components that aren't specified use the log level set by envoy.log_level.

            >>> await client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'envoy.component_log_level', 'value': 'http:debug,router:debug'}])
            To enable AWS WAF fail open
            The following example enables AWS WAF fail open for the specified proxy.

            >>> await client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'waf.fail_open.enabled', 'value': 'true'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.update_proxy_attributes_request.UpdateProxyAttributesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.update_proxy_attributes_response.UpdateProxyAttributesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_attributes

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.update_proxy_attributes.async_update_proxy_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProxyAttributes")
        )
        input_: capo_elb_proxy.types.update_proxy_attributes_request.UpdateProxyAttributesRequest = {
            "proxy_identifier": proxy_identifier,
            "attributes": attributes,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_proxy_configuration(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        configuration_file: Optional[
            "capo_elb_proxy.types.configuration_file.ConfigurationFile"
        ] = None,
        configuration_archive: Optional[
            "capo_elb_proxy.types.configuration_archive.ConfigurationArchive"
        ] = None,
        reset_configuration_archive: Optional[bool] = None,
        customer_kms_key_arn: Optional[
            "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
        ] = None,
        reset_customer_kms_key_arn: Optional[bool] = None,
    ) -> "capo_elb_proxy.types.update_proxy_configuration_response.UpdateProxyConfigurationResponse":
        """Updates the configuration for the specified proxy. You can update the configuration file, the configuration archive, or both.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            configuration_file (capo_elb_proxy.types.configuration_file.ConfigurationFile, optional): The updated configuration file for the proxy. If you don't specify a value, the existing configuration file is unchanged.
            configuration_archive (capo_elb_proxy.types.configuration_archive.ConfigurationArchive, optional): The updated configuration archive for the proxy. If you don't specify a value, the existing configuration archive is unchanged.
            reset_configuration_archive (bool, optional): Indicates whether to remove the configuration archive from the proxy.
            customer_kms_key_arn (str, optional): The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. Specify a new ARN to set or rotate the key. If you don't specify a value, the existing key is unchanged.
            reset_customer_kms_key_arn (bool, optional): Indicates whether to remove the customer managed KMS key from the proxy and use the default service-owned key.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.prior_request_not_completed_exception.PriorRequestNotCompletedException: The request could not be completed because a prior request has not yet completed.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To update the configuration for a proxy
            The following example replaces the configuration file for the specified proxy. You can use the update ID in the output to track the progress of the update.

            >>> await client.update_proxy_configuration(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', configuration_file={'configurationBytes': 'c3RhdGljX3Jlc291cmNlczoKICBsaXN0ZW5lcnM6IFtdCg=='})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.update_proxy_configuration_response.UpdateProxyConfigurationResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_configuration

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.update_proxy_configuration.async_update_proxy_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.update_proxy_configuration_request

            return capo_elb_proxy.types.update_proxy_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateProxyConfiguration", redact_input=_redact_input),
        )
        input_: capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest = {
            "proxy_identifier": proxy_identifier
        }
        if configuration_file is not None:
            input_["configuration_file"] = configuration_file
        if configuration_archive is not None:
            input_["configuration_archive"] = configuration_archive
        if reset_configuration_archive is not None:
            input_["reset_configuration_archive"] = reset_configuration_archive
        if customer_kms_key_arn is not None:
            input_["customer_kms_key_arn"] = customer_kms_key_arn
        if reset_customer_kms_key_arn is not None:
            input_["reset_customer_kms_key_arn"] = reset_customer_kms_key_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_proxy_network_configuration(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        vpc_configuration: "capo_elb_proxy.types.update_proxy_vpc_configuration.UpdateProxyVpcConfiguration",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.update_proxy_network_configuration_response.UpdateProxyNetworkConfigurationResponse":
        """Updates the network configuration for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            vpc_configuration (capo_elb_proxy.types.update_proxy_vpc_configuration.UpdateProxyVpcConfiguration): The updated VPC configuration for the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To update the network configuration for a proxy
            The following example replaces the security groups for the specified proxy. The subnets don't change.

            >>> await client.update_proxy_network_configuration(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', vpc_configuration={'securityGroups': [{'securityGroupId': 'sg-1a2b3c4d'}]})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.update_proxy_network_configuration_request.UpdateProxyNetworkConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.update_proxy_network_configuration_response.UpdateProxyNetworkConfigurationResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_network_configuration

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.update_proxy_network_configuration.async_update_proxy_network_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProxyNetworkConfiguration")
        )
        input_: capo_elb_proxy.types.update_proxy_network_configuration_request.UpdateProxyNetworkConfigurationRequest = {
            "proxy_identifier": proxy_identifier,
            "vpc_configuration": vpc_configuration,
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
