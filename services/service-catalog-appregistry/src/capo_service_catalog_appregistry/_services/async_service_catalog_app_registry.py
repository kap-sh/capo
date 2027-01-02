"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#AWS242AppRegistry``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_service_catalog_appregistry._auth._signers
import capo_service_catalog_appregistry._auth._sigv4
from capo_service_catalog_appregistry._auth._identity import Credentials
from capo_service_catalog_appregistry._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_service_catalog_appregistry._auth._zapros_handler import AuthMiddleware
from capo_service_catalog_appregistry._pagination import resolve_path as _resolve_path
from capo_service_catalog_appregistry._services._aws_config import aaws_config
from capo_service_catalog_appregistry._services._pipeline import (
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
    import capo_service_catalog_appregistry.types.app_registry_configuration
    import capo_service_catalog_appregistry.types.application_specifier
    import capo_service_catalog_appregistry.types.application_summary
    import capo_service_catalog_appregistry.types.arn
    import capo_service_catalog_appregistry.types.associate_attribute_group_request
    import capo_service_catalog_appregistry.types.associate_attribute_group_response
    import capo_service_catalog_appregistry.types.associate_resource_request
    import capo_service_catalog_appregistry.types.associate_resource_response
    import capo_service_catalog_appregistry.types.attribute_group_details
    import capo_service_catalog_appregistry.types.attribute_group_id
    import capo_service_catalog_appregistry.types.attribute_group_specifier
    import capo_service_catalog_appregistry.types.attribute_group_summary
    import capo_service_catalog_appregistry.types.attributes
    import capo_service_catalog_appregistry.types.client_token
    import capo_service_catalog_appregistry.types.create_application_request
    import capo_service_catalog_appregistry.types.create_application_response
    import capo_service_catalog_appregistry.types.create_attribute_group_request
    import capo_service_catalog_appregistry.types.create_attribute_group_response
    import capo_service_catalog_appregistry.types.delete_application_request
    import capo_service_catalog_appregistry.types.delete_application_response
    import capo_service_catalog_appregistry.types.delete_attribute_group_request
    import capo_service_catalog_appregistry.types.delete_attribute_group_response
    import capo_service_catalog_appregistry.types.description
    import capo_service_catalog_appregistry.types.disassociate_attribute_group_request
    import capo_service_catalog_appregistry.types.disassociate_attribute_group_response
    import capo_service_catalog_appregistry.types.disassociate_resource_request
    import capo_service_catalog_appregistry.types.disassociate_resource_response
    import capo_service_catalog_appregistry.types.get_application_request
    import capo_service_catalog_appregistry.types.get_application_response
    import capo_service_catalog_appregistry.types.get_associated_resource_filter
    import capo_service_catalog_appregistry.types.get_associated_resource_request
    import capo_service_catalog_appregistry.types.get_associated_resource_response
    import capo_service_catalog_appregistry.types.get_attribute_group_request
    import capo_service_catalog_appregistry.types.get_attribute_group_response
    import capo_service_catalog_appregistry.types.get_configuration_response
    import capo_service_catalog_appregistry.types.list_applications_request
    import capo_service_catalog_appregistry.types.list_applications_response
    import capo_service_catalog_appregistry.types.list_associated_attribute_groups_request
    import capo_service_catalog_appregistry.types.list_associated_attribute_groups_response
    import capo_service_catalog_appregistry.types.list_associated_resources_request
    import capo_service_catalog_appregistry.types.list_associated_resources_response
    import capo_service_catalog_appregistry.types.list_attribute_groups_for_application_request
    import capo_service_catalog_appregistry.types.list_attribute_groups_for_application_response
    import capo_service_catalog_appregistry.types.list_attribute_groups_request
    import capo_service_catalog_appregistry.types.list_attribute_groups_response
    import capo_service_catalog_appregistry.types.list_tags_for_resource_request
    import capo_service_catalog_appregistry.types.list_tags_for_resource_response
    import capo_service_catalog_appregistry.types.max_results
    import capo_service_catalog_appregistry.types.name
    import capo_service_catalog_appregistry.types.next_token
    import capo_service_catalog_appregistry.types.options
    import capo_service_catalog_appregistry.types.put_configuration_request
    import capo_service_catalog_appregistry.types.resource_info
    import capo_service_catalog_appregistry.types.resource_specifier
    import capo_service_catalog_appregistry.types.resource_type
    import capo_service_catalog_appregistry.types.sync_resource_request
    import capo_service_catalog_appregistry.types.sync_resource_response
    import capo_service_catalog_appregistry.types.tag_keys
    import capo_service_catalog_appregistry.types.tag_resource_request
    import capo_service_catalog_appregistry.types.tag_resource_response
    import capo_service_catalog_appregistry.types.tags
    import capo_service_catalog_appregistry.types.untag_resource_request
    import capo_service_catalog_appregistry.types.untag_resource_response
    import capo_service_catalog_appregistry.types.update_application_request
    import capo_service_catalog_appregistry.types.update_application_response
    import capo_service_catalog_appregistry.types.update_attribute_group_request
    import capo_service_catalog_appregistry.types.update_attribute_group_response


class AsyncServiceCatalogAppRegistryClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncServiceCatalogAppRegistryClient:
    """A client for the ``ServiceCatalogAppRegistry`` service.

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
        self._config = AsyncServiceCatalogAppRegistryClientConfig(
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
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncServiceCatalogAppRegistryClientConfig = config_overrides or {}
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

    async def associate_attribute_group(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        attribute_group: "capo_service_catalog_appregistry.types.attribute_group_specifier.AttributeGroupSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.associate_attribute_group_response.AssociateAttributeGroupResponse":
        """<p>Associates an attribute group with an application to augment the application's metadata with the group's attributes. This feature enables applications to be described with user-defined details that are machine-readable, such as third-party integrations.</p>

        Args:
            application (str): <p> The name, ID, or ARN of the application. </p>
            attribute_group (str): <p> The name, ID, or ARN of the attribute group that holds the attributes to describe the application. </p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The maximum number of resources per account has been reached.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.associate_attribute_group_request.AssociateAttributeGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.associate_attribute_group_response.AssociateAttributeGroupResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.associate_attribute_group

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.associate_attribute_group.async_associate_attribute_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateAttributeGroup")
        )
        input_: capo_service_catalog_appregistry.types.associate_attribute_group_request.AssociateAttributeGroupRequest = {
            "application": application,
            "attribute_group": attribute_group,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_resource(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        resource_type: "capo_service_catalog_appregistry.types.resource_type.ResourceType",
        resource: "capo_service_catalog_appregistry.types.resource_specifier.ResourceSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        options: Optional[
            "capo_service_catalog_appregistry.types.options.Options"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.associate_resource_response.AssociateResourceResponse":
        """<p> Associates a resource with an application. The resource can be specified by its ARN or name. The application can be specified by ARN, ID, or name. </p> <p> <b>Minimum permissions</b> </p> <p> You must have the following permissions to associate a resource using the <code>OPTIONS</code> parameter set to <code>APPLY_APPLICATION_TAG</code>. </p> <ul> <li> <p> <code>tag:GetResources</code> </p> </li> <li> <p> <code>tag:TagResources</code> </p> </li> </ul> <p> You must also have these additional permissions if you don't use the <code>AWSServiceCatalogAppRegistryFullAccess</code> policy. For more information, see <a href="https://docs.aws.amazon.com/servicecatalog/latest/arguide/full.html">AWSServiceCatalogAppRegistryFullAccess</a> in the AppRegistry Administrator Guide. </p> <ul> <li> <p> <code>resource-groups:AssociateResource</code> </p> </li> <li> <p> <code>cloudformation:UpdateStack</code> </p> </li> <li> <p> <code>cloudformation:DescribeStacks</code> </p> </li> </ul> <note> <p> In addition, you must have the tagging permission defined by the Amazon Web Services service that creates the resource. For more information, see <a href="https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_TagResources.html">TagResources</a> in the <i>Resource Groups Tagging API Reference</i>. </p> </note>

        Args:
            application (str): <p> The name, ID, or ARN of the application. </p>
            resource_type (capo_service_catalog_appregistry.types.resource_type.ResourceType): <p>The type of resource of which the application will be associated.</p>
            resource (str): <p>The name or ID of the resource of which the application will be associated.</p>
            options (list[capo_service_catalog_appregistry.types.association_option.AssociationOption], optional): <p> Determines whether an application tag is applied or skipped. </p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The maximum number of resources per account has been reached.</p>
            capo_service_catalog_appregistry.errors.throttling_exception.ThrottlingException: <p> The maximum number of API requests has been exceeded. </p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.associate_resource_request.AssociateResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.associate_resource_response.AssociateResourceResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.associate_resource

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.associate_resource.async_associate_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateResource")
        )
        input_: capo_service_catalog_appregistry.types.associate_resource_request.AssociateResourceRequest = {
            "application": application,
            "resource_type": resource_type,
            "resource": resource,
        }
        if options is not None:
            input_["options"] = options

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_application(
        self,
        *,
        name: "capo_service_catalog_appregistry.types.name.Name",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        description: Optional[
            "capo_service_catalog_appregistry.types.description.Description"
        ] = None,
        tags: Optional["capo_service_catalog_appregistry.types.tags.Tags"] = None,
        client_token: Optional[
            "capo_service_catalog_appregistry.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.create_application_response.CreateApplicationResponse":
        """<p>Creates a new application that is the top-level node in a hierarchy of related cloud resource abstractions.</p>

        Args:
            name (str): <p>The name of the application. The name must be unique in the region in which you are creating the application.</p>
            description (str, optional): <p>The description of the application.</p>
            tags (dict[str, str], optional): <p>Key-value pairs you can use to associate with the application.</p>
            client_token (str, optional): <p>A unique identifier that you provide to ensure idempotency. If you retry a request that completed successfully using the same client token and the same parameters, the retry succeeds without performing any further actions. If you retry a successful request using the same client token, but one or more of the parameters are different, the retry fails.</p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The maximum number of resources per account has been reached.</p>
            capo_service_catalog_appregistry.errors.throttling_exception.ThrottlingException: <p> The maximum number of API requests has been exceeded. </p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.create_application_request.CreateApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.create_application_response.CreateApplicationResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.create_application

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.create_application.async_create_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApplication")
        )
        input_: capo_service_catalog_appregistry.types.create_application_request.CreateApplicationRequest = {
            "name": name,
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

    async def create_attribute_group(
        self,
        *,
        name: "capo_service_catalog_appregistry.types.name.Name",
        attributes: "capo_service_catalog_appregistry.types.attributes.Attributes",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        description: Optional[
            "capo_service_catalog_appregistry.types.description.Description"
        ] = None,
        tags: Optional["capo_service_catalog_appregistry.types.tags.Tags"] = None,
        client_token: Optional[
            "capo_service_catalog_appregistry.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.create_attribute_group_response.CreateAttributeGroupResponse":
        """<p>Creates a new attribute group as a container for user-defined attributes. This feature enables users to have full control over their cloud application's metadata in a rich machine-readable format to facilitate integration with automated workflows and third-party tools.</p>

        Args:
            name (str): <p>The name of the attribute group.</p>
            description (str, optional): <p>The description of the attribute group that the user provides.</p>
            attributes (str): <p>A JSON string in the form of nested key-value pairs that represent the attributes in the group and describes an application and its components.</p>
            tags (dict[str, str], optional): <p>Key-value pairs you can use to associate with the attribute group.</p>
            client_token (str, optional): <p>A unique identifier that you provide to ensure idempotency. If you retry a request that completed successfully using the same client token and the same parameters, the retry succeeds without performing any further actions. If you retry a successful request using the same client token, but one or more of the parameters are different, the retry fails.</p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The maximum number of resources per account has been reached.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.create_attribute_group_request.CreateAttributeGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.create_attribute_group_response.CreateAttributeGroupResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.create_attribute_group

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.create_attribute_group.async_create_attribute_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAttributeGroup")
        )
        input_: capo_service_catalog_appregistry.types.create_attribute_group_request.CreateAttributeGroupRequest = {
            "name": name,
            "attributes": attributes,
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

    async def delete_application(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.delete_application_response.DeleteApplicationResponse":
        """<p>Deletes an application that is specified either by its application ID, name, or ARN. All associated attribute groups and resources must be disassociated from it before deleting an application.</p>

        Args:
            application (str): <p> The name, ID, or ARN of the application. </p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.delete_application_request.DeleteApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.delete_application_response.DeleteApplicationResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.delete_application

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.delete_application.async_delete_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApplication")
        )
        input_: capo_service_catalog_appregistry.types.delete_application_request.DeleteApplicationRequest = {
            "application": application
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_attribute_group(
        self,
        *,
        attribute_group: "capo_service_catalog_appregistry.types.attribute_group_specifier.AttributeGroupSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.delete_attribute_group_response.DeleteAttributeGroupResponse":
        """<p>Deletes an attribute group, specified either by its attribute group ID, name, or ARN.</p>

        Args:
            attribute_group (str): <p> The name, ID, or ARN of the attribute group that holds the attributes to describe the application. </p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.delete_attribute_group_request.DeleteAttributeGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.delete_attribute_group_response.DeleteAttributeGroupResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.delete_attribute_group

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.delete_attribute_group.async_delete_attribute_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAttributeGroup")
        )
        input_: capo_service_catalog_appregistry.types.delete_attribute_group_request.DeleteAttributeGroupRequest = {
            "attribute_group": attribute_group
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_attribute_group(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        attribute_group: "capo_service_catalog_appregistry.types.attribute_group_specifier.AttributeGroupSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.disassociate_attribute_group_response.DisassociateAttributeGroupResponse":
        """<p>Disassociates an attribute group from an application to remove the extra attributes contained in the attribute group from the application's metadata. This operation reverts <code>AssociateAttributeGroup</code>.</p>

        Args:
            application (str): <p> The name, ID, or ARN of the application. </p>
            attribute_group (str): <p> The name, ID, or ARN of the attribute group that holds the attributes to describe the application. </p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.disassociate_attribute_group_request.DisassociateAttributeGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.disassociate_attribute_group_response.DisassociateAttributeGroupResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.disassociate_attribute_group

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.disassociate_attribute_group.async_disassociate_attribute_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateAttributeGroup")
        )
        input_: capo_service_catalog_appregistry.types.disassociate_attribute_group_request.DisassociateAttributeGroupRequest = {
            "application": application,
            "attribute_group": attribute_group,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_resource(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        resource_type: "capo_service_catalog_appregistry.types.resource_type.ResourceType",
        resource: "capo_service_catalog_appregistry.types.resource_specifier.ResourceSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.disassociate_resource_response.DisassociateResourceResponse":
        """<p> Disassociates a resource from application. Both the resource and the application can be specified either by ID or name. </p> <p> <b>Minimum permissions</b> </p> <p> You must have the following permissions to remove a resource that's been associated with an application using the <code>APPLY_APPLICATION_TAG</code> option for <a href="https://docs.aws.amazon.com/servicecatalog/latest/dg/API_app-registry_AssociateResource.html">AssociateResource</a>. </p> <ul> <li> <p> <code>tag:GetResources</code> </p> </li> <li> <p> <code>tag:UntagResources</code> </p> </li> </ul> <p> You must also have the following permissions if you don't use the <code>AWSServiceCatalogAppRegistryFullAccess</code> policy. For more information, see <a href="https://docs.aws.amazon.com/servicecatalog/latest/arguide/full.html">AWSServiceCatalogAppRegistryFullAccess</a> in the AppRegistry Administrator Guide. </p> <ul> <li> <p> <code>resource-groups:DisassociateResource</code> </p> </li> <li> <p> <code>cloudformation:UpdateStack</code> </p> </li> <li> <p> <code>cloudformation:DescribeStacks</code> </p> </li> </ul> <note> <p> In addition, you must have the tagging permission defined by the Amazon Web Services service that creates the resource. For more information, see <a href="https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_UntTagResources.html">UntagResources</a> in the <i>Resource Groups Tagging API Reference</i>. </p> </note>

        Args:
            application (str): <p>The name or ID of the application.</p>
            resource_type (capo_service_catalog_appregistry.types.resource_type.ResourceType): <p>The type of the resource that is being disassociated.</p>
            resource (str): <p>The name or ID of the resource.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.throttling_exception.ThrottlingException: <p> The maximum number of API requests has been exceeded. </p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.disassociate_resource_request.DisassociateResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.disassociate_resource_response.DisassociateResourceResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.disassociate_resource

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.disassociate_resource.async_disassociate_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateResource")
        )
        input_: capo_service_catalog_appregistry.types.disassociate_resource_request.DisassociateResourceRequest = {
            "application": application,
            "resource_type": resource_type,
            "resource": resource,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_application(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.get_application_response.GetApplicationResponse":
        """<p> Retrieves metadata information about one of your applications. The application can be specified by its ARN, ID, or name (which is unique within one account in one region at a given point in time). Specify by ARN or ID in automated workflows if you want to make sure that the exact same application is returned or a <code>ResourceNotFoundException</code> is thrown, avoiding the ABA addressing problem. </p>

        Args:
            application (str): <p> The name, ID, or ARN of the application. </p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.get_application_request.GetApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.get_application_response.GetApplicationResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.get_application

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.get_application.async_get_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetApplication")
        )
        input_: capo_service_catalog_appregistry.types.get_application_request.GetApplicationRequest = {
            "application": application
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_associated_resource(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        resource_type: "capo_service_catalog_appregistry.types.resource_type.ResourceType",
        resource: "capo_service_catalog_appregistry.types.resource_specifier.ResourceSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        resource_tag_status: Optional[
            "capo_service_catalog_appregistry.types.get_associated_resource_filter.GetAssociatedResourceFilter"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.get_associated_resource_response.GetAssociatedResourceResponse":
        """<p>Gets the resource associated with the application.</p>

        Args:
            application (str): <p> The name, ID, or ARN of the application. </p>
            resource_type (capo_service_catalog_appregistry.types.resource_type.ResourceType): <p>The type of resource associated with the application.</p>
            resource (str): <p>The name or ID of the resource associated with the application.</p>
            next_token (str, optional): <p> A unique pagination token for each page of results. Make the call again with the returned token to retrieve the next page of results. </p>
            resource_tag_status (list[capo_service_catalog_appregistry.types.resource_item_status.ResourceItemStatus], optional): <p> States whether an application tag is applied, not applied, in the process of being applied, or skipped. </p>
            max_results (int, optional): <p> The maximum number of results to return. If the parameter is omitted, it defaults to 25. The value is optional. </p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.get_associated_resource_request.GetAssociatedResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.get_associated_resource_response.GetAssociatedResourceResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.get_associated_resource

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.get_associated_resource.async_get_associated_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAssociatedResource")
        )
        input_: capo_service_catalog_appregistry.types.get_associated_resource_request.GetAssociatedResourceRequest = {
            "application": application,
            "resource_type": resource_type,
            "resource": resource,
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if resource_tag_status is not None:
            input_["resource_tag_status"] = resource_tag_status
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_attribute_group(
        self,
        *,
        attribute_group: "capo_service_catalog_appregistry.types.attribute_group_specifier.AttributeGroupSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.get_attribute_group_response.GetAttributeGroupResponse":
        """<p> Retrieves an attribute group by its ARN, ID, or name. The attribute group can be specified by its ARN, ID, or name. </p>

        Args:
            attribute_group (str): <p> The name, ID, or ARN of the attribute group that holds the attributes to describe the application. </p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.get_attribute_group_request.GetAttributeGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.get_attribute_group_response.GetAttributeGroupResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.get_attribute_group

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.get_attribute_group.async_get_attribute_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAttributeGroup")
        )
        input_: capo_service_catalog_appregistry.types.get_attribute_group_request.GetAttributeGroupRequest = {
            "attribute_group": attribute_group
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_configuration(
        self,
        *,
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.get_configuration_response.GetConfigurationResponse":
        """<p> Retrieves a <code>TagKey</code> configuration from an account. </p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[None]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.get_configuration_response.GetConfigurationResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.get_configuration

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.get_configuration.async_get_configuration(
                req.options
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConfiguration")
        )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=None, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_applications(
        self,
        *,
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.list_applications_response.ListApplicationsResponse":
        """<p>Retrieves a list of all of your applications. Results are paginated.</p>

        Args:
            next_token (str, optional): <p>The token to use to get the next page of results after a previous API call. </p>
            max_results (int, optional): <p>The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.list_applications_request.ListApplicationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.list_applications_response.ListApplicationsResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.list_applications

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.list_applications.async_list_applications(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApplications")
        )
        input_: capo_service_catalog_appregistry.types.list_applications_request.ListApplicationsRequest = {}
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

    async def iter_list_applications(
        self,
        *,
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_service_catalog_appregistry.types.application_summary.ApplicationSummary]":
        _token = next_token
        while True:
            _response = await self.list_applications(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("applications",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_associated_attribute_groups(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.list_associated_attribute_groups_response.ListAssociatedAttributeGroupsResponse":
        """<p>Lists all attribute groups that are associated with specified application. Results are paginated.</p>

        Args:
            application (str): <p>The name or ID of the application.</p>
            next_token (str, optional): <p>The token to use to get the next page of results after a previous API call. </p>
            max_results (int, optional): <p>The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.list_associated_attribute_groups_request.ListAssociatedAttributeGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.list_associated_attribute_groups_response.ListAssociatedAttributeGroupsResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.list_associated_attribute_groups

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.list_associated_attribute_groups.async_list_associated_attribute_groups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssociatedAttributeGroups")
        )
        input_: capo_service_catalog_appregistry.types.list_associated_attribute_groups_request.ListAssociatedAttributeGroupsRequest = {
            "application": application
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

    async def iter_list_associated_attribute_groups(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_service_catalog_appregistry.types.attribute_group_id.AttributeGroupId]":
        _token = next_token
        while True:
            _response = await self.list_associated_attribute_groups(
                config_overrides=config_overrides,
                application=application,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("attribute_groups",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_associated_resources(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.list_associated_resources_response.ListAssociatedResourcesResponse":
        """<p> Lists all of the resources that are associated with the specified application. Results are paginated. </p> <note> <p> If you share an application, and a consumer account associates a tag query to the application, all of the users who can access the application can also view the tag values in all accounts that are associated with it using this API. </p> </note>

        Args:
            application (str): <p> The name, ID, or ARN of the application. </p>
            next_token (str, optional): <p>The token to use to get the next page of results after a previous API call. </p>
            max_results (int, optional): <p>The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.list_associated_resources_request.ListAssociatedResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.list_associated_resources_response.ListAssociatedResourcesResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.list_associated_resources

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.list_associated_resources.async_list_associated_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssociatedResources")
        )
        input_: capo_service_catalog_appregistry.types.list_associated_resources_request.ListAssociatedResourcesRequest = {
            "application": application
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

    async def iter_list_associated_resources(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_service_catalog_appregistry.types.resource_info.ResourceInfo]":
        _token = next_token
        while True:
            _response = await self.list_associated_resources(
                config_overrides=config_overrides,
                application=application,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("resources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_attribute_groups(
        self,
        *,
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.list_attribute_groups_response.ListAttributeGroupsResponse":
        """<p>Lists all attribute groups which you have access to. Results are paginated.</p>

        Args:
            next_token (str, optional): <p>The token to use to get the next page of results after a previous API call. </p>
            max_results (int, optional): <p>The upper bound of the number of results to return (cannot exceed 25). If this parameter is omitted, it defaults to 25. This value is optional.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.list_attribute_groups_request.ListAttributeGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.list_attribute_groups_response.ListAttributeGroupsResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.list_attribute_groups

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.list_attribute_groups.async_list_attribute_groups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAttributeGroups")
        )
        input_: capo_service_catalog_appregistry.types.list_attribute_groups_request.ListAttributeGroupsRequest = {}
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

    async def iter_list_attribute_groups(
        self,
        *,
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_service_catalog_appregistry.types.attribute_group_summary.AttributeGroupSummary]":
        _token = next_token
        while True:
            _response = await self.list_attribute_groups(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("attribute_groups",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_attribute_groups_for_application(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.list_attribute_groups_for_application_response.ListAttributeGroupsForApplicationResponse":
        """<p>Lists the details of all attribute groups associated with a specific application. The results display in pages.</p>

        Args:
            application (str): <p>The name or ID of the application.</p>
            next_token (str, optional): <p>This token retrieves the next page of results after a previous API call.</p>
            max_results (int, optional): <p>The upper bound of the number of results to return. The value cannot exceed 25. If you omit this parameter, it defaults to 25. This value is optional.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.list_attribute_groups_for_application_request.ListAttributeGroupsForApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.list_attribute_groups_for_application_response.ListAttributeGroupsForApplicationResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.list_attribute_groups_for_application

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.list_attribute_groups_for_application.async_list_attribute_groups_for_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAttributeGroupsForApplication")
        )
        input_: capo_service_catalog_appregistry.types.list_attribute_groups_for_application_request.ListAttributeGroupsForApplicationRequest = {
            "application": application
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

    async def iter_list_attribute_groups_for_application(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        next_token: Optional[
            "capo_service_catalog_appregistry.types.next_token.NextToken"
        ] = None,
        max_results: Optional[
            "capo_service_catalog_appregistry.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_service_catalog_appregistry.types.attribute_group_details.AttributeGroupDetails]":
        _token = next_token
        while True:
            _response = await self.list_attribute_groups_for_application(
                config_overrides=config_overrides,
                application=application,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("attribute_groups_details",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_service_catalog_appregistry.types.arn.Arn",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists all of the tags on the resource.</p>

        Args:
            resource_arn (str): <p>The Amazon resource name (ARN) that specifies the resource.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_service_catalog_appregistry.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_configuration(
        self,
        *,
        configuration: "capo_service_catalog_appregistry.types.app_registry_configuration.AppRegistryConfiguration",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> None:
        """<p> Associates a <code>TagKey</code> configuration to an account. </p>

        Args:
            configuration (capo_service_catalog_appregistry.types.app_registry_configuration.AppRegistryConfiguration): <p> Associates a <code>TagKey</code> configuration to an account. </p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.put_configuration_request.PutConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.put_configuration

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.put_configuration.async_put_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutConfiguration")
        )
        input_: capo_service_catalog_appregistry.types.put_configuration_request.PutConfigurationRequest = {
            "configuration": configuration
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def sync_resource(
        self,
        *,
        resource_type: "capo_service_catalog_appregistry.types.resource_type.ResourceType",
        resource: "capo_service_catalog_appregistry.types.resource_specifier.ResourceSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.sync_resource_response.SyncResourceResponse":
        """<p>Syncs the resource with current AppRegistry records.</p> <p>Specifically, the resource’s AppRegistry system tags sync with its associated application. We remove the resource's AppRegistry system tags if it does not associate with the application. The caller must have permissions to read and update the resource.</p>

        Args:
            resource_type (capo_service_catalog_appregistry.types.resource_type.ResourceType): <p>The type of resource of which the application will be associated.</p>
            resource (str): <p>An entity you can work with and specify with a name or ID. Examples include an Amazon EC2 instance, an Amazon Web Services CloudFormation stack, or an Amazon S3 bucket.</p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.throttling_exception.ThrottlingException: <p> The maximum number of API requests has been exceeded. </p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.sync_resource_request.SyncResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.sync_resource_response.SyncResourceResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.sync_resource

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.sync_resource.async_sync_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SyncResource")
        )
        input_: capo_service_catalog_appregistry.types.sync_resource_request.SyncResourceRequest = {
            "resource_type": resource_type,
            "resource": resource,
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
        resource_arn: "capo_service_catalog_appregistry.types.arn.Arn",
        tags: "capo_service_catalog_appregistry.types.tags.Tags",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.tag_resource_response.TagResourceResponse":
        """<p>Assigns one or more tags (key-value pairs) to the specified resource.</p> <p>Each tag consists of a key and an optional value. If a tag with the same key is already associated with the resource, this action updates its value.</p> <p>This operation returns an empty response if the call was successful.</p>

        Args:
            resource_arn (str): <p>The Amazon resource name (ARN) that specifies the resource.</p>
            tags (dict[str, str]): <p>The new or modified tags for the resource.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.tag_resource

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_service_catalog_appregistry.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_service_catalog_appregistry.types.arn.Arn",
        tag_keys: "capo_service_catalog_appregistry.types.tag_keys.TagKeys",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
    ) -> "capo_service_catalog_appregistry.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from a resource.</p> <p>This operation returns an empty response if the call was successful.</p>

        Args:
            resource_arn (str): <p>The Amazon resource name (ARN) that specifies the resource.</p>
            tag_keys (list[str]): <p>A list of the tag keys to remove from the specified resource.</p>

        Raises:
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.untag_resource

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_service_catalog_appregistry.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_application(
        self,
        *,
        application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        name: Optional["capo_service_catalog_appregistry.types.name.Name"] = None,
        description: Optional[
            "capo_service_catalog_appregistry.types.description.Description"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.update_application_response.UpdateApplicationResponse":
        """<p>Updates an existing application with new attributes.</p>

        Args:
            application (str): <p> The name, ID, or ARN of the application that will be updated. </p>
            name (str, optional): <p>Deprecated: The new name of the application. The name must be unique in the region in which you are updating the application. Please do not use this field as we have stopped supporting name updates.</p>
            description (str, optional): <p>The new description of the application.</p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.throttling_exception.ThrottlingException: <p> The maximum number of API requests has been exceeded. </p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.update_application_request.UpdateApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.update_application_response.UpdateApplicationResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.update_application

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.update_application.async_update_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateApplication")
        )
        input_: capo_service_catalog_appregistry.types.update_application_request.UpdateApplicationRequest = {
            "application": application
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_attribute_group(
        self,
        *,
        attribute_group: "capo_service_catalog_appregistry.types.attribute_group_specifier.AttributeGroupSpecifier",
        config_overrides: Optional[AsyncServiceCatalogAppRegistryClientConfig] = None,
        name: Optional["capo_service_catalog_appregistry.types.name.Name"] = None,
        description: Optional[
            "capo_service_catalog_appregistry.types.description.Description"
        ] = None,
        attributes: Optional[
            "capo_service_catalog_appregistry.types.attributes.Attributes"
        ] = None,
    ) -> "capo_service_catalog_appregistry.types.update_attribute_group_response.UpdateAttributeGroupResponse":
        """<p>Updates an existing attribute group with new details. </p>

        Args:
            attribute_group (str): <p> The name, ID, or ARN of the attribute group that holds the attributes to describe the application. </p>
            name (str, optional): <p>Deprecated: The new name of the attribute group. The name must be unique in the region in which you are updating the attribute group. Please do not use this field as we have stopped supporting name updates.</p>
            description (str, optional): <p>The description of the attribute group that the user provides.</p>
            attributes (str, optional): <p>A JSON string in the form of nested key-value pairs that represent the attributes in the group and describes an application and its components.</p>

        Raises:
            capo_service_catalog_appregistry.errors.conflict_exception.ConflictException: <p>There was a conflict when processing the request (for example, a resource with the given name already exists within the account).</p>
            capo_service_catalog_appregistry.errors.internal_server_exception.InternalServerException: <p>The service is experiencing internal problems.</p>
            capo_service_catalog_appregistry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource does not exist.</p>
            capo_service_catalog_appregistry.errors.validation_exception.ValidationException: <p>The request has invalid or missing parameters.</p>
            capo_service_catalog_appregistry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_service_catalog_appregistry.types.update_attribute_group_request.UpdateAttributeGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_service_catalog_appregistry.types.update_attribute_group_response.UpdateAttributeGroupResponse"
        ]:
            import capo_service_catalog_appregistry._operations.aws242_app_registry.update_attribute_group

            (
                output,
                http_response,
            ) = await capo_service_catalog_appregistry._operations.aws242_app_registry.update_attribute_group.async_update_attribute_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAttributeGroup")
        )
        input_: capo_service_catalog_appregistry.types.update_attribute_group_request.UpdateAttributeGroupRequest = {
            "attribute_group": attribute_group
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if attributes is not None:
            input_["attributes"] = attributes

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
