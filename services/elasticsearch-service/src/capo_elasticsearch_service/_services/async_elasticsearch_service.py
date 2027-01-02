"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#AmazonElasticsearchService2015``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_elasticsearch_service._auth._signers
import capo_elasticsearch_service._auth._sigv4
from capo_elasticsearch_service._auth._identity import Credentials
from capo_elasticsearch_service._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_elasticsearch_service._auth._zapros_handler import AuthMiddleware
from capo_elasticsearch_service._pagination import resolve_path as _resolve_path
from capo_elasticsearch_service._services._aws_config import aaws_config
from capo_elasticsearch_service._services._pipeline import (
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
    import capo_elasticsearch_service.types.accept_inbound_cross_cluster_search_connection_request
    import capo_elasticsearch_service.types.accept_inbound_cross_cluster_search_connection_response
    import capo_elasticsearch_service.types.add_tags_request
    import capo_elasticsearch_service.types.advanced_options
    import capo_elasticsearch_service.types.advanced_security_options_input
    import capo_elasticsearch_service.types.arn
    import capo_elasticsearch_service.types.associate_package_request
    import capo_elasticsearch_service.types.associate_package_response
    import capo_elasticsearch_service.types.authorize_vpc_endpoint_access_request
    import capo_elasticsearch_service.types.authorize_vpc_endpoint_access_response
    import capo_elasticsearch_service.types.auto_tune_options
    import capo_elasticsearch_service.types.auto_tune_options_input
    import capo_elasticsearch_service.types.automated_snapshot_pause_request_options
    import capo_elasticsearch_service.types.aws_account
    import capo_elasticsearch_service.types.boolean
    import capo_elasticsearch_service.types.cancel_domain_config_change_request
    import capo_elasticsearch_service.types.cancel_domain_config_change_response
    import capo_elasticsearch_service.types.cancel_elasticsearch_service_software_update_request
    import capo_elasticsearch_service.types.cancel_elasticsearch_service_software_update_response
    import capo_elasticsearch_service.types.catalog_options
    import capo_elasticsearch_service.types.client_token
    import capo_elasticsearch_service.types.cognito_options
    import capo_elasticsearch_service.types.commit_message
    import capo_elasticsearch_service.types.connection_alias
    import capo_elasticsearch_service.types.create_elasticsearch_domain_request
    import capo_elasticsearch_service.types.create_elasticsearch_domain_response
    import capo_elasticsearch_service.types.create_outbound_cross_cluster_search_connection_request
    import capo_elasticsearch_service.types.create_outbound_cross_cluster_search_connection_response
    import capo_elasticsearch_service.types.create_package_request
    import capo_elasticsearch_service.types.create_package_response
    import capo_elasticsearch_service.types.create_vpc_endpoint_request
    import capo_elasticsearch_service.types.create_vpc_endpoint_response
    import capo_elasticsearch_service.types.cross_cluster_search_connection_id
    import capo_elasticsearch_service.types.cutover_request_options
    import capo_elasticsearch_service.types.delete_elasticsearch_domain_request
    import capo_elasticsearch_service.types.delete_elasticsearch_domain_response
    import capo_elasticsearch_service.types.delete_inbound_cross_cluster_search_connection_request
    import capo_elasticsearch_service.types.delete_inbound_cross_cluster_search_connection_response
    import capo_elasticsearch_service.types.delete_outbound_cross_cluster_search_connection_request
    import capo_elasticsearch_service.types.delete_outbound_cross_cluster_search_connection_response
    import capo_elasticsearch_service.types.delete_package_request
    import capo_elasticsearch_service.types.delete_package_response
    import capo_elasticsearch_service.types.delete_vpc_endpoint_request
    import capo_elasticsearch_service.types.delete_vpc_endpoint_response
    import capo_elasticsearch_service.types.deployment_strategy_options
    import capo_elasticsearch_service.types.deployment_strategy_override_options
    import capo_elasticsearch_service.types.describe_domain_auto_tunes_request
    import capo_elasticsearch_service.types.describe_domain_auto_tunes_response
    import capo_elasticsearch_service.types.describe_domain_change_progress_request
    import capo_elasticsearch_service.types.describe_domain_change_progress_response
    import capo_elasticsearch_service.types.describe_elasticsearch_domain_config_request
    import capo_elasticsearch_service.types.describe_elasticsearch_domain_config_response
    import capo_elasticsearch_service.types.describe_elasticsearch_domain_request
    import capo_elasticsearch_service.types.describe_elasticsearch_domain_response
    import capo_elasticsearch_service.types.describe_elasticsearch_domains_request
    import capo_elasticsearch_service.types.describe_elasticsearch_domains_response
    import capo_elasticsearch_service.types.describe_elasticsearch_instance_type_limits_request
    import capo_elasticsearch_service.types.describe_elasticsearch_instance_type_limits_response
    import capo_elasticsearch_service.types.describe_inbound_cross_cluster_search_connections_request
    import capo_elasticsearch_service.types.describe_inbound_cross_cluster_search_connections_response
    import capo_elasticsearch_service.types.describe_outbound_cross_cluster_search_connections_request
    import capo_elasticsearch_service.types.describe_outbound_cross_cluster_search_connections_response
    import capo_elasticsearch_service.types.describe_packages_filter_list
    import capo_elasticsearch_service.types.describe_packages_request
    import capo_elasticsearch_service.types.describe_packages_response
    import capo_elasticsearch_service.types.describe_reserved_elasticsearch_instance_offerings_request
    import capo_elasticsearch_service.types.describe_reserved_elasticsearch_instance_offerings_response
    import capo_elasticsearch_service.types.describe_reserved_elasticsearch_instances_request
    import capo_elasticsearch_service.types.describe_reserved_elasticsearch_instances_response
    import capo_elasticsearch_service.types.describe_vpc_endpoints_request
    import capo_elasticsearch_service.types.describe_vpc_endpoints_response
    import capo_elasticsearch_service.types.dissociate_package_request
    import capo_elasticsearch_service.types.dissociate_package_response
    import capo_elasticsearch_service.types.domain_arn
    import capo_elasticsearch_service.types.domain_endpoint_options
    import capo_elasticsearch_service.types.domain_engine_mode
    import capo_elasticsearch_service.types.domain_information
    import capo_elasticsearch_service.types.domain_name
    import capo_elasticsearch_service.types.domain_name_list
    import capo_elasticsearch_service.types.domain_use_case
    import capo_elasticsearch_service.types.dry_run
    import capo_elasticsearch_service.types.ebs_options
    import capo_elasticsearch_service.types.elasticsearch_cluster_config
    import capo_elasticsearch_service.types.elasticsearch_version_string
    import capo_elasticsearch_service.types.encryption_at_rest_options
    import capo_elasticsearch_service.types.engine_type
    import capo_elasticsearch_service.types.es_partition_instance_type
    import capo_elasticsearch_service.types.filter_list
    import capo_elasticsearch_service.types.get_compatible_elasticsearch_versions_request
    import capo_elasticsearch_service.types.get_compatible_elasticsearch_versions_response
    import capo_elasticsearch_service.types.get_package_version_history_request
    import capo_elasticsearch_service.types.get_package_version_history_response
    import capo_elasticsearch_service.types.get_upgrade_history_request
    import capo_elasticsearch_service.types.get_upgrade_history_response
    import capo_elasticsearch_service.types.get_upgrade_status_request
    import capo_elasticsearch_service.types.get_upgrade_status_response
    import capo_elasticsearch_service.types.guid
    import capo_elasticsearch_service.types.instance_count
    import capo_elasticsearch_service.types.list_domain_names_request
    import capo_elasticsearch_service.types.list_domain_names_response
    import capo_elasticsearch_service.types.list_domains_for_package_request
    import capo_elasticsearch_service.types.list_domains_for_package_response
    import capo_elasticsearch_service.types.list_elasticsearch_instance_types_request
    import capo_elasticsearch_service.types.list_elasticsearch_instance_types_response
    import capo_elasticsearch_service.types.list_elasticsearch_versions_request
    import capo_elasticsearch_service.types.list_elasticsearch_versions_response
    import capo_elasticsearch_service.types.list_packages_for_domain_request
    import capo_elasticsearch_service.types.list_packages_for_domain_response
    import capo_elasticsearch_service.types.list_tags_request
    import capo_elasticsearch_service.types.list_tags_response
    import capo_elasticsearch_service.types.list_vpc_endpoint_access_request
    import capo_elasticsearch_service.types.list_vpc_endpoint_access_response
    import capo_elasticsearch_service.types.list_vpc_endpoints_for_domain_request
    import capo_elasticsearch_service.types.list_vpc_endpoints_for_domain_response
    import capo_elasticsearch_service.types.list_vpc_endpoints_request
    import capo_elasticsearch_service.types.list_vpc_endpoints_response
    import capo_elasticsearch_service.types.log_publishing_options
    import capo_elasticsearch_service.types.max_results
    import capo_elasticsearch_service.types.next_token
    import capo_elasticsearch_service.types.node_to_node_encryption_options
    import capo_elasticsearch_service.types.package_description
    import capo_elasticsearch_service.types.package_id
    import capo_elasticsearch_service.types.package_name
    import capo_elasticsearch_service.types.package_source
    import capo_elasticsearch_service.types.package_type
    import capo_elasticsearch_service.types.policy_document
    import capo_elasticsearch_service.types.purchase_reserved_elasticsearch_instance_offering_request
    import capo_elasticsearch_service.types.purchase_reserved_elasticsearch_instance_offering_response
    import capo_elasticsearch_service.types.reject_inbound_cross_cluster_search_connection_request
    import capo_elasticsearch_service.types.reject_inbound_cross_cluster_search_connection_response
    import capo_elasticsearch_service.types.remove_tags_request
    import capo_elasticsearch_service.types.reservation_token
    import capo_elasticsearch_service.types.retention_options
    import capo_elasticsearch_service.types.revoke_vpc_endpoint_access_request
    import capo_elasticsearch_service.types.revoke_vpc_endpoint_access_response
    import capo_elasticsearch_service.types.snapshot_options
    import capo_elasticsearch_service.types.start_elasticsearch_service_software_update_request
    import capo_elasticsearch_service.types.start_elasticsearch_service_software_update_response
    import capo_elasticsearch_service.types.string_list
    import capo_elasticsearch_service.types.tag_list
    import capo_elasticsearch_service.types.traffic_split_request_options
    import capo_elasticsearch_service.types.update_clone_request
    import capo_elasticsearch_service.types.update_clone_response
    import capo_elasticsearch_service.types.update_elasticsearch_domain_config_request
    import capo_elasticsearch_service.types.update_elasticsearch_domain_config_response
    import capo_elasticsearch_service.types.update_package_request
    import capo_elasticsearch_service.types.update_package_response
    import capo_elasticsearch_service.types.update_vpc_endpoint_request
    import capo_elasticsearch_service.types.update_vpc_endpoint_response
    import capo_elasticsearch_service.types.upgrade_elasticsearch_domain_request
    import capo_elasticsearch_service.types.upgrade_elasticsearch_domain_response
    import capo_elasticsearch_service.types.vpc_endpoint_id
    import capo_elasticsearch_service.types.vpc_endpoint_id_list
    import capo_elasticsearch_service.types.vpc_options


class AsyncElasticsearchServiceClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncElasticsearchServiceClient:
    """A client for the ``ElasticsearchService`` service.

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
        self._config = AsyncElasticsearchServiceClientConfig(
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
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncElasticsearchServiceClientConfig = config_overrides or {}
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

    async def accept_inbound_cross_cluster_search_connection(
        self,
        *,
        cross_cluster_search_connection_id: "capo_elasticsearch_service.types.cross_cluster_search_connection_id.CrossClusterSearchConnectionId",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.accept_inbound_cross_cluster_search_connection_response.AcceptInboundCrossClusterSearchConnectionResponse":
        """<p>Allows the destination domain owner to accept an inbound cross-cluster search connection request.</p>

        Args:
            cross_cluster_search_connection_id (str): <p>The id of the inbound connection that you want to accept.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.accept_inbound_cross_cluster_search_connection_request.AcceptInboundCrossClusterSearchConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.accept_inbound_cross_cluster_search_connection_response.AcceptInboundCrossClusterSearchConnectionResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.accept_inbound_cross_cluster_search_connection

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.accept_inbound_cross_cluster_search_connection.async_accept_inbound_cross_cluster_search_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("AcceptInboundCrossClusterSearchConnection"),
        )
        input_: capo_elasticsearch_service.types.accept_inbound_cross_cluster_search_connection_request.AcceptInboundCrossClusterSearchConnectionRequest = {
            "cross_cluster_search_connection_id": cross_cluster_search_connection_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def add_tags(
        self,
        *,
        arn: "capo_elasticsearch_service.types.arn.ARN",
        tag_list: "capo_elasticsearch_service.types.tag_list.TagList",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> None:
        """<p>Attaches tags to an existing Elasticsearch domain. Tags are a set of case-sensitive key value pairs. An Elasticsearch domain may have up to 10 tags. See <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-managedomains.html#es-managedomains-awsresorcetagging" target="_blank"> Tagging Amazon Elasticsearch Service Domains for more information.</a></p>

        Args:
            arn (str): <p> Specify the <code>ARN</code> for which you want to add the tags.</p>
            tag_list (list[capo_elasticsearch_service.types.tag.Tag]): <p> List of <code>Tag</code> that need to be added for the Elasticsearch domain. </p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.add_tags_request.AddTagsRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.add_tags

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.add_tags.async_add_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddTags")
        )
        input_: capo_elasticsearch_service.types.add_tags_request.AddTagsRequest = {
            "arn": arn,
            "tag_list": tag_list,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_package(
        self,
        *,
        package_id: "capo_elasticsearch_service.types.package_id.PackageID",
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.associate_package_response.AssociatePackageResponse":
        """<p>Associates a package with an Amazon ES domain.</p>

        Args:
            package_id (str): <p>Internal ID of the package that you want to associate with a domain. Use <code>DescribePackages</code> to find this value.</p>
            domain_name (str): <p>Name of the domain that you want to associate the package with.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.conflict_exception.ConflictException: <p>An error occurred because the client attempts to remove a resource that is currently in use. Returns HTTP status code 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.associate_package_request.AssociatePackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.associate_package_response.AssociatePackageResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.associate_package

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.associate_package.async_associate_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociatePackage")
        )
        input_: capo_elasticsearch_service.types.associate_package_request.AssociatePackageRequest = {
            "package_id": package_id,
            "domain_name": domain_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def authorize_vpc_endpoint_access(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        account: "capo_elasticsearch_service.types.aws_account.AWSAccount",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.authorize_vpc_endpoint_access_response.AuthorizeVpcEndpointAccessResponse":
        """<p>Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.</p>

        Args:
            domain_name (str): <p>The name of the OpenSearch Service domain to provide access to.</p>
            account (str): <p>The account ID to grant access to.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.authorize_vpc_endpoint_access_request.AuthorizeVpcEndpointAccessRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.authorize_vpc_endpoint_access_response.AuthorizeVpcEndpointAccessResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.authorize_vpc_endpoint_access

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.authorize_vpc_endpoint_access.async_authorize_vpc_endpoint_access(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AuthorizeVpcEndpointAccess")
        )
        input_: capo_elasticsearch_service.types.authorize_vpc_endpoint_access_request.AuthorizeVpcEndpointAccessRequest = {
            "domain_name": domain_name,
            "account": account,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_domain_config_change(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        dry_run: Optional["capo_elasticsearch_service.types.dry_run.DryRun"] = None,
    ) -> "capo_elasticsearch_service.types.cancel_domain_config_change_response.CancelDomainConfigChangeResponse":
        """<p>Cancels a pending configuration change on an Amazon OpenSearch Service domain.</p>

        Args:
            domain_name (str): <p>Name of the OpenSearch Service domain configuration request to cancel.</p>
            dry_run (bool, optional): <p>When set to <b>True</b>, returns the list of change IDs and properties that will be cancelled without actually cancelling the change.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.cancel_domain_config_change_request.CancelDomainConfigChangeRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.cancel_domain_config_change_response.CancelDomainConfigChangeResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.cancel_domain_config_change

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.cancel_domain_config_change.async_cancel_domain_config_change(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelDomainConfigChange")
        )
        input_: capo_elasticsearch_service.types.cancel_domain_config_change_request.CancelDomainConfigChangeRequest = {
            "domain_name": domain_name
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

    async def cancel_elasticsearch_service_software_update(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.cancel_elasticsearch_service_software_update_response.CancelElasticsearchServiceSoftwareUpdateResponse":
        """<p>Cancels a scheduled service software update for an Amazon ES domain. You can only perform this operation before the <code>AutomatedUpdateDate</code> and when the <code>UpdateStatus</code> is in the <code>PENDING_UPDATE</code> state.</p>

        Args:
            domain_name (str): <p>The name of the domain that you want to stop the latest service software update on.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.cancel_elasticsearch_service_software_update_request.CancelElasticsearchServiceSoftwareUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.cancel_elasticsearch_service_software_update_response.CancelElasticsearchServiceSoftwareUpdateResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.cancel_elasticsearch_service_software_update

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.cancel_elasticsearch_service_software_update.async_cancel_elasticsearch_service_software_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CancelElasticsearchServiceSoftwareUpdate"),
        )
        input_: capo_elasticsearch_service.types.cancel_elasticsearch_service_software_update_request.CancelElasticsearchServiceSoftwareUpdateRequest = {
            "domain_name": domain_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_elasticsearch_domain(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        elasticsearch_version: Optional[
            "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString"
        ] = None,
        elasticsearch_cluster_config: Optional[
            "capo_elasticsearch_service.types.elasticsearch_cluster_config.ElasticsearchClusterConfig"
        ] = None,
        ebs_options: Optional[
            "capo_elasticsearch_service.types.ebs_options.EBSOptions"
        ] = None,
        access_policies: Optional[
            "capo_elasticsearch_service.types.policy_document.PolicyDocument"
        ] = None,
        snapshot_options: Optional[
            "capo_elasticsearch_service.types.snapshot_options.SnapshotOptions"
        ] = None,
        vpc_options: Optional[
            "capo_elasticsearch_service.types.vpc_options.VPCOptions"
        ] = None,
        cognito_options: Optional[
            "capo_elasticsearch_service.types.cognito_options.CognitoOptions"
        ] = None,
        encryption_at_rest_options: Optional[
            "capo_elasticsearch_service.types.encryption_at_rest_options.EncryptionAtRestOptions"
        ] = None,
        node_to_node_encryption_options: Optional[
            "capo_elasticsearch_service.types.node_to_node_encryption_options.NodeToNodeEncryptionOptions"
        ] = None,
        advanced_options: Optional[
            "capo_elasticsearch_service.types.advanced_options.AdvancedOptions"
        ] = None,
        log_publishing_options: Optional[
            "capo_elasticsearch_service.types.log_publishing_options.LogPublishingOptions"
        ] = None,
        catalog_options: Optional[
            "capo_elasticsearch_service.types.catalog_options.CatalogOptions"
        ] = None,
        domain_endpoint_options: Optional[
            "capo_elasticsearch_service.types.domain_endpoint_options.DomainEndpointOptions"
        ] = None,
        advanced_security_options: Optional[
            "capo_elasticsearch_service.types.advanced_security_options_input.AdvancedSecurityOptionsInput"
        ] = None,
        auto_tune_options: Optional[
            "capo_elasticsearch_service.types.auto_tune_options_input.AutoTuneOptionsInput"
        ] = None,
        tag_list: Optional["capo_elasticsearch_service.types.tag_list.TagList"] = None,
        deployment_strategy_options: Optional[
            "capo_elasticsearch_service.types.deployment_strategy_options.DeploymentStrategyOptions"
        ] = None,
        automated_snapshot_pause_options: Optional[
            "capo_elasticsearch_service.types.automated_snapshot_pause_request_options.AutomatedSnapshotPauseRequestOptions"
        ] = None,
        use_case: Optional[
            "capo_elasticsearch_service.types.domain_use_case.DomainUseCase"
        ] = None,
        engine_mode: Optional[
            "capo_elasticsearch_service.types.domain_engine_mode.DomainEngineMode"
        ] = None,
    ) -> "capo_elasticsearch_service.types.create_elasticsearch_domain_response.CreateElasticsearchDomainResponse":
        """<p>Creates a new Elasticsearch domain. For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomains" target="_blank">Creating Elasticsearch Domains</a> in the <i>Amazon Elasticsearch Service Developer Guide</i>.</p>

        Args:
            domain_name (str): <p>The name of the Elasticsearch domain that you are creating. Domain names are unique across the domains owned by an account within an AWS region. Domain names must start with a lowercase letter and can contain the following characters: a-z (lowercase), 0-9, and - (hyphen).</p>
            elasticsearch_version (str, optional): <p>String of format X.Y to specify version for the Elasticsearch domain eg. "1.5" or "2.3". For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomains" target="_blank">Creating Elasticsearch Domains</a> in the <i>Amazon Elasticsearch Service Developer Guide</i>.</p>
            elasticsearch_cluster_config (capo_elasticsearch_service.types.elasticsearch_cluster_config.ElasticsearchClusterConfig, optional): <p>Configuration options for an Elasticsearch domain. Specifies the instance type and number of instances in the domain cluster. </p>
            ebs_options (capo_elasticsearch_service.types.ebs_options.EBSOptions, optional): <p>Options to enable, disable and specify the type and size of EBS storage volumes. </p>
            access_policies (str, optional): <p> IAM access policy as a JSON-formatted string.</p>
            snapshot_options (capo_elasticsearch_service.types.snapshot_options.SnapshotOptions, optional): <p>Option to set time, in UTC format, of the daily automated snapshot. Default value is 0 hours. </p>
            vpc_options (capo_elasticsearch_service.types.vpc_options.VPCOptions, optional): <p>Options to specify the subnets and security groups for VPC endpoint. For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html#es-creating-vpc" target="_blank">Creating a VPC</a> in <i>VPC Endpoints for Amazon Elasticsearch Service Domains</i></p>
            cognito_options (capo_elasticsearch_service.types.cognito_options.CognitoOptions, optional): <p>Options to specify the Cognito user and identity pools for Kibana authentication. For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-cognito-auth.html" target="_blank">Amazon Cognito Authentication for Kibana</a>.</p>
            encryption_at_rest_options (capo_elasticsearch_service.types.encryption_at_rest_options.EncryptionAtRestOptions, optional): <p>Specifies the Encryption At Rest Options.</p>
            node_to_node_encryption_options (capo_elasticsearch_service.types.node_to_node_encryption_options.NodeToNodeEncryptionOptions, optional): <p>Specifies the NodeToNodeEncryptionOptions.</p>
            advanced_options (dict[str, str], optional): <p> Option to allow references to indices in an HTTP request body. Must be <code>false</code> when configuring access to individual sub-resources. By default, the value is <code>true</code>. See <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-advanced-options" target="_blank">Configuration Advanced Options</a> for more information.</p>
            log_publishing_options (dict[capo_elasticsearch_service.types.log_type.LogType, capo_elasticsearch_service.types.log_publishing_option.LogPublishingOption], optional): <p>Map of <code>LogType</code> and <code>LogPublishingOption</code>, each containing options to publish a given type of Elasticsearch log.</p>
            catalog_options (capo_elasticsearch_service.types.catalog_options.CatalogOptions, optional): <p>Options for publishing the domain's data to a data catalog, such as a service-managed Amazon S3 Tables catalog.</p>
            domain_endpoint_options (capo_elasticsearch_service.types.domain_endpoint_options.DomainEndpointOptions, optional): <p>Options to specify configuration that will be applied to the domain endpoint.</p>
            advanced_security_options (capo_elasticsearch_service.types.advanced_security_options_input.AdvancedSecurityOptionsInput, optional): <p>Specifies advanced security options.</p>
            auto_tune_options (capo_elasticsearch_service.types.auto_tune_options_input.AutoTuneOptionsInput, optional): <p>Specifies Auto-Tune options.</p>
            tag_list (list[capo_elasticsearch_service.types.tag.Tag], optional): <p>A list of <code>Tag</code> added during domain creation.</p>
            deployment_strategy_options (capo_elasticsearch_service.types.deployment_strategy_options.DeploymentStrategyOptions, optional): <p>Specifies the deployment strategy options.</p>
            automated_snapshot_pause_options (capo_elasticsearch_service.types.automated_snapshot_pause_request_options.AutomatedSnapshotPauseRequestOptions, optional): <p>Specifies the automated snapshot pause options for the domain.</p> <important> <p>Suspending snapshots reduces data protection. You cannot restore your domain to points in time when snapshots are suspended. Use this feature only for short-term operational needs such as migrations or maintenance windows.</p> </important> <p>Maximum suspension duration: 3 days.</p>
            use_case (capo_elasticsearch_service.types.domain_use_case.DomainUseCase, optional): <p>The primary use case for the domain. For valid values, see <code>DomainUseCase</code>.</p>
            engine_mode (capo_elasticsearch_service.types.domain_engine_mode.DomainEngineMode, optional): <p>The engine mode for the domain. For valid values and requirements, see <code>DomainEngineMode</code>.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.invalid_type_exception.InvalidTypeException: <p>An exception for trying to create or access sub-resource that is either invalid or not supported. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>An exception for creating a resource that already exists. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.create_elasticsearch_domain_request.CreateElasticsearchDomainRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.create_elasticsearch_domain_response.CreateElasticsearchDomainResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.create_elasticsearch_domain

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.create_elasticsearch_domain.async_create_elasticsearch_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_elasticsearch_service.types.create_elasticsearch_domain_request.CreateElasticsearchDomainRequest",
        ) -> dict[str, Any]:
            import capo_elasticsearch_service.types.create_elasticsearch_domain_request

            return capo_elasticsearch_service.types.create_elasticsearch_domain_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateElasticsearchDomain", redact_input=_redact_input),
        )
        input_: capo_elasticsearch_service.types.create_elasticsearch_domain_request.CreateElasticsearchDomainRequest = {
            "domain_name": domain_name
        }
        if elasticsearch_version is not None:
            input_["elasticsearch_version"] = elasticsearch_version
        if elasticsearch_cluster_config is not None:
            input_["elasticsearch_cluster_config"] = elasticsearch_cluster_config
        if ebs_options is not None:
            input_["ebs_options"] = ebs_options
        if access_policies is not None:
            input_["access_policies"] = access_policies
        if snapshot_options is not None:
            input_["snapshot_options"] = snapshot_options
        if vpc_options is not None:
            input_["vpc_options"] = vpc_options
        if cognito_options is not None:
            input_["cognito_options"] = cognito_options
        if encryption_at_rest_options is not None:
            input_["encryption_at_rest_options"] = encryption_at_rest_options
        if node_to_node_encryption_options is not None:
            input_["node_to_node_encryption_options"] = node_to_node_encryption_options
        if advanced_options is not None:
            input_["advanced_options"] = advanced_options
        if log_publishing_options is not None:
            input_["log_publishing_options"] = log_publishing_options
        if catalog_options is not None:
            input_["catalog_options"] = catalog_options
        if domain_endpoint_options is not None:
            input_["domain_endpoint_options"] = domain_endpoint_options
        if advanced_security_options is not None:
            input_["advanced_security_options"] = advanced_security_options
        if auto_tune_options is not None:
            input_["auto_tune_options"] = auto_tune_options
        if tag_list is not None:
            input_["tag_list"] = tag_list
        if deployment_strategy_options is not None:
            input_["deployment_strategy_options"] = deployment_strategy_options
        if automated_snapshot_pause_options is not None:
            input_["automated_snapshot_pause_options"] = (
                automated_snapshot_pause_options
            )
        if use_case is not None:
            input_["use_case"] = use_case
        if engine_mode is not None:
            input_["engine_mode"] = engine_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_outbound_cross_cluster_search_connection(
        self,
        *,
        source_domain_info: "capo_elasticsearch_service.types.domain_information.DomainInformation",
        destination_domain_info: "capo_elasticsearch_service.types.domain_information.DomainInformation",
        connection_alias: "capo_elasticsearch_service.types.connection_alias.ConnectionAlias",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.create_outbound_cross_cluster_search_connection_response.CreateOutboundCrossClusterSearchConnectionResponse":
        """<p>Creates a new cross-cluster search connection from a source domain to a destination domain.</p>

        Args:
            source_domain_info (capo_elasticsearch_service.types.domain_information.DomainInformation): <p>Specifies the <code><a>DomainInformation</a></code> for the source Elasticsearch domain.</p>
            destination_domain_info (capo_elasticsearch_service.types.domain_information.DomainInformation): <p>Specifies the <code><a>DomainInformation</a></code> for the destination Elasticsearch domain.</p>
            connection_alias (str): <p>Specifies the connection alias that will be used by the customer for this connection.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>An exception for creating a resource that already exists. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.create_outbound_cross_cluster_search_connection_request.CreateOutboundCrossClusterSearchConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.create_outbound_cross_cluster_search_connection_response.CreateOutboundCrossClusterSearchConnectionResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.create_outbound_cross_cluster_search_connection

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.create_outbound_cross_cluster_search_connection.async_create_outbound_cross_cluster_search_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateOutboundCrossClusterSearchConnection"),
        )
        input_: capo_elasticsearch_service.types.create_outbound_cross_cluster_search_connection_request.CreateOutboundCrossClusterSearchConnectionRequest = {
            "source_domain_info": source_domain_info,
            "destination_domain_info": destination_domain_info,
            "connection_alias": connection_alias,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_package(
        self,
        *,
        package_name: "capo_elasticsearch_service.types.package_name.PackageName",
        package_type: "capo_elasticsearch_service.types.package_type.PackageType",
        package_source: "capo_elasticsearch_service.types.package_source.PackageSource",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        package_description: Optional[
            "capo_elasticsearch_service.types.package_description.PackageDescription"
        ] = None,
    ) -> (
        "capo_elasticsearch_service.types.create_package_response.CreatePackageResponse"
    ):
        """<p>Create a package for use with Amazon ES domains.</p>

        Args:
            package_name (str): <p>Unique identifier for the package.</p>
            package_type (capo_elasticsearch_service.types.package_type.PackageType): <p>Type of package. Currently supports only TXT-DICTIONARY.</p>
            package_description (str, optional): <p>Description of the package.</p>
            package_source (capo_elasticsearch_service.types.package_source.PackageSource): <p>The customer S3 location <code>PackageSource</code> for importing the package.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.invalid_type_exception.InvalidTypeException: <p>An exception for trying to create or access sub-resource that is either invalid or not supported. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>An exception for creating a resource that already exists. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.create_package_request.CreatePackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.create_package_response.CreatePackageResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.create_package

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.create_package.async_create_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePackage")
        )
        input_: capo_elasticsearch_service.types.create_package_request.CreatePackageRequest = {
            "package_name": package_name,
            "package_type": package_type,
            "package_source": package_source,
        }
        if package_description is not None:
            input_["package_description"] = package_description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_vpc_endpoint(
        self,
        *,
        domain_arn: "capo_elasticsearch_service.types.domain_arn.DomainArn",
        vpc_options: "capo_elasticsearch_service.types.vpc_options.VPCOptions",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        client_token: Optional[
            "capo_elasticsearch_service.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.create_vpc_endpoint_response.CreateVpcEndpointResponse":
        """<p>Creates an Amazon OpenSearch Service-managed VPC endpoint.</p>

        Args:
            domain_arn (str): <p>The Amazon Resource Name (ARN) of the domain to grant access to.</p>
            vpc_options (capo_elasticsearch_service.types.vpc_options.VPCOptions): <p>Options to specify the subnets and security groups for the endpoint.</p>
            client_token (str, optional): <p>Unique, case-sensitive identifier to ensure idempotency of the request.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.conflict_exception.ConflictException: <p>An error occurred because the client attempts to remove a resource that is currently in use. Returns HTTP status code 409.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.create_vpc_endpoint_request.CreateVpcEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.create_vpc_endpoint_response.CreateVpcEndpointResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.create_vpc_endpoint

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.create_vpc_endpoint.async_create_vpc_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateVpcEndpoint")
        )
        input_: capo_elasticsearch_service.types.create_vpc_endpoint_request.CreateVpcEndpointRequest = {
            "domain_arn": domain_arn,
            "vpc_options": vpc_options,
        }
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_elasticsearch_domain(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.delete_elasticsearch_domain_response.DeleteElasticsearchDomainResponse":
        """<p>Permanently deletes the specified Elasticsearch domain and all of its data. Once a domain is deleted, it cannot be recovered.</p>

        Args:
            domain_name (str): <p>The name of the Elasticsearch domain that you want to permanently delete.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.delete_elasticsearch_domain_request.DeleteElasticsearchDomainRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.delete_elasticsearch_domain_response.DeleteElasticsearchDomainResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_elasticsearch_domain

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_elasticsearch_domain.async_delete_elasticsearch_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteElasticsearchDomain")
        )
        input_: capo_elasticsearch_service.types.delete_elasticsearch_domain_request.DeleteElasticsearchDomainRequest = {
            "domain_name": domain_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_elasticsearch_service_role(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> None:
        """<p>Deletes the service-linked role that Elasticsearch Service uses to manage and maintain VPC domains. Role deletion will fail if any existing VPC domains use the role. You must delete any such Elasticsearch domains before deleting the role. See <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html#es-enabling-slr" target="_blank">Deleting Elasticsearch Service Role</a> in <i>VPC Endpoints for Amazon Elasticsearch Service Domains</i>.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[None]",
        ) -> AsyncOperationResponse[None]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_elasticsearch_service_role

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_elasticsearch_service_role.async_delete_elasticsearch_service_role(
                req.options
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteElasticsearchServiceRole")
        )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=None, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_inbound_cross_cluster_search_connection(
        self,
        *,
        cross_cluster_search_connection_id: "capo_elasticsearch_service.types.cross_cluster_search_connection_id.CrossClusterSearchConnectionId",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.delete_inbound_cross_cluster_search_connection_response.DeleteInboundCrossClusterSearchConnectionResponse":
        """<p>Allows the destination domain owner to delete an existing inbound cross-cluster search connection.</p>

        Args:
            cross_cluster_search_connection_id (str): <p>The id of the inbound connection that you want to permanently delete.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.delete_inbound_cross_cluster_search_connection_request.DeleteInboundCrossClusterSearchConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.delete_inbound_cross_cluster_search_connection_response.DeleteInboundCrossClusterSearchConnectionResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_inbound_cross_cluster_search_connection

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_inbound_cross_cluster_search_connection.async_delete_inbound_cross_cluster_search_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteInboundCrossClusterSearchConnection"),
        )
        input_: capo_elasticsearch_service.types.delete_inbound_cross_cluster_search_connection_request.DeleteInboundCrossClusterSearchConnectionRequest = {
            "cross_cluster_search_connection_id": cross_cluster_search_connection_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_outbound_cross_cluster_search_connection(
        self,
        *,
        cross_cluster_search_connection_id: "capo_elasticsearch_service.types.cross_cluster_search_connection_id.CrossClusterSearchConnectionId",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.delete_outbound_cross_cluster_search_connection_response.DeleteOutboundCrossClusterSearchConnectionResponse":
        """<p>Allows the source domain owner to delete an existing outbound cross-cluster search connection.</p>

        Args:
            cross_cluster_search_connection_id (str): <p>The id of the outbound connection that you want to permanently delete.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.delete_outbound_cross_cluster_search_connection_request.DeleteOutboundCrossClusterSearchConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.delete_outbound_cross_cluster_search_connection_response.DeleteOutboundCrossClusterSearchConnectionResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_outbound_cross_cluster_search_connection

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_outbound_cross_cluster_search_connection.async_delete_outbound_cross_cluster_search_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteOutboundCrossClusterSearchConnection"),
        )
        input_: capo_elasticsearch_service.types.delete_outbound_cross_cluster_search_connection_request.DeleteOutboundCrossClusterSearchConnectionRequest = {
            "cross_cluster_search_connection_id": cross_cluster_search_connection_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_package(
        self,
        *,
        package_id: "capo_elasticsearch_service.types.package_id.PackageID",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> (
        "capo_elasticsearch_service.types.delete_package_response.DeletePackageResponse"
    ):
        """<p>Delete the package.</p>

        Args:
            package_id (str): <p>Internal ID of the package that you want to delete. Use <code>DescribePackages</code> to find this value.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.conflict_exception.ConflictException: <p>An error occurred because the client attempts to remove a resource that is currently in use. Returns HTTP status code 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.delete_package_request.DeletePackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.delete_package_response.DeletePackageResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_package

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_package.async_delete_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePackage")
        )
        input_: capo_elasticsearch_service.types.delete_package_request.DeletePackageRequest = {
            "package_id": package_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vpc_endpoint(
        self,
        *,
        vpc_endpoint_id: "capo_elasticsearch_service.types.vpc_endpoint_id.VpcEndpointId",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.delete_vpc_endpoint_response.DeleteVpcEndpointResponse":
        """<p>Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.</p>

        Args:
            vpc_endpoint_id (str): <p>The unique identifier of the endpoint to be deleted.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.delete_vpc_endpoint_request.DeleteVpcEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.delete_vpc_endpoint_response.DeleteVpcEndpointResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_vpc_endpoint

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.delete_vpc_endpoint.async_delete_vpc_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVpcEndpoint")
        )
        input_: capo_elasticsearch_service.types.delete_vpc_endpoint_request.DeleteVpcEndpointRequest = {
            "vpc_endpoint_id": vpc_endpoint_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_domain_auto_tunes(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.describe_domain_auto_tunes_response.DescribeDomainAutoTunesResponse":
        """<p>Provides scheduled Auto-Tune action details for the Elasticsearch domain, such as Auto-Tune action type, description, severity, and scheduled date.</p>

        Args:
            domain_name (str): <p>Specifies the domain name for which you want Auto-Tune action details.</p>
            max_results (int, optional): <p>Set this value to limit the number of results returned. If not specified, defaults to 100.</p>
            next_token (str, optional): <p>NextToken is sent in case the earlier API call results contain the NextToken. It is used for pagination.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_domain_auto_tunes_request.DescribeDomainAutoTunesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_domain_auto_tunes_response.DescribeDomainAutoTunesResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_domain_auto_tunes

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_domain_auto_tunes.async_describe_domain_auto_tunes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeDomainAutoTunes")
        )
        input_: capo_elasticsearch_service.types.describe_domain_auto_tunes_request.DescribeDomainAutoTunesRequest = {
            "domain_name": domain_name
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

    async def iter_describe_domain_auto_tunes(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.describe_domain_auto_tunes_response.DescribeDomainAutoTunesResponse]":
        _token = next_token
        while True:
            _response = await self.describe_domain_auto_tunes(
                config_overrides=config_overrides,
                domain_name=domain_name,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_domain_change_progress(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        change_id: Optional["capo_elasticsearch_service.types.guid.GUID"] = None,
    ) -> "capo_elasticsearch_service.types.describe_domain_change_progress_response.DescribeDomainChangeProgressResponse":
        """<p>Returns information about the current blue/green deployment happening on a domain, including a change ID, status, and progress stages.</p>

        Args:
            domain_name (str): <p>The domain you want to get the progress information about.</p>
            change_id (str, optional): <p>The specific change ID for which you want to get progress information. This is an optional parameter. If omitted, the service returns information about the most recent configuration change. </p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_domain_change_progress_request.DescribeDomainChangeProgressRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_domain_change_progress_response.DescribeDomainChangeProgressResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_domain_change_progress

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_domain_change_progress.async_describe_domain_change_progress(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeDomainChangeProgress")
        )
        input_: capo_elasticsearch_service.types.describe_domain_change_progress_request.DescribeDomainChangeProgressRequest = {
            "domain_name": domain_name
        }
        if change_id is not None:
            input_["change_id"] = change_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_elasticsearch_domain(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.describe_elasticsearch_domain_response.DescribeElasticsearchDomainResponse":
        """<p>Returns domain configuration information about the specified Elasticsearch domain, including the domain ID, domain endpoint, and domain ARN.</p>

        Args:
            domain_name (str): <p>The name of the Elasticsearch domain for which you want information.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_elasticsearch_domain_request.DescribeElasticsearchDomainRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_elasticsearch_domain_response.DescribeElasticsearchDomainResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_elasticsearch_domain

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_elasticsearch_domain.async_describe_elasticsearch_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeElasticsearchDomain")
        )
        input_: capo_elasticsearch_service.types.describe_elasticsearch_domain_request.DescribeElasticsearchDomainRequest = {
            "domain_name": domain_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_elasticsearch_domain_config(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.describe_elasticsearch_domain_config_response.DescribeElasticsearchDomainConfigResponse":
        """<p>Provides cluster configuration information about the specified Elasticsearch domain, such as the state, creation date, update version, and update date for cluster options.</p>

        Args:
            domain_name (str): <p>The Elasticsearch domain that you want to get information about.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_elasticsearch_domain_config_request.DescribeElasticsearchDomainConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_elasticsearch_domain_config_response.DescribeElasticsearchDomainConfigResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_elasticsearch_domain_config

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_elasticsearch_domain_config.async_describe_elasticsearch_domain_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeElasticsearchDomainConfig")
        )
        input_: capo_elasticsearch_service.types.describe_elasticsearch_domain_config_request.DescribeElasticsearchDomainConfigRequest = {
            "domain_name": domain_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_elasticsearch_domains(
        self,
        *,
        domain_names: "capo_elasticsearch_service.types.domain_name_list.DomainNameList",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.describe_elasticsearch_domains_response.DescribeElasticsearchDomainsResponse":
        """<p>Returns domain configuration information about the specified Elasticsearch domains, including the domain ID, domain endpoint, and domain ARN.</p>

        Args:
            domain_names (list[str]): <p>The Elasticsearch domains for which you want information.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_elasticsearch_domains_request.DescribeElasticsearchDomainsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_elasticsearch_domains_response.DescribeElasticsearchDomainsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_elasticsearch_domains

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_elasticsearch_domains.async_describe_elasticsearch_domains(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeElasticsearchDomains")
        )
        input_: capo_elasticsearch_service.types.describe_elasticsearch_domains_request.DescribeElasticsearchDomainsRequest = {
            "domain_names": domain_names
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_elasticsearch_instance_type_limits(
        self,
        *,
        instance_type: "capo_elasticsearch_service.types.es_partition_instance_type.ESPartitionInstanceType",
        elasticsearch_version: "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        domain_name: Optional[
            "capo_elasticsearch_service.types.domain_name.DomainName"
        ] = None,
    ) -> "capo_elasticsearch_service.types.describe_elasticsearch_instance_type_limits_response.DescribeElasticsearchInstanceTypeLimitsResponse":
        """<p> Describe Elasticsearch Limits for a given InstanceType and ElasticsearchVersion. When modifying existing Domain, specify the <code> <a>DomainName</a> </code> to know what Limits are supported for modifying. </p>

        Args:
            domain_name (str, optional): <p> DomainName represents the name of the Domain that we are trying to modify. This should be present only if we are querying for Elasticsearch <code> <a>Limits</a> </code> for existing domain. </p>
            instance_type (capo_elasticsearch_service.types.es_partition_instance_type.ESPartitionInstanceType): <p> The instance type for an Elasticsearch cluster for which Elasticsearch <code> <a>Limits</a> </code> are needed. </p>
            elasticsearch_version (str): <p> Version of Elasticsearch for which <code> <a>Limits</a> </code> are needed. </p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.invalid_type_exception.InvalidTypeException: <p>An exception for trying to create or access sub-resource that is either invalid or not supported. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_elasticsearch_instance_type_limits_request.DescribeElasticsearchInstanceTypeLimitsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_elasticsearch_instance_type_limits_response.DescribeElasticsearchInstanceTypeLimitsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_elasticsearch_instance_type_limits

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_elasticsearch_instance_type_limits.async_describe_elasticsearch_instance_type_limits(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeElasticsearchInstanceTypeLimits"),
        )
        input_: capo_elasticsearch_service.types.describe_elasticsearch_instance_type_limits_request.DescribeElasticsearchInstanceTypeLimitsRequest = {
            "instance_type": instance_type,
            "elasticsearch_version": elasticsearch_version,
        }
        if domain_name is not None:
            input_["domain_name"] = domain_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_inbound_cross_cluster_search_connections(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        filters: Optional[
            "capo_elasticsearch_service.types.filter_list.FilterList"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.describe_inbound_cross_cluster_search_connections_response.DescribeInboundCrossClusterSearchConnectionsResponse":
        """<p>Lists all the inbound cross-cluster search connections for a destination domain.</p>

        Args:
            filters (list[capo_elasticsearch_service.types.filter.Filter], optional): <p> A list of filters used to match properties for inbound cross-cluster search connection. Available <code><a>Filter</a></code> names for this operation are: <ul> <li>cross-cluster-search-connection-id</li> <li>source-domain-info.domain-name</li> <li>source-domain-info.owner-id</li> <li>source-domain-info.region</li> <li>destination-domain-info.domain-name</li> </ul> </p>
            max_results (int, optional): <p>Set this value to limit the number of results returned. If not specified, defaults to 100.</p>
            next_token (str, optional): <p> NextToken is sent in case the earlier API call results contain the NextToken. It is used for pagination.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.invalid_pagination_token_exception.InvalidPaginationTokenException: <p>The request processing has failed because of invalid pagination token provided by customer. Returns an HTTP status code of 400. </p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_inbound_cross_cluster_search_connections_request.DescribeInboundCrossClusterSearchConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_inbound_cross_cluster_search_connections_response.DescribeInboundCrossClusterSearchConnectionsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_inbound_cross_cluster_search_connections

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_inbound_cross_cluster_search_connections.async_describe_inbound_cross_cluster_search_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeInboundCrossClusterSearchConnections"),
        )
        input_: capo_elasticsearch_service.types.describe_inbound_cross_cluster_search_connections_request.DescribeInboundCrossClusterSearchConnectionsRequest = {}
        if filters is not None:
            input_["filters"] = filters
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

    async def iter_describe_inbound_cross_cluster_search_connections(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        filters: Optional[
            "capo_elasticsearch_service.types.filter_list.FilterList"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.describe_inbound_cross_cluster_search_connections_response.DescribeInboundCrossClusterSearchConnectionsResponse]":
        _token = next_token
        while True:
            _response = await self.describe_inbound_cross_cluster_search_connections(
                config_overrides=config_overrides,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_outbound_cross_cluster_search_connections(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        filters: Optional[
            "capo_elasticsearch_service.types.filter_list.FilterList"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.describe_outbound_cross_cluster_search_connections_response.DescribeOutboundCrossClusterSearchConnectionsResponse":
        """<p>Lists all the outbound cross-cluster search connections for a source domain.</p>

        Args:
            filters (list[capo_elasticsearch_service.types.filter.Filter], optional): <p> A list of filters used to match properties for outbound cross-cluster search connection. Available <code><a>Filter</a></code> names for this operation are: <ul> <li>cross-cluster-search-connection-id</li> <li>destination-domain-info.domain-name</li> <li>destination-domain-info.owner-id</li> <li>destination-domain-info.region</li> <li>source-domain-info.domain-name</li> </ul> </p>
            max_results (int, optional): <p>Set this value to limit the number of results returned. If not specified, defaults to 100.</p>
            next_token (str, optional): <p> NextToken is sent in case the earlier API call results contain the NextToken. It is used for pagination.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.invalid_pagination_token_exception.InvalidPaginationTokenException: <p>The request processing has failed because of invalid pagination token provided by customer. Returns an HTTP status code of 400. </p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_outbound_cross_cluster_search_connections_request.DescribeOutboundCrossClusterSearchConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_outbound_cross_cluster_search_connections_response.DescribeOutboundCrossClusterSearchConnectionsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_outbound_cross_cluster_search_connections

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_outbound_cross_cluster_search_connections.async_describe_outbound_cross_cluster_search_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeOutboundCrossClusterSearchConnections"),
        )
        input_: capo_elasticsearch_service.types.describe_outbound_cross_cluster_search_connections_request.DescribeOutboundCrossClusterSearchConnectionsRequest = {}
        if filters is not None:
            input_["filters"] = filters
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

    async def iter_describe_outbound_cross_cluster_search_connections(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        filters: Optional[
            "capo_elasticsearch_service.types.filter_list.FilterList"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.describe_outbound_cross_cluster_search_connections_response.DescribeOutboundCrossClusterSearchConnectionsResponse]":
        _token = next_token
        while True:
            _response = await self.describe_outbound_cross_cluster_search_connections(
                config_overrides=config_overrides,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_packages(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        filters: Optional[
            "capo_elasticsearch_service.types.describe_packages_filter_list.DescribePackagesFilterList"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.describe_packages_response.DescribePackagesResponse":
        """<p>Describes all packages available to Amazon ES. Includes options for filtering, limiting the number of results, and pagination.</p>

        Args:
            filters (list[capo_elasticsearch_service.types.describe_packages_filter.DescribePackagesFilter], optional): <p>Only returns packages that match the <code>DescribePackagesFilterList</code> values.</p>
            max_results (int, optional): <p>Limits results to a maximum number of packages.</p>
            next_token (str, optional): <p>Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_packages_request.DescribePackagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_packages_response.DescribePackagesResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_packages

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_packages.async_describe_packages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePackages")
        )
        input_: capo_elasticsearch_service.types.describe_packages_request.DescribePackagesRequest = {}
        if filters is not None:
            input_["filters"] = filters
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

    async def iter_describe_packages(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        filters: Optional[
            "capo_elasticsearch_service.types.describe_packages_filter_list.DescribePackagesFilterList"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.describe_packages_response.DescribePackagesResponse]":
        _token = next_token
        while True:
            _response = await self.describe_packages(
                config_overrides=config_overrides,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_reserved_elasticsearch_instance_offerings(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        reserved_elasticsearch_instance_offering_id: Optional[
            "capo_elasticsearch_service.types.guid.GUID"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.describe_reserved_elasticsearch_instance_offerings_response.DescribeReservedElasticsearchInstanceOfferingsResponse":
        """<p>Lists available reserved Elasticsearch instance offerings.</p>

        Args:
            reserved_elasticsearch_instance_offering_id (str, optional): <p>The offering identifier filter value. Use this parameter to show only the available offering that matches the specified reservation identifier.</p>
            max_results (int, optional): <p>Set this value to limit the number of results returned. If not specified, defaults to 100.</p>
            next_token (str, optional): <p>NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_reserved_elasticsearch_instance_offerings_request.DescribeReservedElasticsearchInstanceOfferingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_reserved_elasticsearch_instance_offerings_response.DescribeReservedElasticsearchInstanceOfferingsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_reserved_elasticsearch_instance_offerings

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_reserved_elasticsearch_instance_offerings.async_describe_reserved_elasticsearch_instance_offerings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeReservedElasticsearchInstanceOfferings"),
        )
        input_: capo_elasticsearch_service.types.describe_reserved_elasticsearch_instance_offerings_request.DescribeReservedElasticsearchInstanceOfferingsRequest = {}
        if reserved_elasticsearch_instance_offering_id is not None:
            input_["reserved_elasticsearch_instance_offering_id"] = (
                reserved_elasticsearch_instance_offering_id
            )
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

    async def iter_describe_reserved_elasticsearch_instance_offerings(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        reserved_elasticsearch_instance_offering_id: Optional[
            "capo_elasticsearch_service.types.guid.GUID"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.describe_reserved_elasticsearch_instance_offerings_response.DescribeReservedElasticsearchInstanceOfferingsResponse]":
        _token = next_token
        while True:
            _response = await self.describe_reserved_elasticsearch_instance_offerings(
                config_overrides=config_overrides,
                reserved_elasticsearch_instance_offering_id=reserved_elasticsearch_instance_offering_id,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_reserved_elasticsearch_instances(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        reserved_elasticsearch_instance_id: Optional[
            "capo_elasticsearch_service.types.guid.GUID"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.describe_reserved_elasticsearch_instances_response.DescribeReservedElasticsearchInstancesResponse":
        """<p>Returns information about reserved Elasticsearch instances for this account.</p>

        Args:
            reserved_elasticsearch_instance_id (str, optional): <p>The reserved instance identifier filter value. Use this parameter to show only the reservation that matches the specified reserved Elasticsearch instance ID.</p>
            max_results (int, optional): <p>Set this value to limit the number of results returned. If not specified, defaults to 100.</p>
            next_token (str, optional): <p>NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_reserved_elasticsearch_instances_request.DescribeReservedElasticsearchInstancesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_reserved_elasticsearch_instances_response.DescribeReservedElasticsearchInstancesResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_reserved_elasticsearch_instances

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_reserved_elasticsearch_instances.async_describe_reserved_elasticsearch_instances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeReservedElasticsearchInstances")
        )
        input_: capo_elasticsearch_service.types.describe_reserved_elasticsearch_instances_request.DescribeReservedElasticsearchInstancesRequest = {}
        if reserved_elasticsearch_instance_id is not None:
            input_["reserved_elasticsearch_instance_id"] = (
                reserved_elasticsearch_instance_id
            )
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

    async def iter_describe_reserved_elasticsearch_instances(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        reserved_elasticsearch_instance_id: Optional[
            "capo_elasticsearch_service.types.guid.GUID"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.describe_reserved_elasticsearch_instances_response.DescribeReservedElasticsearchInstancesResponse]":
        _token = next_token
        while True:
            _response = await self.describe_reserved_elasticsearch_instances(
                config_overrides=config_overrides,
                reserved_elasticsearch_instance_id=reserved_elasticsearch_instance_id,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_vpc_endpoints(
        self,
        *,
        vpc_endpoint_ids: "capo_elasticsearch_service.types.vpc_endpoint_id_list.VpcEndpointIdList",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.describe_vpc_endpoints_response.DescribeVpcEndpointsResponse":
        """<p>Describes one or more Amazon OpenSearch Service-managed VPC endpoints.</p>

        Args:
            vpc_endpoint_ids (list[str]): <p>The unique identifiers of the endpoints to get information about.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.describe_vpc_endpoints_request.DescribeVpcEndpointsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.describe_vpc_endpoints_response.DescribeVpcEndpointsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_vpc_endpoints

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.describe_vpc_endpoints.async_describe_vpc_endpoints(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeVpcEndpoints")
        )
        input_: capo_elasticsearch_service.types.describe_vpc_endpoints_request.DescribeVpcEndpointsRequest = {
            "vpc_endpoint_ids": vpc_endpoint_ids
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def dissociate_package(
        self,
        *,
        package_id: "capo_elasticsearch_service.types.package_id.PackageID",
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.dissociate_package_response.DissociatePackageResponse":
        """<p>Dissociates a package from the Amazon ES domain.</p>

        Args:
            package_id (str): <p>Internal ID of the package that you want to associate with a domain. Use <code>DescribePackages</code> to find this value.</p>
            domain_name (str): <p>Name of the domain that you want to associate the package with.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.conflict_exception.ConflictException: <p>An error occurred because the client attempts to remove a resource that is currently in use. Returns HTTP status code 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.dissociate_package_request.DissociatePackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.dissociate_package_response.DissociatePackageResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.dissociate_package

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.dissociate_package.async_dissociate_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DissociatePackage")
        )
        input_: capo_elasticsearch_service.types.dissociate_package_request.DissociatePackageRequest = {
            "package_id": package_id,
            "domain_name": domain_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_compatible_elasticsearch_versions(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        domain_name: Optional[
            "capo_elasticsearch_service.types.domain_name.DomainName"
        ] = None,
    ) -> "capo_elasticsearch_service.types.get_compatible_elasticsearch_versions_response.GetCompatibleElasticsearchVersionsResponse":
        """<p> Returns a list of upgrade compatible Elastisearch versions. You can optionally pass a <code> <a>DomainName</a> </code> to get all upgrade compatible Elasticsearch versions for that specific domain. </p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.get_compatible_elasticsearch_versions_request.GetCompatibleElasticsearchVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.get_compatible_elasticsearch_versions_response.GetCompatibleElasticsearchVersionsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.get_compatible_elasticsearch_versions

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.get_compatible_elasticsearch_versions.async_get_compatible_elasticsearch_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCompatibleElasticsearchVersions")
        )
        input_: capo_elasticsearch_service.types.get_compatible_elasticsearch_versions_request.GetCompatibleElasticsearchVersionsRequest = {}
        if domain_name is not None:
            input_["domain_name"] = domain_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_package_version_history(
        self,
        *,
        package_id: "capo_elasticsearch_service.types.package_id.PackageID",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.get_package_version_history_response.GetPackageVersionHistoryResponse":
        """<p>Returns a list of versions of the package, along with their creation time and commit message.</p>

        Args:
            package_id (str): <p>Returns an audit history of versions of the package.</p>
            max_results (int, optional): <p>Limits results to a maximum number of versions.</p>
            next_token (str, optional): <p>Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.get_package_version_history_request.GetPackageVersionHistoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.get_package_version_history_response.GetPackageVersionHistoryResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.get_package_version_history

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.get_package_version_history.async_get_package_version_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPackageVersionHistory")
        )
        input_: capo_elasticsearch_service.types.get_package_version_history_request.GetPackageVersionHistoryRequest = {
            "package_id": package_id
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

    async def iter_get_package_version_history(
        self,
        *,
        package_id: "capo_elasticsearch_service.types.package_id.PackageID",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.get_package_version_history_response.GetPackageVersionHistoryResponse]":
        _token = next_token
        while True:
            _response = await self.get_package_version_history(
                config_overrides=config_overrides,
                package_id=package_id,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_upgrade_history(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.get_upgrade_history_response.GetUpgradeHistoryResponse":
        """<p>Retrieves the complete history of the last 10 upgrades that were performed on the domain.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.get_upgrade_history_request.GetUpgradeHistoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.get_upgrade_history_response.GetUpgradeHistoryResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.get_upgrade_history

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.get_upgrade_history.async_get_upgrade_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetUpgradeHistory")
        )
        input_: capo_elasticsearch_service.types.get_upgrade_history_request.GetUpgradeHistoryRequest = {
            "domain_name": domain_name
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

    async def iter_get_upgrade_history(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.get_upgrade_history_response.GetUpgradeHistoryResponse]":
        _token = next_token
        while True:
            _response = await self.get_upgrade_history(
                config_overrides=config_overrides,
                domain_name=domain_name,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_upgrade_status(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.get_upgrade_status_response.GetUpgradeStatusResponse":
        """<p>Retrieves the latest status of the last upgrade or upgrade eligibility check that was performed on the domain.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.get_upgrade_status_request.GetUpgradeStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.get_upgrade_status_response.GetUpgradeStatusResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.get_upgrade_status

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.get_upgrade_status.async_get_upgrade_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetUpgradeStatus")
        )
        input_: capo_elasticsearch_service.types.get_upgrade_status_request.GetUpgradeStatusRequest = {
            "domain_name": domain_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_domain_names(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        engine_type: Optional[
            "capo_elasticsearch_service.types.engine_type.EngineType"
        ] = None,
    ) -> "capo_elasticsearch_service.types.list_domain_names_response.ListDomainNamesResponse":
        """<p>Returns the name of all Elasticsearch domains owned by the current user's account. </p>

        Args:
            engine_type (capo_elasticsearch_service.types.engine_type.EngineType, optional): <p> Optional parameter to filter the output by domain engine type. Acceptable values are 'Elasticsearch' and 'OpenSearch'. </p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_domain_names_request.ListDomainNamesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_domain_names_response.ListDomainNamesResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_domain_names

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_domain_names.async_list_domain_names(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDomainNames")
        )
        input_: capo_elasticsearch_service.types.list_domain_names_request.ListDomainNamesRequest = {}
        if engine_type is not None:
            input_["engine_type"] = engine_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_domains_for_package(
        self,
        *,
        package_id: "capo_elasticsearch_service.types.package_id.PackageID",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.list_domains_for_package_response.ListDomainsForPackageResponse":
        """<p>Lists all Amazon ES domains associated with the package.</p>

        Args:
            package_id (str): <p>The package for which to list domains.</p>
            max_results (int, optional): <p>Limits results to a maximum number of domains.</p>
            next_token (str, optional): <p>Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_domains_for_package_request.ListDomainsForPackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_domains_for_package_response.ListDomainsForPackageResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_domains_for_package

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_domains_for_package.async_list_domains_for_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDomainsForPackage")
        )
        input_: capo_elasticsearch_service.types.list_domains_for_package_request.ListDomainsForPackageRequest = {
            "package_id": package_id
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

    async def iter_list_domains_for_package(
        self,
        *,
        package_id: "capo_elasticsearch_service.types.package_id.PackageID",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.list_domains_for_package_response.ListDomainsForPackageResponse]":
        _token = next_token
        while True:
            _response = await self.list_domains_for_package(
                config_overrides=config_overrides,
                package_id=package_id,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_elasticsearch_instance_types(
        self,
        *,
        elasticsearch_version: "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        domain_name: Optional[
            "capo_elasticsearch_service.types.domain_name.DomainName"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.list_elasticsearch_instance_types_response.ListElasticsearchInstanceTypesResponse":
        """<p>List all Elasticsearch instance types that are supported for given ElasticsearchVersion</p>

        Args:
            elasticsearch_version (str): <p>Version of Elasticsearch for which list of supported elasticsearch instance types are needed. </p>
            domain_name (str, optional): <p>DomainName represents the name of the Domain that we are trying to modify. This should be present only if we are querying for list of available Elasticsearch instance types when modifying existing domain. </p>
            max_results (int, optional): <p> Set this value to limit the number of results returned. Value provided must be greater than 30 else it wont be honored. </p>
            next_token (str, optional): <p>NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination. </p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_elasticsearch_instance_types_request.ListElasticsearchInstanceTypesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_elasticsearch_instance_types_response.ListElasticsearchInstanceTypesResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_elasticsearch_instance_types

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_elasticsearch_instance_types.async_list_elasticsearch_instance_types(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListElasticsearchInstanceTypes")
        )
        input_: capo_elasticsearch_service.types.list_elasticsearch_instance_types_request.ListElasticsearchInstanceTypesRequest = {
            "elasticsearch_version": elasticsearch_version
        }
        if domain_name is not None:
            input_["domain_name"] = domain_name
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

    async def iter_list_elasticsearch_instance_types(
        self,
        *,
        elasticsearch_version: "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        domain_name: Optional[
            "capo_elasticsearch_service.types.domain_name.DomainName"
        ] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.list_elasticsearch_instance_types_response.ListElasticsearchInstanceTypesResponse]":
        _token = next_token
        while True:
            _response = await self.list_elasticsearch_instance_types(
                config_overrides=config_overrides,
                elasticsearch_version=elasticsearch_version,
                domain_name=domain_name,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_elasticsearch_versions(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.list_elasticsearch_versions_response.ListElasticsearchVersionsResponse":
        """<p>List all supported Elasticsearch versions</p>

        Args:
            max_results (int, optional): <p> Set this value to limit the number of results returned. Value provided must be greater than 10 else it wont be honored. </p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_elasticsearch_versions_request.ListElasticsearchVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_elasticsearch_versions_response.ListElasticsearchVersionsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_elasticsearch_versions

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_elasticsearch_versions.async_list_elasticsearch_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListElasticsearchVersions")
        )
        input_: capo_elasticsearch_service.types.list_elasticsearch_versions_request.ListElasticsearchVersionsRequest = {}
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

    async def iter_list_elasticsearch_versions(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.list_elasticsearch_versions_response.ListElasticsearchVersionsResponse]":
        _token = next_token
        while True:
            _response = await self.list_elasticsearch_versions(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_packages_for_domain(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.list_packages_for_domain_response.ListPackagesForDomainResponse":
        """<p>Lists all packages associated with the Amazon ES domain.</p>

        Args:
            domain_name (str): <p>The name of the domain for which you want to list associated packages.</p>
            max_results (int, optional): <p>Limits results to a maximum number of packages.</p>
            next_token (str, optional): <p>Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_packages_for_domain_request.ListPackagesForDomainRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_packages_for_domain_response.ListPackagesForDomainResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_packages_for_domain

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_packages_for_domain.async_list_packages_for_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPackagesForDomain")
        )
        input_: capo_elasticsearch_service.types.list_packages_for_domain_request.ListPackagesForDomainRequest = {
            "domain_name": domain_name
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

    async def iter_list_packages_for_domain(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        max_results: Optional[
            "capo_elasticsearch_service.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_elasticsearch_service.types.list_packages_for_domain_response.ListPackagesForDomainResponse]":
        _token = next_token
        while True:
            _response = await self.list_packages_for_domain(
                config_overrides=config_overrides,
                domain_name=domain_name,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags(
        self,
        *,
        arn: "capo_elasticsearch_service.types.arn.ARN",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.list_tags_response.ListTagsResponse":
        """<p>Returns all tags for the given Elasticsearch domain.</p>

        Args:
            arn (str): <p> Specify the <code>ARN</code> for the Elasticsearch domain to which the tags are attached that you want to view.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_tags_request.ListTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_tags_response.ListTagsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_tags

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_tags.async_list_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTags")
        )
        input_: capo_elasticsearch_service.types.list_tags_request.ListTagsRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_vpc_endpoint_access(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.list_vpc_endpoint_access_response.ListVpcEndpointAccessResponse":
        """<p>Retrieves information about each principal that is allowed to access a given Amazon OpenSearch Service domain through the use of an interface VPC endpoint.</p>

        Args:
            domain_name (str): <p>The name of the OpenSearch Service domain to retrieve access information for.</p>
            next_token (str, optional): <p>Provides an identifier to allow retrieval of paginated results.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_vpc_endpoint_access_request.ListVpcEndpointAccessRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_vpc_endpoint_access_response.ListVpcEndpointAccessResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_vpc_endpoint_access

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_vpc_endpoint_access.async_list_vpc_endpoint_access(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVpcEndpointAccess")
        )
        input_: capo_elasticsearch_service.types.list_vpc_endpoint_access_request.ListVpcEndpointAccessRequest = {
            "domain_name": domain_name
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

    async def list_vpc_endpoints(
        self,
        *,
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.list_vpc_endpoints_response.ListVpcEndpointsResponse":
        """<p>Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current account and Region.</p>

        Args:
            next_token (str, optional): <p>Identifier to allow retrieval of paginated results.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_vpc_endpoints_request.ListVpcEndpointsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_vpc_endpoints_response.ListVpcEndpointsResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_vpc_endpoints

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_vpc_endpoints.async_list_vpc_endpoints(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVpcEndpoints")
        )
        input_: capo_elasticsearch_service.types.list_vpc_endpoints_request.ListVpcEndpointsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_vpc_endpoints_for_domain(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        next_token: Optional[
            "capo_elasticsearch_service.types.next_token.NextToken"
        ] = None,
    ) -> "capo_elasticsearch_service.types.list_vpc_endpoints_for_domain_response.ListVpcEndpointsForDomainResponse":
        """<p>Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.</p>

        Args:
            domain_name (str): <p>Name of the ElasticSearch domain whose VPC endpoints are to be listed.</p>
            next_token (str, optional): <p>Provides an identifier to allow retrieval of paginated results.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.list_vpc_endpoints_for_domain_request.ListVpcEndpointsForDomainRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.list_vpc_endpoints_for_domain_response.ListVpcEndpointsForDomainResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_vpc_endpoints_for_domain

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.list_vpc_endpoints_for_domain.async_list_vpc_endpoints_for_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVpcEndpointsForDomain")
        )
        input_: capo_elasticsearch_service.types.list_vpc_endpoints_for_domain_request.ListVpcEndpointsForDomainRequest = {
            "domain_name": domain_name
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

    async def purchase_reserved_elasticsearch_instance_offering(
        self,
        *,
        reserved_elasticsearch_instance_offering_id: "capo_elasticsearch_service.types.guid.GUID",
        reservation_name: "capo_elasticsearch_service.types.reservation_token.ReservationToken",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        instance_count: Optional[
            "capo_elasticsearch_service.types.instance_count.InstanceCount"
        ] = None,
    ) -> "capo_elasticsearch_service.types.purchase_reserved_elasticsearch_instance_offering_response.PurchaseReservedElasticsearchInstanceOfferingResponse":
        """<p>Allows you to purchase reserved Elasticsearch instances.</p>

        Args:
            reserved_elasticsearch_instance_offering_id (str): <p>The ID of the reserved Elasticsearch instance offering to purchase.</p>
            reservation_name (str): <p>A customer-specified identifier to track this reservation.</p>
            instance_count (int, optional): <p>The number of Elasticsearch instances to reserve.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>An exception for creating a resource that already exists. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.purchase_reserved_elasticsearch_instance_offering_request.PurchaseReservedElasticsearchInstanceOfferingRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.purchase_reserved_elasticsearch_instance_offering_response.PurchaseReservedElasticsearchInstanceOfferingResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.purchase_reserved_elasticsearch_instance_offering

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.purchase_reserved_elasticsearch_instance_offering.async_purchase_reserved_elasticsearch_instance_offering(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PurchaseReservedElasticsearchInstanceOffering"),
        )
        input_: capo_elasticsearch_service.types.purchase_reserved_elasticsearch_instance_offering_request.PurchaseReservedElasticsearchInstanceOfferingRequest = {
            "reserved_elasticsearch_instance_offering_id": reserved_elasticsearch_instance_offering_id,
            "reservation_name": reservation_name,
        }
        if instance_count is not None:
            input_["instance_count"] = instance_count

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reject_inbound_cross_cluster_search_connection(
        self,
        *,
        cross_cluster_search_connection_id: "capo_elasticsearch_service.types.cross_cluster_search_connection_id.CrossClusterSearchConnectionId",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.reject_inbound_cross_cluster_search_connection_response.RejectInboundCrossClusterSearchConnectionResponse":
        """<p>Allows the destination domain owner to reject an inbound cross-cluster search connection request.</p>

        Args:
            cross_cluster_search_connection_id (str): <p>The id of the inbound connection that you want to reject.</p>

        Raises:
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.reject_inbound_cross_cluster_search_connection_request.RejectInboundCrossClusterSearchConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.reject_inbound_cross_cluster_search_connection_response.RejectInboundCrossClusterSearchConnectionResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.reject_inbound_cross_cluster_search_connection

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.reject_inbound_cross_cluster_search_connection.async_reject_inbound_cross_cluster_search_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("RejectInboundCrossClusterSearchConnection"),
        )
        input_: capo_elasticsearch_service.types.reject_inbound_cross_cluster_search_connection_request.RejectInboundCrossClusterSearchConnectionRequest = {
            "cross_cluster_search_connection_id": cross_cluster_search_connection_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_tags(
        self,
        *,
        arn: "capo_elasticsearch_service.types.arn.ARN",
        tag_keys: "capo_elasticsearch_service.types.string_list.StringList",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> None:
        """<p>Removes the specified set of tags from the specified Elasticsearch domain.</p>

        Args:
            arn (str): <p>Specifies the <code>ARN</code> for the Elasticsearch domain from which you want to delete the specified tags.</p>
            tag_keys (list[str]): <p>Specifies the <code>TagKey</code> list which you want to remove from the Elasticsearch domain.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.remove_tags_request.RemoveTagsRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.remove_tags

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.remove_tags.async_remove_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemoveTags")
        )
        input_: capo_elasticsearch_service.types.remove_tags_request.RemoveTagsRequest = {
            "arn": arn,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_vpc_endpoint_access(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        account: "capo_elasticsearch_service.types.aws_account.AWSAccount",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.revoke_vpc_endpoint_access_response.RevokeVpcEndpointAccessResponse":
        """<p>Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.</p>

        Args:
            domain_name (str): <p>The name of the OpenSearch Service domain.</p>
            account (str): <p>The account ID to revoke access from.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.revoke_vpc_endpoint_access_request.RevokeVpcEndpointAccessRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.revoke_vpc_endpoint_access_response.RevokeVpcEndpointAccessResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.revoke_vpc_endpoint_access

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.revoke_vpc_endpoint_access.async_revoke_vpc_endpoint_access(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeVpcEndpointAccess")
        )
        input_: capo_elasticsearch_service.types.revoke_vpc_endpoint_access_request.RevokeVpcEndpointAccessRequest = {
            "domain_name": domain_name,
            "account": account,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_elasticsearch_service_software_update(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.start_elasticsearch_service_software_update_response.StartElasticsearchServiceSoftwareUpdateResponse":
        """<p>Schedules a service software update for an Amazon ES domain.</p>

        Args:
            domain_name (str): <p>The name of the domain that you want to update to the latest service software.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.start_elasticsearch_service_software_update_request.StartElasticsearchServiceSoftwareUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.start_elasticsearch_service_software_update_response.StartElasticsearchServiceSoftwareUpdateResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.start_elasticsearch_service_software_update

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.start_elasticsearch_service_software_update.async_start_elasticsearch_service_software_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("StartElasticsearchServiceSoftwareUpdate"),
        )
        input_: capo_elasticsearch_service.types.start_elasticsearch_service_software_update_request.StartElasticsearchServiceSoftwareUpdateRequest = {
            "domain_name": domain_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_clone(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        traffic_split_options: Optional[
            "capo_elasticsearch_service.types.traffic_split_request_options.TrafficSplitRequestOptions"
        ] = None,
        cutover_options: Optional[
            "capo_elasticsearch_service.types.cutover_request_options.CutoverRequestOptions"
        ] = None,
        retention_options: Optional[
            "capo_elasticsearch_service.types.retention_options.RetentionOptions"
        ] = None,
    ) -> "capo_elasticsearch_service.types.update_clone_response.UpdateCloneResponse":
        """<p>Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change the retention period. Specify exactly one of <code>TrafficSplitOptions</code>, <code>CutoverOptions</code>, or <code>RetentionOptions</code> in each request.</p>

        Args:
            domain_name (str): <p>The name of the domain that has a cloned blue/green upgrade in progress.</p>
            traffic_split_options (capo_elasticsearch_service.types.traffic_split_request_options.TrafficSplitRequestOptions, optional): <p>Shifts a percentage of search traffic from the primary cluster to the cloned cluster.</p>
            cutover_options (capo_elasticsearch_service.types.cutover_request_options.CutoverRequestOptions, optional): <p>Cuts the domain over to the cloned cluster or back to the primary cluster.</p>
            retention_options (capo_elasticsearch_service.types.retention_options.RetentionOptions, optional): <p>Changes the retention period, or ends it after cutover completes.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.update_clone_request.UpdateCloneRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.update_clone_response.UpdateCloneResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.update_clone

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.update_clone.async_update_clone(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateClone")
        )
        input_: capo_elasticsearch_service.types.update_clone_request.UpdateCloneRequest = {
            "domain_name": domain_name
        }
        if traffic_split_options is not None:
            input_["traffic_split_options"] = traffic_split_options
        if cutover_options is not None:
            input_["cutover_options"] = cutover_options
        if retention_options is not None:
            input_["retention_options"] = retention_options

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_elasticsearch_domain_config(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        elasticsearch_cluster_config: Optional[
            "capo_elasticsearch_service.types.elasticsearch_cluster_config.ElasticsearchClusterConfig"
        ] = None,
        ebs_options: Optional[
            "capo_elasticsearch_service.types.ebs_options.EBSOptions"
        ] = None,
        snapshot_options: Optional[
            "capo_elasticsearch_service.types.snapshot_options.SnapshotOptions"
        ] = None,
        vpc_options: Optional[
            "capo_elasticsearch_service.types.vpc_options.VPCOptions"
        ] = None,
        cognito_options: Optional[
            "capo_elasticsearch_service.types.cognito_options.CognitoOptions"
        ] = None,
        advanced_options: Optional[
            "capo_elasticsearch_service.types.advanced_options.AdvancedOptions"
        ] = None,
        access_policies: Optional[
            "capo_elasticsearch_service.types.policy_document.PolicyDocument"
        ] = None,
        log_publishing_options: Optional[
            "capo_elasticsearch_service.types.log_publishing_options.LogPublishingOptions"
        ] = None,
        catalog_options: Optional[
            "capo_elasticsearch_service.types.catalog_options.CatalogOptions"
        ] = None,
        domain_endpoint_options: Optional[
            "capo_elasticsearch_service.types.domain_endpoint_options.DomainEndpointOptions"
        ] = None,
        advanced_security_options: Optional[
            "capo_elasticsearch_service.types.advanced_security_options_input.AdvancedSecurityOptionsInput"
        ] = None,
        node_to_node_encryption_options: Optional[
            "capo_elasticsearch_service.types.node_to_node_encryption_options.NodeToNodeEncryptionOptions"
        ] = None,
        encryption_at_rest_options: Optional[
            "capo_elasticsearch_service.types.encryption_at_rest_options.EncryptionAtRestOptions"
        ] = None,
        auto_tune_options: Optional[
            "capo_elasticsearch_service.types.auto_tune_options.AutoTuneOptions"
        ] = None,
        dry_run: Optional["capo_elasticsearch_service.types.dry_run.DryRun"] = None,
        deployment_strategy_options: Optional[
            "capo_elasticsearch_service.types.deployment_strategy_options.DeploymentStrategyOptions"
        ] = None,
        automated_snapshot_pause_options: Optional[
            "capo_elasticsearch_service.types.automated_snapshot_pause_request_options.AutomatedSnapshotPauseRequestOptions"
        ] = None,
        use_case: Optional[
            "capo_elasticsearch_service.types.domain_use_case.DomainUseCase"
        ] = None,
        engine_mode: Optional[
            "capo_elasticsearch_service.types.domain_engine_mode.DomainEngineMode"
        ] = None,
    ) -> "capo_elasticsearch_service.types.update_elasticsearch_domain_config_response.UpdateElasticsearchDomainConfigResponse":
        """<p>Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance type and the number of instances. </p>

        Args:
            domain_name (str): <p>The name of the Elasticsearch domain that you are updating. </p>
            elasticsearch_cluster_config (capo_elasticsearch_service.types.elasticsearch_cluster_config.ElasticsearchClusterConfig, optional): <p>The type and number of instances to instantiate for the domain cluster.</p>
            ebs_options (capo_elasticsearch_service.types.ebs_options.EBSOptions, optional): <p>Specify the type and size of the EBS volume that you want to use. </p>
            snapshot_options (capo_elasticsearch_service.types.snapshot_options.SnapshotOptions, optional): <p>Option to set the time, in UTC format, for the daily automated snapshot. Default value is <code>0</code> hours. </p>
            vpc_options (capo_elasticsearch_service.types.vpc_options.VPCOptions, optional): <p>Options to specify the subnets and security groups for VPC endpoint. For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html#es-creating-vpc" target="_blank">Creating a VPC</a> in <i>VPC Endpoints for Amazon Elasticsearch Service Domains</i></p>
            cognito_options (capo_elasticsearch_service.types.cognito_options.CognitoOptions, optional): <p>Options to specify the Cognito user and identity pools for Kibana authentication. For more information, see <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-cognito-auth.html" target="_blank">Amazon Cognito Authentication for Kibana</a>.</p>
            advanced_options (dict[str, str], optional): <p>Modifies the advanced option to allow references to indices in an HTTP request body. Must be <code>false</code> when configuring access to individual sub-resources. By default, the value is <code>true</code>. See <a href="http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-advanced-options" target="_blank">Configuration Advanced Options</a> for more information.</p>
            access_policies (str, optional): <p>IAM access policy as a JSON-formatted string.</p>
            log_publishing_options (dict[capo_elasticsearch_service.types.log_type.LogType, capo_elasticsearch_service.types.log_publishing_option.LogPublishingOption], optional): <p>Map of <code>LogType</code> and <code>LogPublishingOption</code>, each containing options to publish a given type of Elasticsearch log.</p>
            catalog_options (capo_elasticsearch_service.types.catalog_options.CatalogOptions, optional): <p>Options for publishing the domain's data to a data catalog, such as a service-managed Amazon S3 Tables catalog.</p>
            domain_endpoint_options (capo_elasticsearch_service.types.domain_endpoint_options.DomainEndpointOptions, optional): <p>Options to specify configuration that will be applied to the domain endpoint.</p>
            advanced_security_options (capo_elasticsearch_service.types.advanced_security_options_input.AdvancedSecurityOptionsInput, optional): <p>Specifies advanced security options.</p>
            node_to_node_encryption_options (capo_elasticsearch_service.types.node_to_node_encryption_options.NodeToNodeEncryptionOptions, optional): <p>Specifies the NodeToNodeEncryptionOptions.</p>
            encryption_at_rest_options (capo_elasticsearch_service.types.encryption_at_rest_options.EncryptionAtRestOptions, optional): <p>Specifies the Encryption At Rest Options.</p>
            auto_tune_options (capo_elasticsearch_service.types.auto_tune_options.AutoTuneOptions, optional): <p>Specifies Auto-Tune options.</p>
            dry_run (bool, optional): <p> This flag, when set to True, specifies whether the <code>UpdateElasticsearchDomain</code> request should return the results of validation checks without actually applying the change. This flag, when set to True, specifies the deployment mechanism through which the update shall be applied on the domain. This will not actually perform the Update. </p>
            deployment_strategy_options (capo_elasticsearch_service.types.deployment_strategy_options.DeploymentStrategyOptions, optional): <p>Specifies the deployment strategy options.</p>
            automated_snapshot_pause_options (capo_elasticsearch_service.types.automated_snapshot_pause_request_options.AutomatedSnapshotPauseRequestOptions, optional): <p>Specifies the automated snapshot pause options for the domain.</p> <important> <p>Suspending snapshots reduces data protection. You cannot restore your domain to points in time when snapshots are suspended. Use this feature only for short-term operational needs such as migrations or maintenance windows.</p> </important> <p>Maximum suspension duration: 3 days.</p>
            use_case (capo_elasticsearch_service.types.domain_use_case.DomainUseCase, optional): <p>The primary use case for the domain. For valid values, see <code>DomainUseCase</code>.</p>
            engine_mode (capo_elasticsearch_service.types.domain_engine_mode.DomainEngineMode, optional): <p>The engine mode for the domain. For valid values and requirements, see <code>DomainEngineMode</code>.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.invalid_type_exception.InvalidTypeException: <p>An exception for trying to create or access sub-resource that is either invalid or not supported. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.update_elasticsearch_domain_config_request.UpdateElasticsearchDomainConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.update_elasticsearch_domain_config_response.UpdateElasticsearchDomainConfigResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.update_elasticsearch_domain_config

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.update_elasticsearch_domain_config.async_update_elasticsearch_domain_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_elasticsearch_service.types.update_elasticsearch_domain_config_request.UpdateElasticsearchDomainConfigRequest",
        ) -> dict[str, Any]:
            import capo_elasticsearch_service.types.update_elasticsearch_domain_config_request

            return capo_elasticsearch_service.types.update_elasticsearch_domain_config_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateElasticsearchDomainConfig", redact_input=_redact_input
            ),
        )
        input_: capo_elasticsearch_service.types.update_elasticsearch_domain_config_request.UpdateElasticsearchDomainConfigRequest = {
            "domain_name": domain_name
        }
        if elasticsearch_cluster_config is not None:
            input_["elasticsearch_cluster_config"] = elasticsearch_cluster_config
        if ebs_options is not None:
            input_["ebs_options"] = ebs_options
        if snapshot_options is not None:
            input_["snapshot_options"] = snapshot_options
        if vpc_options is not None:
            input_["vpc_options"] = vpc_options
        if cognito_options is not None:
            input_["cognito_options"] = cognito_options
        if advanced_options is not None:
            input_["advanced_options"] = advanced_options
        if access_policies is not None:
            input_["access_policies"] = access_policies
        if log_publishing_options is not None:
            input_["log_publishing_options"] = log_publishing_options
        if catalog_options is not None:
            input_["catalog_options"] = catalog_options
        if domain_endpoint_options is not None:
            input_["domain_endpoint_options"] = domain_endpoint_options
        if advanced_security_options is not None:
            input_["advanced_security_options"] = advanced_security_options
        if node_to_node_encryption_options is not None:
            input_["node_to_node_encryption_options"] = node_to_node_encryption_options
        if encryption_at_rest_options is not None:
            input_["encryption_at_rest_options"] = encryption_at_rest_options
        if auto_tune_options is not None:
            input_["auto_tune_options"] = auto_tune_options
        if dry_run is not None:
            input_["dry_run"] = dry_run
        if deployment_strategy_options is not None:
            input_["deployment_strategy_options"] = deployment_strategy_options
        if automated_snapshot_pause_options is not None:
            input_["automated_snapshot_pause_options"] = (
                automated_snapshot_pause_options
            )
        if use_case is not None:
            input_["use_case"] = use_case
        if engine_mode is not None:
            input_["engine_mode"] = engine_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_package(
        self,
        *,
        package_id: "capo_elasticsearch_service.types.package_id.PackageID",
        package_source: "capo_elasticsearch_service.types.package_source.PackageSource",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        package_description: Optional[
            "capo_elasticsearch_service.types.package_description.PackageDescription"
        ] = None,
        commit_message: Optional[
            "capo_elasticsearch_service.types.commit_message.CommitMessage"
        ] = None,
    ) -> (
        "capo_elasticsearch_service.types.update_package_response.UpdatePackageResponse"
    ):
        """<p>Updates a package for use with Amazon ES domains.</p>

        Args:
            package_id (str): <p>Unique identifier for the package.</p>
            package_description (str, optional): <p>New description of the package.</p>
            commit_message (str, optional): <p>An info message for the new version which will be shown as part of <code>GetPackageVersionHistoryResponse</code>.</p>

        Raises:
            capo_elasticsearch_service.errors.access_denied_exception.AccessDeniedException: <p>An error occurred because user does not have permissions to access the resource. Returns HTTP status code 403.</p>
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.limit_exceeded_exception.LimitExceededException: <p>An exception for trying to create more than allowed resources or sub-resources. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.update_package_request.UpdatePackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.update_package_response.UpdatePackageResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.update_package

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.update_package.async_update_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePackage")
        )
        input_: capo_elasticsearch_service.types.update_package_request.UpdatePackageRequest = {
            "package_id": package_id,
            "package_source": package_source,
        }
        if package_description is not None:
            input_["package_description"] = package_description
        if commit_message is not None:
            input_["commit_message"] = commit_message

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_vpc_endpoint(
        self,
        *,
        vpc_endpoint_id: "capo_elasticsearch_service.types.vpc_endpoint_id.VpcEndpointId",
        vpc_options: "capo_elasticsearch_service.types.vpc_options.VPCOptions",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
    ) -> "capo_elasticsearch_service.types.update_vpc_endpoint_response.UpdateVpcEndpointResponse":
        """<p>Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.</p>

        Args:
            vpc_endpoint_id (str): <p>Unique identifier of the VPC endpoint to be updated.</p>
            vpc_options (capo_elasticsearch_service.types.vpc_options.VPCOptions): <p>The security groups and/or subnets to add, remove, or modify.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.conflict_exception.ConflictException: <p>An error occurred because the client attempts to remove a resource that is currently in use. Returns HTTP status code 409.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.update_vpc_endpoint_request.UpdateVpcEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.update_vpc_endpoint_response.UpdateVpcEndpointResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.update_vpc_endpoint

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.update_vpc_endpoint.async_update_vpc_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateVpcEndpoint")
        )
        input_: capo_elasticsearch_service.types.update_vpc_endpoint_request.UpdateVpcEndpointRequest = {
            "vpc_endpoint_id": vpc_endpoint_id,
            "vpc_options": vpc_options,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def upgrade_elasticsearch_domain(
        self,
        *,
        domain_name: "capo_elasticsearch_service.types.domain_name.DomainName",
        target_version: "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString",
        config_overrides: Optional[AsyncElasticsearchServiceClientConfig] = None,
        perform_check_only: Optional[
            "capo_elasticsearch_service.types.boolean.Boolean"
        ] = None,
        deployment_strategy_options: Optional[
            "capo_elasticsearch_service.types.deployment_strategy_override_options.DeploymentStrategyOverrideOptions"
        ] = None,
    ) -> "capo_elasticsearch_service.types.upgrade_elasticsearch_domain_response.UpgradeElasticsearchDomainResponse":
        """<p>Allows you to either upgrade your domain or perform an Upgrade eligibility check to a compatible Elasticsearch version.</p>

        Args:
            target_version (str): <p>The version of Elasticsearch that you intend to upgrade the domain to.</p>
            perform_check_only (bool, optional): <p> This flag, when set to True, indicates that an Upgrade Eligibility Check needs to be performed. This will not actually perform the Upgrade. </p>
            deployment_strategy_options (capo_elasticsearch_service.types.deployment_strategy_override_options.DeploymentStrategyOverrideOptions, optional): <p>Overrides the deployment strategy for this upgrade. To run a cloned blue/green upgrade, set <code>DeploymentStrategy</code> to <code>ClonedBlueGreen</code>.</p>

        Raises:
            capo_elasticsearch_service.errors.base_exception.BaseException: <p>An error occurred while processing the request.</p>
            capo_elasticsearch_service.errors.disabled_operation_exception.DisabledOperationException: <p>An error occured because the client wanted to access a not supported operation. Gives http status code of 409.</p>
            capo_elasticsearch_service.errors.internal_exception.InternalException: <p>The request processing has failed because of an unknown error, exception or failure (the failure is internal to the service) . Gives http status code of 500.</p>
            capo_elasticsearch_service.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>An exception for creating a resource that already exists. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.resource_not_found_exception.ResourceNotFoundException: <p>An exception for accessing or deleting a resource that does not exist. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.validation_exception.ValidationException: <p>An exception for missing / invalid input fields. Gives http status code of 400.</p>
            capo_elasticsearch_service.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elasticsearch_service.types.upgrade_elasticsearch_domain_request.UpgradeElasticsearchDomainRequest]",
        ) -> AsyncOperationResponse[
            "capo_elasticsearch_service.types.upgrade_elasticsearch_domain_response.UpgradeElasticsearchDomainResponse"
        ]:
            import capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.upgrade_elasticsearch_domain

            (
                output,
                http_response,
            ) = await capo_elasticsearch_service._operations.amazon_elasticsearch_service2015.upgrade_elasticsearch_domain.async_upgrade_elasticsearch_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpgradeElasticsearchDomain")
        )
        input_: capo_elasticsearch_service.types.upgrade_elasticsearch_domain_request.UpgradeElasticsearchDomainRequest = {
            "domain_name": domain_name,
            "target_version": target_version,
        }
        if perform_check_only is not None:
            input_["perform_check_only"] = perform_check_only
        if deployment_strategy_options is not None:
            input_["deployment_strategy_options"] = deployment_strategy_options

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
