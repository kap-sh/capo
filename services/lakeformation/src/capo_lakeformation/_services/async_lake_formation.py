"""Generated from Smithy shape ``com.amazonaws.lakeformation#AWSLakeFormation``."""

import warnings
from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_lakeformation._auth._signers
import capo_lakeformation._auth._sigv4
from capo_lakeformation._auth._identity import Credentials
from capo_lakeformation._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_lakeformation._auth._zapros_handler import AuthMiddleware
from capo_lakeformation._pagination import resolve_path as _resolve_path
from capo_lakeformation._services._aws_config import aaws_config
from capo_lakeformation._services._pipeline import (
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
    import capo_lakeformation.types.account_id_string
    import capo_lakeformation.types.add_lf_tags_to_resource_request
    import capo_lakeformation.types.add_lf_tags_to_resource_response
    import capo_lakeformation.types.analyze_access_group_list
    import capo_lakeformation.types.analyze_access_request
    import capo_lakeformation.types.analyze_access_response
    import capo_lakeformation.types.application_status
    import capo_lakeformation.types.assume_decorated_role_with_saml_request
    import capo_lakeformation.types.assume_decorated_role_with_saml_response
    import capo_lakeformation.types.attach_rls_policy_request
    import capo_lakeformation.types.attach_rls_policy_response
    import capo_lakeformation.types.audit_context
    import capo_lakeformation.types.batch_grant_permissions_request
    import capo_lakeformation.types.batch_grant_permissions_response
    import capo_lakeformation.types.batch_permissions_request_entry_list
    import capo_lakeformation.types.batch_revoke_permissions_request
    import capo_lakeformation.types.batch_revoke_permissions_response
    import capo_lakeformation.types.boolean
    import capo_lakeformation.types.boolean_nullable
    import capo_lakeformation.types.cancel_transaction_request
    import capo_lakeformation.types.cancel_transaction_response
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.column_list
    import capo_lakeformation.types.commit_transaction_request
    import capo_lakeformation.types.commit_transaction_response
    import capo_lakeformation.types.condition
    import capo_lakeformation.types.context_attributes_list
    import capo_lakeformation.types.create_data_cells_filter_request
    import capo_lakeformation.types.create_data_cells_filter_response
    import capo_lakeformation.types.create_lake_formation_identity_center_configuration_request
    import capo_lakeformation.types.create_lake_formation_identity_center_configuration_response
    import capo_lakeformation.types.create_lake_formation_opt_in_request
    import capo_lakeformation.types.create_lake_formation_opt_in_response
    import capo_lakeformation.types.create_lf_tag_expression_request
    import capo_lakeformation.types.create_lf_tag_expression_response
    import capo_lakeformation.types.create_lf_tag_request
    import capo_lakeformation.types.create_lf_tag_response
    import capo_lakeformation.types.create_rls_policy_request
    import capo_lakeformation.types.create_rls_policy_response
    import capo_lakeformation.types.credential_timeout_duration_second_integer
    import capo_lakeformation.types.credentials_scope
    import capo_lakeformation.types.data_cells_filter
    import capo_lakeformation.types.data_lake_principal
    import capo_lakeformation.types.data_lake_principal_list
    import capo_lakeformation.types.data_lake_resource_type
    import capo_lakeformation.types.data_lake_settings
    import capo_lakeformation.types.delete_data_cells_filter_request
    import capo_lakeformation.types.delete_data_cells_filter_response
    import capo_lakeformation.types.delete_lake_formation_identity_center_configuration_request
    import capo_lakeformation.types.delete_lake_formation_identity_center_configuration_response
    import capo_lakeformation.types.delete_lake_formation_opt_in_request
    import capo_lakeformation.types.delete_lake_formation_opt_in_response
    import capo_lakeformation.types.delete_lf_tag_expression_request
    import capo_lakeformation.types.delete_lf_tag_expression_response
    import capo_lakeformation.types.delete_lf_tag_request
    import capo_lakeformation.types.delete_lf_tag_response
    import capo_lakeformation.types.delete_objects_on_cancel_request
    import capo_lakeformation.types.delete_objects_on_cancel_response
    import capo_lakeformation.types.delete_rls_policy_request
    import capo_lakeformation.types.delete_rls_policy_response
    import capo_lakeformation.types.deregister_resource_request
    import capo_lakeformation.types.deregister_resource_response
    import capo_lakeformation.types.describe_lake_formation_identity_center_configuration_request
    import capo_lakeformation.types.describe_lake_formation_identity_center_configuration_response
    import capo_lakeformation.types.describe_resource_request
    import capo_lakeformation.types.describe_resource_response
    import capo_lakeformation.types.describe_transaction_request
    import capo_lakeformation.types.describe_transaction_response
    import capo_lakeformation.types.description_string
    import capo_lakeformation.types.detach_rls_policy_request
    import capo_lakeformation.types.detach_rls_policy_response
    import capo_lakeformation.types.expression
    import capo_lakeformation.types.extend_transaction_request
    import capo_lakeformation.types.extend_transaction_response
    import capo_lakeformation.types.external_filtering_configuration
    import capo_lakeformation.types.filter_condition_list
    import capo_lakeformation.types.get_data_cells_filter_request
    import capo_lakeformation.types.get_data_cells_filter_response
    import capo_lakeformation.types.get_data_lake_principal_request
    import capo_lakeformation.types.get_data_lake_principal_response
    import capo_lakeformation.types.get_data_lake_settings_request
    import capo_lakeformation.types.get_data_lake_settings_response
    import capo_lakeformation.types.get_effective_permissions_for_path_request
    import capo_lakeformation.types.get_effective_permissions_for_path_response
    import capo_lakeformation.types.get_glue_function_session_context_request
    import capo_lakeformation.types.get_glue_function_session_context_response
    import capo_lakeformation.types.get_lf_tag_expression_request
    import capo_lakeformation.types.get_lf_tag_expression_response
    import capo_lakeformation.types.get_lf_tag_request
    import capo_lakeformation.types.get_lf_tag_response
    import capo_lakeformation.types.get_query_state_request
    import capo_lakeformation.types.get_query_state_request_query_id_string
    import capo_lakeformation.types.get_query_state_response
    import capo_lakeformation.types.get_query_statistics_request
    import capo_lakeformation.types.get_query_statistics_request_query_id_string
    import capo_lakeformation.types.get_query_statistics_response
    import capo_lakeformation.types.get_resource_lf_tags_request
    import capo_lakeformation.types.get_resource_lf_tags_response
    import capo_lakeformation.types.get_rls_policy_request
    import capo_lakeformation.types.get_rls_policy_response
    import capo_lakeformation.types.get_table_objects_request
    import capo_lakeformation.types.get_table_objects_response
    import capo_lakeformation.types.get_temporary_data_location_credentials_request
    import capo_lakeformation.types.get_temporary_data_location_credentials_response
    import capo_lakeformation.types.get_temporary_glue_function_credentials_request
    import capo_lakeformation.types.get_temporary_glue_function_credentials_response
    import capo_lakeformation.types.get_temporary_glue_partition_credentials_request
    import capo_lakeformation.types.get_temporary_glue_partition_credentials_response
    import capo_lakeformation.types.get_temporary_glue_table_credentials_request
    import capo_lakeformation.types.get_temporary_glue_table_credentials_response
    import capo_lakeformation.types.get_work_unit_results_request
    import capo_lakeformation.types.get_work_unit_results_request_query_id_string
    import capo_lakeformation.types.get_work_unit_results_request_work_unit_id_long
    import capo_lakeformation.types.get_work_unit_results_response
    import capo_lakeformation.types.get_work_units_request
    import capo_lakeformation.types.get_work_units_request_query_id_string
    import capo_lakeformation.types.get_work_units_response
    import capo_lakeformation.types.grant_permissions_request
    import capo_lakeformation.types.grant_permissions_response
    import capo_lakeformation.types.iam_role_arn
    import capo_lakeformation.types.iamsaml_provider_arn
    import capo_lakeformation.types.identity_center_instance_arn
    import capo_lakeformation.types.lf_tag_expression
    import capo_lakeformation.types.lf_tag_key
    import capo_lakeformation.types.lf_tag_pair
    import capo_lakeformation.types.lf_tags_list
    import capo_lakeformation.types.list_data_cells_filter_request
    import capo_lakeformation.types.list_data_cells_filter_response
    import capo_lakeformation.types.list_lake_formation_opt_ins_request
    import capo_lakeformation.types.list_lake_formation_opt_ins_response
    import capo_lakeformation.types.list_lf_tag_expressions_request
    import capo_lakeformation.types.list_lf_tag_expressions_response
    import capo_lakeformation.types.list_lf_tags_request
    import capo_lakeformation.types.list_lf_tags_response
    import capo_lakeformation.types.list_permissions_request
    import capo_lakeformation.types.list_permissions_response
    import capo_lakeformation.types.list_resources_request
    import capo_lakeformation.types.list_resources_response
    import capo_lakeformation.types.list_rls_policies_request
    import capo_lakeformation.types.list_rls_policies_response
    import capo_lakeformation.types.list_rls_policy_attachments_request
    import capo_lakeformation.types.list_rls_policy_attachments_response
    import capo_lakeformation.types.list_table_storage_optimizers_request
    import capo_lakeformation.types.list_table_storage_optimizers_response
    import capo_lakeformation.types.list_transactions_request
    import capo_lakeformation.types.list_transactions_response
    import capo_lakeformation.types.name_string
    import capo_lakeformation.types.nullable_boolean
    import capo_lakeformation.types.optimizer_type
    import capo_lakeformation.types.page_size
    import capo_lakeformation.types.partition_value_list
    import capo_lakeformation.types.path_string
    import capo_lakeformation.types.path_string_list
    import capo_lakeformation.types.permission_list
    import capo_lakeformation.types.permission_type_list
    import capo_lakeformation.types.predicate_string
    import capo_lakeformation.types.put_data_lake_settings_request
    import capo_lakeformation.types.put_data_lake_settings_response
    import capo_lakeformation.types.query_planning_context
    import capo_lakeformation.types.query_session_context
    import capo_lakeformation.types.register_resource_request
    import capo_lakeformation.types.register_resource_response
    import capo_lakeformation.types.remove_lf_tags_from_resource_request
    import capo_lakeformation.types.remove_lf_tags_from_resource_response
    import capo_lakeformation.types.resource
    import capo_lakeformation.types.resource_arn_list
    import capo_lakeformation.types.resource_arn_string
    import capo_lakeformation.types.resource_share_type
    import capo_lakeformation.types.revoke_permissions_request
    import capo_lakeformation.types.revoke_permissions_response
    import capo_lakeformation.types.rls_policy
    import capo_lakeformation.types.rls_policy_attachment
    import capo_lakeformation.types.saml_assertion_string
    import capo_lakeformation.types.search_databases_by_lf_tags_request
    import capo_lakeformation.types.search_databases_by_lf_tags_response
    import capo_lakeformation.types.search_page_size
    import capo_lakeformation.types.search_tables_by_lf_tags_request
    import capo_lakeformation.types.search_tables_by_lf_tags_response
    import capo_lakeformation.types.service_integration_list
    import capo_lakeformation.types.session_duration_second_integer
    import capo_lakeformation.types.start_query_planning_request
    import capo_lakeformation.types.start_query_planning_response
    import capo_lakeformation.types.start_transaction_request
    import capo_lakeformation.types.start_transaction_response
    import capo_lakeformation.types.storage_optimizer_config_map
    import capo_lakeformation.types.synthetic_get_work_unit_results_request_work_unit_token_string
    import capo_lakeformation.types.synthetic_start_query_planning_request_query_string
    import capo_lakeformation.types.table_resource
    import capo_lakeformation.types.tag_value_list
    import capo_lakeformation.types.tagged_database
    import capo_lakeformation.types.tagged_table
    import capo_lakeformation.types.timestamp
    import capo_lakeformation.types.token
    import capo_lakeformation.types.token_string
    import capo_lakeformation.types.transaction_id_string
    import capo_lakeformation.types.transaction_status_filter
    import capo_lakeformation.types.transaction_type
    import capo_lakeformation.types.true_false_string
    import capo_lakeformation.types.update_data_cells_filter_request
    import capo_lakeformation.types.update_data_cells_filter_response
    import capo_lakeformation.types.update_lake_formation_identity_center_configuration_request
    import capo_lakeformation.types.update_lake_formation_identity_center_configuration_response
    import capo_lakeformation.types.update_lf_tag_expression_request
    import capo_lakeformation.types.update_lf_tag_expression_response
    import capo_lakeformation.types.update_lf_tag_request
    import capo_lakeformation.types.update_lf_tag_response
    import capo_lakeformation.types.update_resource_request
    import capo_lakeformation.types.update_resource_response
    import capo_lakeformation.types.update_rls_policy_request
    import capo_lakeformation.types.update_rls_policy_response
    import capo_lakeformation.types.update_table_objects_request
    import capo_lakeformation.types.update_table_objects_response
    import capo_lakeformation.types.update_table_storage_optimizer_request
    import capo_lakeformation.types.update_table_storage_optimizer_response
    import capo_lakeformation.types.virtual_object_list
    import capo_lakeformation.types.work_unit_range
    import capo_lakeformation.types.write_operation_list


class AsyncLakeFormationClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncLakeFormationClient:
    """A client for the ``LakeFormation`` service.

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
        self._config = AsyncLakeFormationClientConfig(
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
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncLakeFormationClientConfig = config_overrides or {}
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

    async def add_lf_tags_to_resource(
        self,
        *,
        resource: "capo_lakeformation.types.resource.Resource",
        lf_tags: "capo_lakeformation.types.lf_tags_list.LFTagsList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.add_lf_tags_to_resource_response.AddLFTagsToResourceResponse":
        """<p>Attaches one or more LF-tags to an existing resource.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            resource (capo_lakeformation.types.resource.Resource): <p>The database, table, or column resource to which to attach an LF-tag.</p>
            lf_tags (list[capo_lakeformation.types.lf_tag_pair.LFTagPair]): <p>The LF-tags to attach to the resource.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.add_lf_tags_to_resource_request.AddLFTagsToResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.add_lf_tags_to_resource_response.AddLFTagsToResourceResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.add_lf_tags_to_resource

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.add_lf_tags_to_resource.async_add_lf_tags_to_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddLFTagsToResource")
        )
        input_: capo_lakeformation.types.add_lf_tags_to_resource_request.AddLFTagsToResourceRequest = {
            "resource": resource,
            "lf_tags": lf_tags,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def analyze_access(
        self,
        *,
        principal: "capo_lakeformation.types.data_lake_principal.DataLakePrincipal",
        resource: "capo_lakeformation.types.resource.Resource",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        groups: Optional[
            "capo_lakeformation.types.analyze_access_group_list.AnalyzeAccessGroupList"
        ] = None,
        context_attributes: Optional[
            "capo_lakeformation.types.context_attributes_list.ContextAttributesList"
        ] = None,
    ) -> "capo_lakeformation.types.analyze_access_response.AnalyzeAccessResponse":
        """<p>Returns the effective access of a principal on a resource, and the Lake Formation permissions and row-level security policies that contributed to it.</p>

        Args:
            principal (capo_lakeformation.types.data_lake_principal.DataLakePrincipal): <p>The principal whose access to analyze.</p>
            groups (list[str], optional): <p>For an IAM Identity Center principal, the Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that its session uses. Only one role is supported.</p>
            context_attributes (list[capo_lakeformation.types.context_attribute.ContextAttribute], optional): <p>Attributes that override the principal's attributes for the analysis. You can specify up to 50 attributes. If you don't specify any, the analysis uses the principal's existing attributes.</p>
            resource (capo_lakeformation.types.resource.Resource): <p>The resource on which to analyze access.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.federation_source_exception.FederationSourceException: <p>A generic exception encapsulating exceptions from the federation source that are not actionable by query engines.</p>
            capo_lakeformation.errors.federation_source_retryable_exception.FederationSourceRetryableException: <p>The federation source failed. This failure might be temporary. Retry the request.</p>
            capo_lakeformation.errors.glue_encryption_exception.GlueEncryptionException: <p>An encryption operation failed.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.analyze_access_request.AnalyzeAccessRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.analyze_access_response.AnalyzeAccessResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.analyze_access

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.analyze_access.async_analyze_access(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AnalyzeAccess")
        )
        input_: capo_lakeformation.types.analyze_access_request.AnalyzeAccessRequest = {
            "principal": principal,
            "resource": resource,
        }
        if groups is not None:
            input_["groups"] = groups
        if context_attributes is not None:
            input_["context_attributes"] = context_attributes

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def assume_decorated_role_with_saml(
        self,
        *,
        saml_assertion: "capo_lakeformation.types.saml_assertion_string.SAMLAssertionString",
        role_arn: "capo_lakeformation.types.iam_role_arn.IAMRoleArn",
        principal_arn: "capo_lakeformation.types.iamsaml_provider_arn.IAMSAMLProviderArn",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        duration_seconds: Optional[
            "capo_lakeformation.types.credential_timeout_duration_second_integer.CredentialTimeoutDurationSecondInteger"
        ] = None,
    ) -> "capo_lakeformation.types.assume_decorated_role_with_saml_response.AssumeDecoratedRoleWithSAMLResponse":
        """<p>Allows a caller to assume an IAM role decorated as the SAML user specified in the SAML assertion included in the request. This decoration allows Lake Formation to enforce access policies against the SAML users and groups. This API operation requires SAML federation setup in the caller’s account as it can only be called with valid SAML assertions. Lake Formation does not scope down the permission of the assumed role. All permissions attached to the role via the SAML federation setup will be included in the role session. </p> <p> This decorated role is expected to access data in Amazon S3 by getting temporary access from Lake Formation which is authorized via the virtual API <code>GetDataAccess</code>. Therefore, all SAML roles that can be assumed via <code>AssumeDecoratedRoleWithSAML</code> must at a minimum include <code>lakeformation:GetDataAccess</code> in their role policies. A typical IAM policy attached to such a role would include the following actions: </p> <ul> <li> <p>glue:*Database*</p> </li> <li> <p>glue:*Table*</p> </li> <li> <p>glue:*Partition*</p> </li> <li> <p>glue:*UserDefinedFunction*</p> </li> <li> <p>lakeformation:GetDataAccess</p> </li> </ul>

        Args:
            saml_assertion (str): <p>A SAML assertion consisting of an assertion statement for the user who needs temporary credentials. This must match the SAML assertion that was issued to IAM. This must be Base64 encoded.</p>
            role_arn (str): <p>The role that represents an IAM principal whose scope down policy allows it to call credential vending APIs such as <code>GetTemporaryTableCredentials</code>. The caller must also have iam:PassRole permission on this role. </p>
            principal_arn (str): <p>The Amazon Resource Name (ARN) of the SAML provider in IAM that describes the IdP.</p>
            duration_seconds (int, optional): <p>The time period, between 900 and 43,200 seconds, for the timeout of the temporary credentials.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.assume_decorated_role_with_saml_request.AssumeDecoratedRoleWithSAMLRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.assume_decorated_role_with_saml_response.AssumeDecoratedRoleWithSAMLResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.assume_decorated_role_with_saml

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.assume_decorated_role_with_saml.async_assume_decorated_role_with_saml(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssumeDecoratedRoleWithSAML")
        )
        input_: capo_lakeformation.types.assume_decorated_role_with_saml_request.AssumeDecoratedRoleWithSAMLRequest = {
            "saml_assertion": saml_assertion,
            "role_arn": role_arn,
            "principal_arn": principal_arn,
        }
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def attach_rls_policy(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        resource: "capo_lakeformation.types.resource.Resource",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        principal: Optional[
            "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
        ] = None,
        condition: Optional["capo_lakeformation.types.condition.Condition"] = None,
        set_default: Optional[
            "capo_lakeformation.types.nullable_boolean.NullableBoolean"
        ] = None,
    ) -> "capo_lakeformation.types.attach_rls_policy_response.AttachRLSPolicyResponse":
        """<p>Attaches a row-level security policy to a resource for a principal. When the principal queries the resource, Lake Formation applies the policy's filter expression so that only the permitted rows are returned.</p>

        Args:
            name (str): <p>The name of the row-level security policy to attach.</p>
            resource (capo_lakeformation.types.resource.Resource): <p>The resource to which the row-level security policy is attached.</p>
            principal (capo_lakeformation.types.data_lake_principal.DataLakePrincipal, optional): <p>The principal to which the row-level security policy applies.</p>
            condition (capo_lakeformation.types.condition.Condition, optional): <p>A Lake Formation condition, which applies to the row-level security policy attachment and contains an expression.</p>
            set_default (bool, optional): <p>Indicates whether this policy becomes the default row-level security policy for the resource. The default policy applies to all principals by default.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.already_exists_exception.AlreadyExistsException: <p>A resource to be created or added already exists.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.attach_rls_policy_request.AttachRLSPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.attach_rls_policy_response.AttachRLSPolicyResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.attach_rls_policy

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.attach_rls_policy.async_attach_rls_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AttachRLSPolicy")
        )
        input_: capo_lakeformation.types.attach_rls_policy_request.AttachRLSPolicyRequest = {
            "name": name,
            "resource": resource,
        }
        if principal is not None:
            input_["principal"] = principal
        if condition is not None:
            input_["condition"] = condition
        if set_default is not None:
            input_["set_default"] = set_default

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_grant_permissions(
        self,
        *,
        entries: "capo_lakeformation.types.batch_permissions_request_entry_list.BatchPermissionsRequestEntryList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.batch_grant_permissions_response.BatchGrantPermissionsResponse":
        """<p>Batch operation to grant permissions to the principal.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            entries (list[capo_lakeformation.types.batch_permissions_request_entry.BatchPermissionsRequestEntry]): <p>A list of up to 20 entries for resource permissions to be granted by batch operation to the principal.</p>

        Raises:
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.batch_grant_permissions_request.BatchGrantPermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.batch_grant_permissions_response.BatchGrantPermissionsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.batch_grant_permissions

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.batch_grant_permissions.async_batch_grant_permissions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGrantPermissions")
        )
        input_: capo_lakeformation.types.batch_grant_permissions_request.BatchGrantPermissionsRequest = {
            "entries": entries
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_revoke_permissions(
        self,
        *,
        entries: "capo_lakeformation.types.batch_permissions_request_entry_list.BatchPermissionsRequestEntryList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.batch_revoke_permissions_response.BatchRevokePermissionsResponse":
        """<p>Batch operation to revoke permissions from the principal.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            entries (list[capo_lakeformation.types.batch_permissions_request_entry.BatchPermissionsRequestEntry]): <p>A list of up to 20 entries for resource permissions to be revoked by batch operation to the principal.</p>

        Raises:
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.batch_revoke_permissions_request.BatchRevokePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.batch_revoke_permissions_response.BatchRevokePermissionsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.batch_revoke_permissions

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.batch_revoke_permissions.async_batch_revoke_permissions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchRevokePermissions")
        )
        input_: capo_lakeformation.types.batch_revoke_permissions_request.BatchRevokePermissionsRequest = {
            "entries": entries
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_transaction(
        self,
        *,
        transaction_id: "capo_lakeformation.types.transaction_id_string.TransactionIdString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> (
        "capo_lakeformation.types.cancel_transaction_response.CancelTransactionResponse"
    ):
        """<p>Attempts to cancel the specified transaction. Returns an exception if the transaction was previously committed.</p>

        Args:
            transaction_id (str): <p>The transaction to cancel.</p>

        Raises:
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.transaction_commit_in_progress_exception.TransactionCommitInProgressException: <p>Contains details about an error related to a transaction commit that was in progress.</p>
            capo_lakeformation.errors.transaction_committed_exception.TransactionCommittedException: <p>Contains details about an error where the specified transaction has already been committed and cannot be used for <code>UpdateTableObjects</code>.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.cancel_transaction_request.CancelTransactionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.cancel_transaction_response.CancelTransactionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.cancel_transaction

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.cancel_transaction.async_cancel_transaction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelTransaction")
        )
        input_: capo_lakeformation.types.cancel_transaction_request.CancelTransactionRequest = {
            "transaction_id": transaction_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def commit_transaction(
        self,
        *,
        transaction_id: "capo_lakeformation.types.transaction_id_string.TransactionIdString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> (
        "capo_lakeformation.types.commit_transaction_response.CommitTransactionResponse"
    ):
        """<p>Attempts to commit the specified transaction. Returns an exception if the transaction was previously aborted. This API action is idempotent if called multiple times for the same transaction.</p>

        Args:
            transaction_id (str): <p>The transaction to commit.</p>

        Raises:
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.transaction_canceled_exception.TransactionCanceledException: <p>Contains details about an error related to a transaction that was cancelled.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.commit_transaction_request.CommitTransactionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.commit_transaction_response.CommitTransactionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.commit_transaction

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.commit_transaction.async_commit_transaction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CommitTransaction")
        )
        input_: capo_lakeformation.types.commit_transaction_request.CommitTransactionRequest = {
            "transaction_id": transaction_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_data_cells_filter(
        self,
        *,
        table_data: "capo_lakeformation.types.data_cells_filter.DataCellsFilter",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.create_data_cells_filter_response.CreateDataCellsFilterResponse":
        """<p>Creates a data cell filter to allow one to grant access to certain columns on certain rows.</p>

        Args:
            table_data (capo_lakeformation.types.data_cells_filter.DataCellsFilter): <p>A <code>DataCellsFilter</code> structure containing information about the data cells filter.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.already_exists_exception.AlreadyExistsException: <p>A resource to be created or added already exists.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.create_data_cells_filter_request.CreateDataCellsFilterRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.create_data_cells_filter_response.CreateDataCellsFilterResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.create_data_cells_filter

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.create_data_cells_filter.async_create_data_cells_filter(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDataCellsFilter")
        )
        input_: capo_lakeformation.types.create_data_cells_filter_request.CreateDataCellsFilterRequest = {
            "table_data": table_data
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_lake_formation_identity_center_configuration(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        instance_arn: Optional[
            "capo_lakeformation.types.identity_center_instance_arn.IdentityCenterInstanceArn"
        ] = None,
        external_filtering: Optional[
            "capo_lakeformation.types.external_filtering_configuration.ExternalFilteringConfiguration"
        ] = None,
        share_recipients: Optional[
            "capo_lakeformation.types.data_lake_principal_list.DataLakePrincipalList"
        ] = None,
        service_integrations: Optional[
            "capo_lakeformation.types.service_integration_list.ServiceIntegrationList"
        ] = None,
    ) -> "capo_lakeformation.types.create_lake_formation_identity_center_configuration_response.CreateLakeFormationIdentityCenterConfigurationResponse":
        """<p>Creates an IAM Identity Center connection with Lake Formation to allow IAM Identity Center users and groups to access Data Catalog resources.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, view definitions, and other control information to manage your Lake Formation environment.</p>
            instance_arn (str, optional): <p>The ARN of the IAM Identity Center instance for which the operation will be executed. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference.</p>
            external_filtering (capo_lakeformation.types.external_filtering_configuration.ExternalFilteringConfiguration, optional): <p>A list of the account IDs of Amazon Web Services accounts of third-party applications that are allowed to access data managed by Lake Formation.</p>
            share_recipients (list[capo_lakeformation.types.data_lake_principal.DataLakePrincipal], optional): <p>A list of Amazon Web Services account IDs and/or Amazon Web Services organization/organizational unit ARNs that are allowed to access data managed by Lake Formation. </p> <p>If the <code>ShareRecipients</code> list includes valid values, a resource share is created with the principals you want to have access to the resources.</p> <p>If the <code>ShareRecipients</code> value is null or the list is empty, no resource share is created.</p>
            service_integrations (list[capo_lakeformation.types.service_integration_union.ServiceIntegrationUnion], optional): <p>A list of service integrations for enabling trusted identity propagation with external services such as Redshift.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.already_exists_exception.AlreadyExistsException: <p>A resource to be created or added already exists.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.create_lake_formation_identity_center_configuration_request.CreateLakeFormationIdentityCenterConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.create_lake_formation_identity_center_configuration_response.CreateLakeFormationIdentityCenterConfigurationResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.create_lake_formation_identity_center_configuration

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.create_lake_formation_identity_center_configuration.async_create_lake_formation_identity_center_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateLakeFormationIdentityCenterConfiguration"),
        )
        input_: capo_lakeformation.types.create_lake_formation_identity_center_configuration_request.CreateLakeFormationIdentityCenterConfigurationRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if instance_arn is not None:
            input_["instance_arn"] = instance_arn
        if external_filtering is not None:
            input_["external_filtering"] = external_filtering
        if share_recipients is not None:
            input_["share_recipients"] = share_recipients
        if service_integrations is not None:
            input_["service_integrations"] = service_integrations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_lake_formation_opt_in(
        self,
        *,
        principal: "capo_lakeformation.types.data_lake_principal.DataLakePrincipal",
        resource: "capo_lakeformation.types.resource.Resource",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        condition: Optional["capo_lakeformation.types.condition.Condition"] = None,
    ) -> "capo_lakeformation.types.create_lake_formation_opt_in_response.CreateLakeFormationOptInResponse":
        """<p>Enforce Lake Formation permissions for the given databases, tables, and principals.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.create_lake_formation_opt_in_request.CreateLakeFormationOptInRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.create_lake_formation_opt_in_response.CreateLakeFormationOptInResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.create_lake_formation_opt_in

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.create_lake_formation_opt_in.async_create_lake_formation_opt_in(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateLakeFormationOptIn")
        )
        input_: capo_lakeformation.types.create_lake_formation_opt_in_request.CreateLakeFormationOptInRequest = {
            "principal": principal,
            "resource": resource,
        }
        if condition is not None:
            input_["condition"] = condition

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_lf_tag(
        self,
        *,
        tag_key: "capo_lakeformation.types.lf_tag_key.LFTagKey",
        tag_values: "capo_lakeformation.types.tag_value_list.TagValueList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.create_lf_tag_response.CreateLFTagResponse":
        """<p>Creates an LF-tag with the specified name and values.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            tag_key (str): <p>The key-name for the LF-tag.</p>
            tag_values (list[str]): <p>A list of possible values an attribute can take.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.create_lf_tag_request.CreateLFTagRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.create_lf_tag_response.CreateLFTagResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.create_lf_tag

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.create_lf_tag.async_create_lf_tag(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateLFTag")
        )
        input_: capo_lakeformation.types.create_lf_tag_request.CreateLFTagRequest = {
            "tag_key": tag_key,
            "tag_values": tag_values,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_lf_tag_expression(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        expression: "capo_lakeformation.types.expression.Expression",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        description: Optional[
            "capo_lakeformation.types.description_string.DescriptionString"
        ] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.create_lf_tag_expression_response.CreateLFTagExpressionResponse":
        """<p>Creates a new LF-Tag expression with the provided name, description, catalog ID, and expression body. This call fails if a LF-Tag expression with the same name already exists in the caller’s account or if the underlying LF-Tags don't exist. To call this API operation, caller needs the following Lake Formation permissions:</p> <p> <code>CREATE_LF_TAG_EXPRESSION</code> on the root catalog resource.</p> <p> <code>GRANT_WITH_LF_TAG_EXPRESSION</code> on all underlying LF-Tag key:value pairs included in the expression. </p>

        Args:
            name (str): <p>A name for the expression.</p>
            description (str, optional): <p>A description with information about the LF-Tag expression.</p>
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            expression (list[capo_lakeformation.types.lf_tag.LFTag]): <p>A list of LF-Tag conditions (key-value pairs).</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.create_lf_tag_expression_request.CreateLFTagExpressionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.create_lf_tag_expression_response.CreateLFTagExpressionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.create_lf_tag_expression

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.create_lf_tag_expression.async_create_lf_tag_expression(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateLFTagExpression")
        )
        input_: capo_lakeformation.types.create_lf_tag_expression_request.CreateLFTagExpressionRequest = {
            "name": name,
            "expression": expression,
        }
        if description is not None:
            input_["description"] = description
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_rls_policy(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        attachment_columns: "capo_lakeformation.types.column_list.ColumnList",
        filter_expression: "capo_lakeformation.types.predicate_string.PredicateString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.create_rls_policy_response.CreateRLSPolicyResponse":
        """<p>Creates a row-level security (RLS) policy. A row-level security policy defines a filter expression that Lake Formation evaluates to determine which rows of a table a principal is allowed to see. The policy is created independently of any resource, and is later associated with a resource and principal using <code>AttachRLSPolicy</code>.</p>

        Args:
            name (str): <p>A unique name for the row-level security policy within the Data Catalog.</p>
            attachment_columns (list[capo_lakeformation.types.column.Column]): <p>The list of columns that the filter expression references. These columns define the shape of the data that the policy can be attached to.</p>
            filter_expression (str): <p>A filter predicate, written in a SQL-like syntax, that Lake Formation evaluates against each row. Only the rows for which the expression evaluates to true are returned to the principal.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.already_exists_exception.AlreadyExistsException: <p>A resource to be created or added already exists.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.create_rls_policy_request.CreateRLSPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.create_rls_policy_response.CreateRLSPolicyResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.create_rls_policy

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.create_rls_policy.async_create_rls_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateRLSPolicy")
        )
        input_: capo_lakeformation.types.create_rls_policy_request.CreateRLSPolicyRequest = {
            "name": name,
            "attachment_columns": attachment_columns,
            "filter_expression": filter_expression,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_data_cells_filter(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        table_catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        database_name: Optional[
            "capo_lakeformation.types.name_string.NameString"
        ] = None,
        table_name: Optional["capo_lakeformation.types.name_string.NameString"] = None,
        name: Optional["capo_lakeformation.types.name_string.NameString"] = None,
    ) -> "capo_lakeformation.types.delete_data_cells_filter_response.DeleteDataCellsFilterResponse":
        """<p>Deletes a data cell filter.</p>

        Args:
            table_catalog_id (str, optional): <p>The ID of the catalog to which the table belongs.</p>
            database_name (str, optional): <p>A database in the Glue Data Catalog.</p>
            table_name (str, optional): <p>A table in the database.</p>
            name (str, optional): <p>The name given by the user to the data filter cell.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.delete_data_cells_filter_request.DeleteDataCellsFilterRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.delete_data_cells_filter_response.DeleteDataCellsFilterResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.delete_data_cells_filter

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.delete_data_cells_filter.async_delete_data_cells_filter(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDataCellsFilter")
        )
        input_: capo_lakeformation.types.delete_data_cells_filter_request.DeleteDataCellsFilterRequest = {}
        if table_catalog_id is not None:
            input_["table_catalog_id"] = table_catalog_id
        if database_name is not None:
            input_["database_name"] = database_name
        if table_name is not None:
            input_["table_name"] = table_name
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_lake_formation_identity_center_configuration(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.delete_lake_formation_identity_center_configuration_response.DeleteLakeFormationIdentityCenterConfigurationResponse":
        """<p>Deletes an IAM Identity Center connection with Lake Formation.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, view definition, and other control information to manage your Lake Formation environment.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.delete_lake_formation_identity_center_configuration_request.DeleteLakeFormationIdentityCenterConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.delete_lake_formation_identity_center_configuration_response.DeleteLakeFormationIdentityCenterConfigurationResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.delete_lake_formation_identity_center_configuration

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.delete_lake_formation_identity_center_configuration.async_delete_lake_formation_identity_center_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteLakeFormationIdentityCenterConfiguration"),
        )
        input_: capo_lakeformation.types.delete_lake_formation_identity_center_configuration_request.DeleteLakeFormationIdentityCenterConfigurationRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_lake_formation_opt_in(
        self,
        *,
        principal: "capo_lakeformation.types.data_lake_principal.DataLakePrincipal",
        resource: "capo_lakeformation.types.resource.Resource",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        condition: Optional["capo_lakeformation.types.condition.Condition"] = None,
    ) -> "capo_lakeformation.types.delete_lake_formation_opt_in_response.DeleteLakeFormationOptInResponse":
        """<p>Remove the Lake Formation permissions enforcement of the given databases, tables, and principals.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.delete_lake_formation_opt_in_request.DeleteLakeFormationOptInRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.delete_lake_formation_opt_in_response.DeleteLakeFormationOptInResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.delete_lake_formation_opt_in

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.delete_lake_formation_opt_in.async_delete_lake_formation_opt_in(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLakeFormationOptIn")
        )
        input_: capo_lakeformation.types.delete_lake_formation_opt_in_request.DeleteLakeFormationOptInRequest = {
            "principal": principal,
            "resource": resource,
        }
        if condition is not None:
            input_["condition"] = condition

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_lf_tag(
        self,
        *,
        tag_key: "capo_lakeformation.types.lf_tag_key.LFTagKey",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.delete_lf_tag_response.DeleteLFTagResponse":
        """<p> Deletes an LF-tag by its key name. The operation fails if the specified tag key doesn't exist. When you delete an LF-Tag: </p> <ul> <li> <p>The associated LF-Tag policy becomes invalid.</p> </li> <li> <p> Resources that had this tag assigned will no longer have the tag policy applied to them.</p> </li> </ul>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            tag_key (str): <p>The key-name for the LF-tag to delete.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.delete_lf_tag_request.DeleteLFTagRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.delete_lf_tag_response.DeleteLFTagResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.delete_lf_tag

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.delete_lf_tag.async_delete_lf_tag(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLFTag")
        )
        input_: capo_lakeformation.types.delete_lf_tag_request.DeleteLFTagRequest = {
            "tag_key": tag_key
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_lf_tag_expression(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.delete_lf_tag_expression_response.DeleteLFTagExpressionResponse":
        """<p>Deletes the LF-Tag expression. The caller must be a data lake admin or have <code>DROP</code> permissions on the LF-Tag expression. Deleting a LF-Tag expression will also delete all <code>LFTagPolicy</code> permissions referencing the LF-Tag expression.</p>

        Args:
            name (str): <p>The name for the LF-Tag expression.</p>
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID in which the LF-Tag expression is saved. </p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.delete_lf_tag_expression_request.DeleteLFTagExpressionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.delete_lf_tag_expression_response.DeleteLFTagExpressionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.delete_lf_tag_expression

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.delete_lf_tag_expression.async_delete_lf_tag_expression(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLFTagExpression")
        )
        input_: capo_lakeformation.types.delete_lf_tag_expression_request.DeleteLFTagExpressionRequest = {
            "name": name
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_objects_on_cancel(
        self,
        *,
        database_name: "capo_lakeformation.types.name_string.NameString",
        table_name: "capo_lakeformation.types.name_string.NameString",
        transaction_id: "capo_lakeformation.types.transaction_id_string.TransactionIdString",
        objects: "capo_lakeformation.types.virtual_object_list.VirtualObjectList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.delete_objects_on_cancel_response.DeleteObjectsOnCancelResponse":
        """<p>For a specific governed table, provides a list of Amazon S3 objects that will be written during the current transaction and that can be automatically deleted if the transaction is canceled. Without this call, no Amazon S3 objects are automatically deleted when a transaction cancels. </p> <p> The Glue ETL library function <code>write_dynamic_frame.from_catalog()</code> includes an option to automatically call <code>DeleteObjectsOnCancel</code> before writes. For more information, see <a href="https://docs.aws.amazon.com/lake-formation/latest/dg/transactions-data-operations.html#rolling-back-writes">Rolling Back Amazon S3 Writes</a>. </p>

        Args:
            catalog_id (str, optional): <p>The Glue data catalog that contains the governed table. Defaults to the current account ID.</p>
            database_name (str): <p>The database that contains the governed table.</p>
            table_name (str): <p>The name of the governed table.</p>
            transaction_id (str): <p>ID of the transaction that the writes occur in.</p>
            objects (list[capo_lakeformation.types.virtual_object.VirtualObject]): <p>A list of VirtualObject structures, which indicates the Amazon S3 objects to be deleted if the transaction cancels.</p>

        Raises:
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_not_ready_exception.ResourceNotReadyException: <p>Contains details about an error related to a resource which is not ready for a transaction.</p>
            capo_lakeformation.errors.transaction_canceled_exception.TransactionCanceledException: <p>Contains details about an error related to a transaction that was cancelled.</p>
            capo_lakeformation.errors.transaction_committed_exception.TransactionCommittedException: <p>Contains details about an error where the specified transaction has already been committed and cannot be used for <code>UpdateTableObjects</code>.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.delete_objects_on_cancel_request.DeleteObjectsOnCancelRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.delete_objects_on_cancel_response.DeleteObjectsOnCancelResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.delete_objects_on_cancel

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.delete_objects_on_cancel.async_delete_objects_on_cancel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteObjectsOnCancel")
        )
        input_: capo_lakeformation.types.delete_objects_on_cancel_request.DeleteObjectsOnCancelRequest = {
            "database_name": database_name,
            "table_name": table_name,
            "transaction_id": transaction_id,
            "objects": objects,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_rls_policy(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.delete_rls_policy_response.DeleteRLSPolicyResponse":
        """<p>Deletes a row-level security policy. Any active attachments of the policy are automatically removed as part of the deletion, so you do not need to detach the policy first.</p>

        Args:
            name (str): <p>The name of the row-level security policy to delete.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.delete_rls_policy_request.DeleteRLSPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.delete_rls_policy_response.DeleteRLSPolicyResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.delete_rls_policy

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.delete_rls_policy.async_delete_rls_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRLSPolicy")
        )
        input_: capo_lakeformation.types.delete_rls_policy_request.DeleteRLSPolicyRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deregister_resource(
        self,
        *,
        resource_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.deregister_resource_response.DeregisterResourceResponse":
        """<p>Deregisters the resource as managed by the Data Catalog.</p> <p>When you deregister a path, Lake Formation removes the path from the inline policy attached to your service-linked role.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to deregister.</p>

        Raises:
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.deregister_resource_request.DeregisterResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.deregister_resource_response.DeregisterResourceResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.deregister_resource

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.deregister_resource.async_deregister_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeregisterResource")
        )
        input_: capo_lakeformation.types.deregister_resource_request.DeregisterResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_lake_formation_identity_center_configuration(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.describe_lake_formation_identity_center_configuration_response.DescribeLakeFormationIdentityCenterConfigurationResponse":
        """<p>Retrieves the instance ARN and application ARN for the connection.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.describe_lake_formation_identity_center_configuration_request.DescribeLakeFormationIdentityCenterConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.describe_lake_formation_identity_center_configuration_response.DescribeLakeFormationIdentityCenterConfigurationResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.describe_lake_formation_identity_center_configuration

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.describe_lake_formation_identity_center_configuration.async_describe_lake_formation_identity_center_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeLakeFormationIdentityCenterConfiguration"),
        )
        input_: capo_lakeformation.types.describe_lake_formation_identity_center_configuration_request.DescribeLakeFormationIdentityCenterConfigurationRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_resource(
        self,
        *,
        resource_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.describe_resource_response.DescribeResourceResponse":
        """<p>Retrieves the current data access role for the given resource registered in Lake Formation.</p>

        Args:
            resource_arn (str): <p>The resource ARN.</p>

        Raises:
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.describe_resource_request.DescribeResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.describe_resource_response.DescribeResourceResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.describe_resource

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.describe_resource.async_describe_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeResource")
        )
        input_: capo_lakeformation.types.describe_resource_request.DescribeResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_transaction(
        self,
        *,
        transaction_id: "capo_lakeformation.types.transaction_id_string.TransactionIdString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.describe_transaction_response.DescribeTransactionResponse":
        """<p>Returns the details of a single transaction.</p>

        Args:
            transaction_id (str): <p>The transaction for which to return status.</p>

        Raises:
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.describe_transaction_request.DescribeTransactionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.describe_transaction_response.DescribeTransactionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.describe_transaction

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.describe_transaction.async_describe_transaction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeTransaction")
        )
        input_: capo_lakeformation.types.describe_transaction_request.DescribeTransactionRequest = {
            "transaction_id": transaction_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def detach_rls_policy(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        resource: "capo_lakeformation.types.resource.Resource",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        principal: Optional[
            "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
        ] = None,
        condition: Optional["capo_lakeformation.types.condition.Condition"] = None,
        remove_default: Optional[
            "capo_lakeformation.types.nullable_boolean.NullableBoolean"
        ] = None,
    ) -> "capo_lakeformation.types.detach_rls_policy_response.DetachRLSPolicyResponse":
        """<p>Detaches a row-level security policy from a resource for a principal. After the policy is detached, its filter expression is no longer applied to the principal's queries on that resource.</p>

        Args:
            name (str): <p>The name of the row-level security policy to detach.</p>
            resource (capo_lakeformation.types.resource.Resource): <p>The resource from which the row-level security policy is detached.</p>
            principal (capo_lakeformation.types.data_lake_principal.DataLakePrincipal, optional): <p>The principal for which the row-level security policy is detached.</p>
            condition (capo_lakeformation.types.condition.Condition, optional): <p>A Lake Formation condition, which applies to the row-level security policy attachment and contains an expression.</p>
            remove_default (bool, optional): <p>Indicates whether to remove this policy as the default row-level security policy for the resource.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.detach_rls_policy_request.DetachRLSPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.detach_rls_policy_response.DetachRLSPolicyResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.detach_rls_policy

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.detach_rls_policy.async_detach_rls_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DetachRLSPolicy")
        )
        input_: capo_lakeformation.types.detach_rls_policy_request.DetachRLSPolicyRequest = {
            "name": name,
            "resource": resource,
        }
        if principal is not None:
            input_["principal"] = principal
        if condition is not None:
            input_["condition"] = condition
        if remove_default is not None:
            input_["remove_default"] = remove_default

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def extend_transaction(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        transaction_id: Optional[
            "capo_lakeformation.types.transaction_id_string.TransactionIdString"
        ] = None,
    ) -> (
        "capo_lakeformation.types.extend_transaction_response.ExtendTransactionResponse"
    ):
        """<p>Indicates to the service that the specified transaction is still active and should not be treated as idle and aborted.</p> <p>Write transactions that remain idle for a long period are automatically aborted unless explicitly extended.</p>

        Args:
            transaction_id (str, optional): <p>The transaction to extend.</p>

        Raises:
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.transaction_canceled_exception.TransactionCanceledException: <p>Contains details about an error related to a transaction that was cancelled.</p>
            capo_lakeformation.errors.transaction_commit_in_progress_exception.TransactionCommitInProgressException: <p>Contains details about an error related to a transaction commit that was in progress.</p>
            capo_lakeformation.errors.transaction_committed_exception.TransactionCommittedException: <p>Contains details about an error where the specified transaction has already been committed and cannot be used for <code>UpdateTableObjects</code>.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.extend_transaction_request.ExtendTransactionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.extend_transaction_response.ExtendTransactionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.extend_transaction

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.extend_transaction.async_extend_transaction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExtendTransaction")
        )
        input_: capo_lakeformation.types.extend_transaction_request.ExtendTransactionRequest = {}
        if transaction_id is not None:
            input_["transaction_id"] = transaction_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_data_cells_filter(
        self,
        *,
        table_catalog_id: "capo_lakeformation.types.catalog_id_string.CatalogIdString",
        database_name: "capo_lakeformation.types.name_string.NameString",
        table_name: "capo_lakeformation.types.name_string.NameString",
        name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.get_data_cells_filter_response.GetDataCellsFilterResponse":
        """<p>Returns a data cells filter.</p>

        Args:
            table_catalog_id (str): <p>The ID of the catalog to which the table belongs.</p>
            database_name (str): <p>A database in the Glue Data Catalog.</p>
            table_name (str): <p>A table in the database.</p>
            name (str): <p>The name given by the user to the data filter cell.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_data_cells_filter_request.GetDataCellsFilterRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_data_cells_filter_response.GetDataCellsFilterResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_data_cells_filter

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_data_cells_filter.async_get_data_cells_filter(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDataCellsFilter")
        )
        input_: capo_lakeformation.types.get_data_cells_filter_request.GetDataCellsFilterRequest = {
            "table_catalog_id": table_catalog_id,
            "database_name": database_name,
            "table_name": table_name,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_data_lake_principal(
        self, *, config_overrides: Optional[AsyncLakeFormationClientConfig] = None
    ) -> "capo_lakeformation.types.get_data_lake_principal_response.GetDataLakePrincipalResponse":
        """<p>Returns the identity of the invoking principal.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_data_lake_principal_request.GetDataLakePrincipalRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_data_lake_principal_response.GetDataLakePrincipalResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_data_lake_principal

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_data_lake_principal.async_get_data_lake_principal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDataLakePrincipal")
        )
        input_: capo_lakeformation.types.get_data_lake_principal_request.GetDataLakePrincipalRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_data_lake_settings(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.get_data_lake_settings_response.GetDataLakeSettingsResponse":
        """<p>Retrieves the list of the data lake administrators of a Lake Formation-managed data lake. </p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>

        Raises:
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_data_lake_settings_request.GetDataLakeSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_data_lake_settings_response.GetDataLakeSettingsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_data_lake_settings

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_data_lake_settings.async_get_data_lake_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDataLakeSettings")
        )
        input_: capo_lakeformation.types.get_data_lake_settings_request.GetDataLakeSettingsRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_effective_permissions_for_path(
        self,
        *,
        resource_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
    ) -> "capo_lakeformation.types.get_effective_permissions_for_path_response.GetEffectivePermissionsForPathResponse":
        """<p>Returns the Lake Formation permissions for a specified table or database resource located at a path in Amazon S3. <code>GetEffectivePermissionsForPath</code> will not return databases and tables if the catalog is encrypted.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource for which you want to get permissions.</p>
            next_token (str, optional): <p>A continuation token, if this is not the first call to retrieve this list.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>

        Raises:
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_effective_permissions_for_path_request.GetEffectivePermissionsForPathRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_effective_permissions_for_path_response.GetEffectivePermissionsForPathResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_effective_permissions_for_path

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_effective_permissions_for_path.async_get_effective_permissions_for_path(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEffectivePermissionsForPath")
        )
        input_: capo_lakeformation.types.get_effective_permissions_for_path_request.GetEffectivePermissionsForPathRequest = {
            "resource_arn": resource_arn
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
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

    async def iter_get_effective_permissions_for_path(
        self,
        *,
        resource_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.get_effective_permissions_for_path_response.GetEffectivePermissionsForPathResponse]":
        _token = next_token
        while True:
            _response = await self.get_effective_permissions_for_path(
                config_overrides=config_overrides,
                catalog_id=catalog_id,
                resource_arn=resource_arn,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_glue_function_session_context(
        self,
        *,
        user_defined_function_arns: "capo_lakeformation.types.resource_arn_list.ResourceArnList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        duration_seconds: Optional[
            "capo_lakeformation.types.session_duration_second_integer.SessionDurationSecondInteger"
        ] = None,
    ) -> "capo_lakeformation.types.get_glue_function_session_context_response.GetGlueFunctionSessionContextResponse":
        """<p>Returns a session context for one or more user-defined functions that an integrated analytics engine runs together in a job. You must have the <code>EXECUTE</code> permission on every function in the list.</p> <p>While the session context is in use, if you don't have full <code>SELECT</code> permission on a table, the job can read the table only if every function in the session has the <code>SELECT</code> permission on it. Lake Formation enforces this check.</p> <p>To use this operation, you must have the <code>lakeformation:GetDataAccess</code> permission.</p>

        Args:
            user_defined_function_arns (list[str]): <p>The ARNs of one or more user-defined functions to include in the session context, each in the format <code>arn:aws:glue:<i>region</i>:<i>account-id</i>:userDefinedFunction/<i>database-name</i>/<i>function-name</i> </code>.</p>
            duration_seconds (int, optional): <p>The number of seconds the session context is valid. The default is 86,400 (24 hours).</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_glue_function_session_context_request.GetGlueFunctionSessionContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_glue_function_session_context_response.GetGlueFunctionSessionContextResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_glue_function_session_context

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_glue_function_session_context.async_get_glue_function_session_context(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetGlueFunctionSessionContext")
        )
        input_: capo_lakeformation.types.get_glue_function_session_context_request.GetGlueFunctionSessionContextRequest = {
            "user_defined_function_arns": user_defined_function_arns
        }
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_lf_tag(
        self,
        *,
        tag_key: "capo_lakeformation.types.lf_tag_key.LFTagKey",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.get_lf_tag_response.GetLFTagResponse":
        """<p>Returns an LF-tag definition.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            tag_key (str): <p>The key-name for the LF-tag.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_lf_tag_request.GetLFTagRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_lf_tag_response.GetLFTagResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_lf_tag

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_lf_tag.async_get_lf_tag(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLFTag")
        )
        input_: capo_lakeformation.types.get_lf_tag_request.GetLFTagRequest = {
            "tag_key": tag_key
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_lf_tag_expression(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.get_lf_tag_expression_response.GetLFTagExpressionResponse":
        """<p>Returns the details about the LF-Tag expression. The caller must be a data lake admin or must have <code>DESCRIBE</code> permission on the LF-Tag expression resource. </p>

        Args:
            name (str): <p>The name for the LF-Tag expression</p>
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_lf_tag_expression_request.GetLFTagExpressionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_lf_tag_expression_response.GetLFTagExpressionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_lf_tag_expression

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_lf_tag_expression.async_get_lf_tag_expression(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLFTagExpression")
        )
        input_: capo_lakeformation.types.get_lf_tag_expression_request.GetLFTagExpressionRequest = {
            "name": name
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_query_state(
        self,
        *,
        query_id: "capo_lakeformation.types.get_query_state_request_query_id_string.GetQueryStateRequestQueryIdString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.get_query_state_response.GetQueryStateResponse":
        """<p>Returns the state of a query previously submitted. Clients are expected to poll <code>GetQueryState</code> to monitor the current state of the planning before retrieving the work units. A query state is only visible to the principal that made the initial call to <code>StartQueryPlanning</code>.</p>

        Args:
            query_id (str): <p>The ID of the plan query operation.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_query_state_request.GetQueryStateRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_query_state_response.GetQueryStateResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_query_state

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_query_state.async_get_query_state(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQueryState")
        )
        input_: capo_lakeformation.types.get_query_state_request.GetQueryStateRequest = {
            "query_id": query_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_query_statistics(
        self,
        *,
        query_id: "capo_lakeformation.types.get_query_statistics_request_query_id_string.GetQueryStatisticsRequestQueryIdString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.get_query_statistics_response.GetQueryStatisticsResponse":
        """<p>Retrieves statistics on the planning and execution of a query.</p>

        Args:
            query_id (str): <p>The ID of the plan query operation.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.expired_exception.ExpiredException: <p>Contains details about an error where the query request expired.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.statistics_not_ready_yet_exception.StatisticsNotReadyYetException: <p>Contains details about an error related to statistics not being ready.</p>
            capo_lakeformation.errors.throttled_exception.ThrottledException: <p>Contains details about an error where the query request was throttled.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_query_statistics_request.GetQueryStatisticsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_query_statistics_response.GetQueryStatisticsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_query_statistics

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_query_statistics.async_get_query_statistics(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQueryStatistics")
        )
        input_: capo_lakeformation.types.get_query_statistics_request.GetQueryStatisticsRequest = {
            "query_id": query_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_lf_tags(
        self,
        *,
        resource: "capo_lakeformation.types.resource.Resource",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        show_assigned_lf_tags: Optional[
            "capo_lakeformation.types.boolean_nullable.BooleanNullable"
        ] = None,
    ) -> "capo_lakeformation.types.get_resource_lf_tags_response.GetResourceLFTagsResponse":
        """<p>Returns the LF-tags applied to a resource.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            resource (capo_lakeformation.types.resource.Resource): <p>The database, table, or column resource for which you want to return LF-tags.</p>
            show_assigned_lf_tags (bool, optional): <p>Indicates whether to show the assigned LF-tags.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.glue_encryption_exception.GlueEncryptionException: <p>An encryption operation failed.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_resource_lf_tags_request.GetResourceLFTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_resource_lf_tags_response.GetResourceLFTagsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_resource_lf_tags

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_resource_lf_tags.async_get_resource_lf_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourceLFTags")
        )
        input_: capo_lakeformation.types.get_resource_lf_tags_request.GetResourceLFTagsRequest = {
            "resource": resource
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if show_assigned_lf_tags is not None:
            input_["show_assigned_lf_tags"] = show_assigned_lf_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_rls_policy(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.get_rls_policy_response.GetRLSPolicyResponse":
        """<p>Returns the definition of a row-level security policy, including its attachment columns and filter expression.</p>

        Args:
            name (str): <p>The name of the row-level security policy to retrieve.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_rls_policy_request.GetRLSPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_rls_policy_response.GetRLSPolicyResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_rls_policy

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_rls_policy.async_get_rls_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRLSPolicy")
        )
        input_: capo_lakeformation.types.get_rls_policy_request.GetRLSPolicyRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_objects(
        self,
        *,
        database_name: "capo_lakeformation.types.name_string.NameString",
        table_name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        transaction_id: Optional[
            "capo_lakeformation.types.transaction_id_string.TransactionIdString"
        ] = None,
        query_as_of_time: Optional[
            "capo_lakeformation.types.timestamp.Timestamp"
        ] = None,
        partition_predicate: Optional[
            "capo_lakeformation.types.predicate_string.PredicateString"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional[
            "capo_lakeformation.types.token_string.TokenString"
        ] = None,
    ) -> "capo_lakeformation.types.get_table_objects_response.GetTableObjectsResponse":
        """<p>Returns the set of Amazon S3 objects that make up the specified governed table. A transaction ID or timestamp can be specified for time-travel queries.</p>

        Args:
            catalog_id (str, optional): <p>The catalog containing the governed table. Defaults to the caller’s account.</p>
            database_name (str): <p>The database containing the governed table.</p>
            table_name (str): <p>The governed table for which to retrieve objects.</p>
            transaction_id (str, optional): <p>The transaction ID at which to read the governed table contents. If this transaction has aborted, an error is returned. If not set, defaults to the most recent committed transaction. Cannot be specified along with <code>QueryAsOfTime</code>.</p>
            query_as_of_time (datetime.datetime, optional): <p>The time as of when to read the governed table contents. If not set, the most recent transaction commit time is used. Cannot be specified along with <code>TransactionId</code>.</p>
            partition_predicate (str, optional): <p>A predicate to filter the objects returned based on the partition keys defined in the governed table.</p> <ul> <li> <p>The comparison operators supported are: =, >, <, >=, <=</p> </li> <li> <p>The logical operators supported are: AND</p> </li> <li> <p>The data types supported are integer, long, date(yyyy-MM-dd), timestamp(yyyy-MM-dd HH:mm:ssXXX or yyyy-MM-dd HH:mm:ss"), string and decimal.</p> </li> </ul>
            max_results (int, optional): <p>Specifies how many values to return in a page.</p>
            next_token (str, optional): <p>A continuation token if this is not the first call to retrieve these objects.</p>

        Raises:
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_not_ready_exception.ResourceNotReadyException: <p>Contains details about an error related to a resource which is not ready for a transaction.</p>
            capo_lakeformation.errors.transaction_canceled_exception.TransactionCanceledException: <p>Contains details about an error related to a transaction that was cancelled.</p>
            capo_lakeformation.errors.transaction_committed_exception.TransactionCommittedException: <p>Contains details about an error where the specified transaction has already been committed and cannot be used for <code>UpdateTableObjects</code>.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_table_objects_request.GetTableObjectsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_table_objects_response.GetTableObjectsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_table_objects

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_table_objects.async_get_table_objects(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableObjects")
        )
        input_: capo_lakeformation.types.get_table_objects_request.GetTableObjectsRequest = {
            "database_name": database_name,
            "table_name": table_name,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if transaction_id is not None:
            input_["transaction_id"] = transaction_id
        if query_as_of_time is not None:
            input_["query_as_of_time"] = query_as_of_time
        if partition_predicate is not None:
            input_["partition_predicate"] = partition_predicate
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

    async def iter_get_table_objects(
        self,
        *,
        database_name: "capo_lakeformation.types.name_string.NameString",
        table_name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        transaction_id: Optional[
            "capo_lakeformation.types.transaction_id_string.TransactionIdString"
        ] = None,
        query_as_of_time: Optional[
            "capo_lakeformation.types.timestamp.Timestamp"
        ] = None,
        partition_predicate: Optional[
            "capo_lakeformation.types.predicate_string.PredicateString"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional[
            "capo_lakeformation.types.token_string.TokenString"
        ] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.get_table_objects_response.GetTableObjectsResponse]":
        _token = next_token
        while True:
            _response = await self.get_table_objects(
                config_overrides=config_overrides,
                catalog_id=catalog_id,
                database_name=database_name,
                table_name=table_name,
                transaction_id=transaction_id,
                query_as_of_time=query_as_of_time,
                partition_predicate=partition_predicate,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_temporary_data_location_credentials(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        duration_seconds: Optional[
            "capo_lakeformation.types.credential_timeout_duration_second_integer.CredentialTimeoutDurationSecondInteger"
        ] = None,
        audit_context: Optional[
            "capo_lakeformation.types.audit_context.AuditContext"
        ] = None,
        data_locations: Optional[
            "capo_lakeformation.types.path_string_list.PathStringList"
        ] = None,
        credentials_scope: Optional[
            "capo_lakeformation.types.credentials_scope.CredentialsScope"
        ] = None,
    ) -> "capo_lakeformation.types.get_temporary_data_location_credentials_response.GetTemporaryDataLocationCredentialsResponse":
        """<p>Allows a user or application in a secure environment to access data in a specific Amazon S3 location registered with Lake Formation by providing temporary scoped credentials that are limited to the requested data location and the caller's authorized access level.</p> <p> <code>GetDataAccess</code> is logged in CloudTrail whenever a principal requests temporary data location credentials to access data in a data lake location that is registered with Lake Formation.</p> <p> The API operation returns an error in the following scenarios:</p> <ul> <li> <p>The data location is not registered with Lake Formation. </p> </li> <li> <p>No Glue table is associated with the data location.</p> </li> <li> <p>The caller doesn't have required permissions on the associated table. The caller must have <code>SELECT</code> or <code>SUPER</code> permissions on the associated table, and credential vending for full table access must be enabled in the data lake settings. </p> <p>For more information, see <a href="https://docs.aws.amazon.com/lake-formation/latest/dg/full-table-credential-vending.html">Application integration for full table access</a>.</p> </li> <li> <p>The data location is in a different Amazon Web Services Region. Lake Formation doesn't support cross-Region access when vending credentials for a data location. Lake Formation only supports Amazon S3 paths registered within the same Region as the API call. </p> </li> </ul>

        Args:
            duration_seconds (int, optional): <p>The time period, between 900 and 43,200 seconds, for the timeout of the temporary credentials.</p>
            data_locations (list[str], optional): <p>The Amazon S3 data location that you want to access.</p>
            credentials_scope (capo_lakeformation.types.credentials_scope.CredentialsScope, optional): <p>The credential scope is determined by the caller's Lake Formation permission on the associated table. Credential scope can be either:</p> <ul> <li> <p>READ - Provides read-only access to the data location.</p> </li> <li> <p>READ_WRITE - Provides both read and write access to the data location.</p> </li> </ul>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.conflict_exception.ConflictException: <p>Multiple resources exist with the same Amazon S3 location</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.glue_encryption_exception.GlueEncryptionException: <p>An encryption operation failed.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_temporary_data_location_credentials_request.GetTemporaryDataLocationCredentialsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_temporary_data_location_credentials_response.GetTemporaryDataLocationCredentialsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_temporary_data_location_credentials

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_temporary_data_location_credentials.async_get_temporary_data_location_credentials(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTemporaryDataLocationCredentials")
        )
        input_: capo_lakeformation.types.get_temporary_data_location_credentials_request.GetTemporaryDataLocationCredentialsRequest = {}
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds
        if audit_context is not None:
            input_["audit_context"] = audit_context
        if data_locations is not None:
            input_["data_locations"] = data_locations
        if credentials_scope is not None:
            input_["credentials_scope"] = credentials_scope

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_temporary_glue_function_credentials(
        self,
        *,
        user_defined_function_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        audit_context: Optional[
            "capo_lakeformation.types.audit_context.AuditContext"
        ] = None,
    ) -> "capo_lakeformation.types.get_temporary_glue_function_credentials_response.GetTemporaryGlueFunctionCredentialsResponse":
        """<p>Returns temporary credentials that you can use to download the artifacts of a user-defined function whose <code>GovernanceMode</code> is <code>LAKE_FORMATION</code>. Lake Formation assumes the role that you registered for the function's <code>ArtifactLocation</code>. The credentials have read-only access to that location in Amazon S3.</p> <p>To use this operation, you must have the <code>EXECUTE</code> permission on the function.</p>

        Args:
            user_defined_function_arn (str): <p>The ARN of the user-defined function whose artifacts you want to download, in the format <code>arn:aws:glue:<i>region</i>:<i>account-id</i>:userDefinedFunction/<i>database-name</i>/<i>function-name</i> </code>.</p>
            audit_context (capo_lakeformation.types.audit_context.AuditContext, optional): <p>Context for the request, such as the column names and query ID, that Lake Formation uses for auditing.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.glue_encryption_exception.GlueEncryptionException: <p>An encryption operation failed.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_temporary_glue_function_credentials_request.GetTemporaryGlueFunctionCredentialsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_temporary_glue_function_credentials_response.GetTemporaryGlueFunctionCredentialsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_temporary_glue_function_credentials

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_temporary_glue_function_credentials.async_get_temporary_glue_function_credentials(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTemporaryGlueFunctionCredentials")
        )
        input_: capo_lakeformation.types.get_temporary_glue_function_credentials_request.GetTemporaryGlueFunctionCredentialsRequest = {
            "user_defined_function_arn": user_defined_function_arn
        }
        if audit_context is not None:
            input_["audit_context"] = audit_context

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_temporary_glue_partition_credentials(
        self,
        *,
        table_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        partition: "capo_lakeformation.types.partition_value_list.PartitionValueList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        permissions: Optional[
            "capo_lakeformation.types.permission_list.PermissionList"
        ] = None,
        duration_seconds: Optional[
            "capo_lakeformation.types.credential_timeout_duration_second_integer.CredentialTimeoutDurationSecondInteger"
        ] = None,
        audit_context: Optional[
            "capo_lakeformation.types.audit_context.AuditContext"
        ] = None,
        supported_permission_types: Optional[
            "capo_lakeformation.types.permission_type_list.PermissionTypeList"
        ] = None,
    ) -> "capo_lakeformation.types.get_temporary_glue_partition_credentials_response.GetTemporaryGluePartitionCredentialsResponse":
        """<p>This API is identical to <code>GetTemporaryTableCredentials</code> except that this is used when the target Data Catalog resource is of type Partition. Lake Formation restricts the permission of the vended credentials with the same scope down policy which restricts access to a single Amazon S3 prefix.</p>

        Args:
            table_arn (str): <p>The ARN of the partitions' table.</p>
            partition (capo_lakeformation.types.partition_value_list.PartitionValueList): <p>A list of partition values identifying a single partition.</p>
            permissions (list[capo_lakeformation.types.permission.Permission], optional): <p>Filters the request based on the user having been granted a list of specified permissions on the requested resource(s).</p>
            duration_seconds (int, optional): <p>The time period, between 900 and 21,600 seconds, for the timeout of the temporary credentials.</p>
            audit_context (capo_lakeformation.types.audit_context.AuditContext, optional): <p>A structure representing context to access a resource (column names, query ID, etc).</p>
            supported_permission_types (list[capo_lakeformation.types.permission_type.PermissionType], optional): <p>A list of supported permission types for the partition. Valid values are <code>COLUMN_PERMISSION</code> and <code>CELL_FILTER_PERMISSION</code>.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.permission_type_mismatch_exception.PermissionTypeMismatchException: <p>The engine does not support filtering data based on the enforced permissions. For example, if you call the <code>GetTemporaryGlueTableCredentials</code> operation with <code>SupportedPermissionType</code> equal to <code>ColumnPermission</code>, but cell-level permissions exist on the table, this exception is thrown.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_temporary_glue_partition_credentials_request.GetTemporaryGluePartitionCredentialsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_temporary_glue_partition_credentials_response.GetTemporaryGluePartitionCredentialsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_temporary_glue_partition_credentials

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_temporary_glue_partition_credentials.async_get_temporary_glue_partition_credentials(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTemporaryGluePartitionCredentials")
        )
        input_: capo_lakeformation.types.get_temporary_glue_partition_credentials_request.GetTemporaryGluePartitionCredentialsRequest = {
            "table_arn": table_arn,
            "partition": partition,
        }
        if permissions is not None:
            input_["permissions"] = permissions
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds
        if audit_context is not None:
            input_["audit_context"] = audit_context
        if supported_permission_types is not None:
            input_["supported_permission_types"] = supported_permission_types

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_temporary_glue_table_credentials(
        self,
        *,
        table_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        permissions: Optional[
            "capo_lakeformation.types.permission_list.PermissionList"
        ] = None,
        duration_seconds: Optional[
            "capo_lakeformation.types.credential_timeout_duration_second_integer.CredentialTimeoutDurationSecondInteger"
        ] = None,
        audit_context: Optional[
            "capo_lakeformation.types.audit_context.AuditContext"
        ] = None,
        supported_permission_types: Optional[
            "capo_lakeformation.types.permission_type_list.PermissionTypeList"
        ] = None,
        s3_path: Optional["capo_lakeformation.types.path_string.PathString"] = None,
        query_session_context: Optional[
            "capo_lakeformation.types.query_session_context.QuerySessionContext"
        ] = None,
    ) -> "capo_lakeformation.types.get_temporary_glue_table_credentials_response.GetTemporaryGlueTableCredentialsResponse":
        """<p>Allows a caller in a secure environment to assume a role with permission to access Amazon S3. In order to vend such credentials, Lake Formation assumes the role associated with a registered location, for example an Amazon S3 bucket, with a scope down policy which restricts the access to a single prefix.</p> <p>To call this API, the role that the service assumes must have <code>lakeformation:GetDataAccess</code> permission on the resource.</p>

        Args:
            table_arn (str): <p>The ARN identifying a table in the Data Catalog for the temporary credentials request.</p>
            permissions (list[capo_lakeformation.types.permission.Permission], optional): <p>Filters the request based on the user having been granted a list of specified permissions on the requested resource(s).</p>
            duration_seconds (int, optional): <p>The time period, between 900 and 21,600 seconds, for the timeout of the temporary credentials.</p>
            audit_context (capo_lakeformation.types.audit_context.AuditContext, optional): <p>A structure representing context to access a resource (column names, query ID, etc).</p>
            supported_permission_types (list[capo_lakeformation.types.permission_type.PermissionType], optional): <p>A list of supported permission types for the table. Valid values are <code>COLUMN_PERMISSION</code> and <code>CELL_FILTER_PERMISSION</code>.</p>
            s3_path (str, optional): <p>The Amazon S3 path for the table.</p>
            query_session_context (capo_lakeformation.types.query_session_context.QuerySessionContext, optional): <p>A structure used as a protocol between query engines and Lake Formation or Glue. Contains both a Lake Formation generated authorization identifier and information from the request's authorization context.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.permission_type_mismatch_exception.PermissionTypeMismatchException: <p>The engine does not support filtering data based on the enforced permissions. For example, if you call the <code>GetTemporaryGlueTableCredentials</code> operation with <code>SupportedPermissionType</code> equal to <code>ColumnPermission</code>, but cell-level permissions exist on the table, this exception is thrown.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_temporary_glue_table_credentials_request.GetTemporaryGlueTableCredentialsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_temporary_glue_table_credentials_response.GetTemporaryGlueTableCredentialsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_temporary_glue_table_credentials

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_temporary_glue_table_credentials.async_get_temporary_glue_table_credentials(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTemporaryGlueTableCredentials")
        )
        input_: capo_lakeformation.types.get_temporary_glue_table_credentials_request.GetTemporaryGlueTableCredentialsRequest = {
            "table_arn": table_arn
        }
        if permissions is not None:
            input_["permissions"] = permissions
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds
        if audit_context is not None:
            input_["audit_context"] = audit_context
        if supported_permission_types is not None:
            input_["supported_permission_types"] = supported_permission_types
        if s3_path is not None:
            input_["s3_path"] = s3_path
        if query_session_context is not None:
            input_["query_session_context"] = query_session_context

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    @asynccontextmanager
    async def get_work_unit_results(
        self,
        *,
        query_id: "capo_lakeformation.types.get_work_unit_results_request_query_id_string.GetWorkUnitResultsRequestQueryIdString",
        work_unit_id: "capo_lakeformation.types.get_work_unit_results_request_work_unit_id_long.GetWorkUnitResultsRequestWorkUnitIdLong",
        work_unit_token: "capo_lakeformation.types.synthetic_get_work_unit_results_request_work_unit_token_string.SyntheticGetWorkUnitResultsRequestWorkUnitTokenString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "AsyncGenerator[capo_lakeformation.types.get_work_unit_results_response.GetWorkUnitResultsResponse]":
        """<p>Returns the work units resulting from the query. Work units can be executed in any order and in parallel. </p>

        Args:
            query_id (str): <p>The ID of the plan query operation for which to get results.</p>
            work_unit_id (int): <p>The work unit ID for which to get results. Value generated by enumerating <code>WorkUnitIdMin</code> to <code>WorkUnitIdMax</code> (inclusive) from the <code>WorkUnitRange</code> in the output of <code>GetWorkUnits</code>.</p>
            work_unit_token (str): <p>A work token used to query the execution service. Token output from <code>GetWorkUnits</code>.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.expired_exception.ExpiredException: <p>Contains details about an error where the query request expired.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.throttled_exception.ThrottledException: <p>Contains details about an error where the query request was throttled.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_work_unit_results_request.GetWorkUnitResultsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_work_unit_results_response.GetWorkUnitResultsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_work_unit_results

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_work_unit_results.async_get_work_unit_results(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_lakeformation.types.get_work_unit_results_request.GetWorkUnitResultsRequest",
        ) -> dict[str, Any]:
            import capo_lakeformation.types.get_work_unit_results_request

            return capo_lakeformation.types.get_work_unit_results_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_lakeformation.types.get_work_unit_results_response.GetWorkUnitResultsResponse",
        ) -> dict[str, Any]:
            import capo_lakeformation.types.get_work_unit_results_response

            return capo_lakeformation.types.get_work_unit_results_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetWorkUnitResults",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_lakeformation.types.get_work_unit_results_request.GetWorkUnitResultsRequest = {
            "query_id": query_id,
            "work_unit_id": work_unit_id,
            "work_unit_token": work_unit_token,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        try:
            yield response.output
        finally:
            await response.response.aclose()

    async def get_work_units(
        self,
        *,
        query_id: "capo_lakeformation.types.get_work_units_request_query_id_string.GetWorkUnitsRequestQueryIdString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        page_size: Optional[int] = None,
    ) -> "capo_lakeformation.types.get_work_units_response.GetWorkUnitsResponse":
        """<p>Retrieves the work units generated by the <code>StartQueryPlanning</code> operation.</p>

        Args:
            next_token (str, optional): <p>A continuation token, if this is a continuation call.</p>
            page_size (int, optional): <p>The size of each page to get in the Amazon Web Services service call. This does not affect the number of items returned in the command's output. Setting a smaller page size results in more calls to the Amazon Web Services service, retrieving fewer items in each call. This can help prevent the Amazon Web Services service calls from timing out.</p>
            query_id (str): <p>The ID of the plan query operation.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.expired_exception.ExpiredException: <p>Contains details about an error where the query request expired.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.work_units_not_ready_yet_exception.WorkUnitsNotReadyYetException: <p>Contains details about an error related to work units not being ready.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.get_work_units_request.GetWorkUnitsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.get_work_units_response.GetWorkUnitsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.get_work_units

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.get_work_units.async_get_work_units(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetWorkUnits")
        )
        input_: capo_lakeformation.types.get_work_units_request.GetWorkUnitsRequest = {
            "query_id": query_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_work_units(
        self,
        *,
        query_id: "capo_lakeformation.types.get_work_units_request_query_id_string.GetWorkUnitsRequestQueryIdString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        page_size: Optional[int] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.work_unit_range.WorkUnitRange]":
        _token = next_token
        while True:
            _response = await self.get_work_units(
                config_overrides=config_overrides,
                next_token=_token,
                page_size=page_size,
                query_id=query_id,
            )
            _page = _resolve_path(_response, ("work_unit_ranges",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def grant_permissions(
        self,
        *,
        principal: "capo_lakeformation.types.data_lake_principal.DataLakePrincipal",
        resource: "capo_lakeformation.types.resource.Resource",
        permissions: "capo_lakeformation.types.permission_list.PermissionList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        condition: Optional["capo_lakeformation.types.condition.Condition"] = None,
        permissions_with_grant_option: Optional[
            "capo_lakeformation.types.permission_list.PermissionList"
        ] = None,
    ) -> "capo_lakeformation.types.grant_permissions_response.GrantPermissionsResponse":
        """<p>Grants permissions to the principal to access metadata in the Data Catalog and data organized in underlying data storage such as Amazon S3.</p> <p>For information about permissions, see <a href="https://docs.aws.amazon.com/lake-formation/latest/dg/security-data-access.html">Security and Access Control to Metadata and Data</a>.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            principal (capo_lakeformation.types.data_lake_principal.DataLakePrincipal): <p>The principal to be granted the permissions on the resource. Supported principals are IAM users or IAM roles, and they are defined by their principal type and their ARN.</p> <p>Note that if you define a resource with a particular ARN, then later delete, and recreate a resource with that same ARN, the resource maintains the permissions already granted. </p>
            resource (capo_lakeformation.types.resource.Resource): <p>The resource to which permissions are to be granted. Resources in Lake Formation are the Data Catalog, databases, and tables.</p>
            permissions (list[capo_lakeformation.types.permission.Permission]): <p>The permissions granted to the principal on the resource. Lake Formation defines privileges to grant and revoke access to metadata in the Data Catalog and data organized in underlying data storage such as Amazon S3. Lake Formation requires that each principal be authorized to perform a specific task on Lake Formation resources. </p>
            permissions_with_grant_option (list[capo_lakeformation.types.permission.Permission], optional): <p>Indicates a list of the granted permissions that the principal may pass to other users. These permissions may only be a subset of the permissions granted in the <code>Privileges</code>.</p>

        Raises:
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.grant_permissions_request.GrantPermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.grant_permissions_response.GrantPermissionsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.grant_permissions

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.grant_permissions.async_grant_permissions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GrantPermissions")
        )
        input_: capo_lakeformation.types.grant_permissions_request.GrantPermissionsRequest = {
            "principal": principal,
            "resource": resource,
            "permissions": permissions,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if condition is not None:
            input_["condition"] = condition
        if permissions_with_grant_option is not None:
            input_["permissions_with_grant_option"] = permissions_with_grant_option

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_data_cells_filter(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        table: Optional["capo_lakeformation.types.table_resource.TableResource"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
    ) -> "capo_lakeformation.types.list_data_cells_filter_response.ListDataCellsFilterResponse":
        """<p>Lists all the data cell filters on a table.</p>

        Args:
            table (capo_lakeformation.types.table_resource.TableResource, optional): <p>A table in the Glue Data Catalog.</p>
            next_token (str, optional): <p>A continuation token, if this is a continuation call.</p>
            max_results (int, optional): <p>The maximum size of the response.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_data_cells_filter_request.ListDataCellsFilterRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_data_cells_filter_response.ListDataCellsFilterResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_data_cells_filter

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_data_cells_filter.async_list_data_cells_filter(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDataCellsFilter")
        )
        input_: capo_lakeformation.types.list_data_cells_filter_request.ListDataCellsFilterRequest = {}
        if table is not None:
            input_["table"] = table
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

    async def iter_list_data_cells_filter(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        table: Optional["capo_lakeformation.types.table_resource.TableResource"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.data_cells_filter.DataCellsFilter]":
        _token = next_token
        while True:
            _response = await self.list_data_cells_filter(
                config_overrides=config_overrides,
                table=table,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("data_cells_filters",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_lake_formation_opt_ins(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        principal: Optional[
            "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
        ] = None,
        resource: Optional["capo_lakeformation.types.resource.Resource"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "capo_lakeformation.types.list_lake_formation_opt_ins_response.ListLakeFormationOptInsResponse":
        """<p>Retrieve the current list of resources and principals that are opt in to enforce Lake Formation permissions.</p>

        Args:
            resource (capo_lakeformation.types.resource.Resource, optional): <p>A structure for the resource.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>A continuation token, if this is not the first call to retrieve this list.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_lake_formation_opt_ins_request.ListLakeFormationOptInsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_lake_formation_opt_ins_response.ListLakeFormationOptInsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_lake_formation_opt_ins

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_lake_formation_opt_ins.async_list_lake_formation_opt_ins(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLakeFormationOptIns")
        )
        input_: capo_lakeformation.types.list_lake_formation_opt_ins_request.ListLakeFormationOptInsRequest = {}
        if principal is not None:
            input_["principal"] = principal
        if resource is not None:
            input_["resource"] = resource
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

    async def iter_list_lake_formation_opt_ins(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        principal: Optional[
            "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
        ] = None,
        resource: Optional["capo_lakeformation.types.resource.Resource"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.list_lake_formation_opt_ins_response.ListLakeFormationOptInsResponse]":
        _token = next_token
        while True:
            _response = await self.list_lake_formation_opt_ins(
                config_overrides=config_overrides,
                principal=principal,
                resource=resource,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_lf_tag_expressions(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "capo_lakeformation.types.list_lf_tag_expressions_response.ListLFTagExpressionsResponse":
        """<p>Returns the LF-Tag expressions in caller’s account filtered based on caller's permissions. Data Lake and read only admins implicitly can see all tag expressions in their account, else caller needs DESCRIBE permissions on tag expression.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. </p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>A continuation token, if this is not the first call to retrieve this list.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_lf_tag_expressions_request.ListLFTagExpressionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_lf_tag_expressions_response.ListLFTagExpressionsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_lf_tag_expressions

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_lf_tag_expressions.async_list_lf_tag_expressions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLFTagExpressions")
        )
        input_: capo_lakeformation.types.list_lf_tag_expressions_request.ListLFTagExpressionsRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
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

    async def iter_list_lf_tag_expressions(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.lf_tag_expression.LFTagExpression]":
        _token = next_token
        while True:
            _response = await self.list_lf_tag_expressions(
                config_overrides=config_overrides,
                catalog_id=catalog_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("lf_tag_expressions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_lf_tags(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        resource_share_type: Optional[
            "capo_lakeformation.types.resource_share_type.ResourceShareType"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "capo_lakeformation.types.list_lf_tags_response.ListLFTagsResponse":
        """<p>Lists LF-tags that the requester has permission to view. </p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            resource_share_type (capo_lakeformation.types.resource_share_type.ResourceShareType, optional): <p>If resource share type is <code>ALL</code>, returns both in-account LF-tags and shared LF-tags that the requester has permission to view. If resource share type is <code>FOREIGN</code>, returns all share LF-tags that the requester can view. If no resource share type is passed, lists LF-tags in the given catalog ID that the requester has permission to view.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>A continuation token, if this is not the first call to retrieve this list.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_lf_tags_request.ListLFTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_lf_tags_response.ListLFTagsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_lf_tags

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_lf_tags.async_list_lf_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListLFTags")
        )
        input_: capo_lakeformation.types.list_lf_tags_request.ListLFTagsRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if resource_share_type is not None:
            input_["resource_share_type"] = resource_share_type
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

    async def iter_list_lf_tags(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        resource_share_type: Optional[
            "capo_lakeformation.types.resource_share_type.ResourceShareType"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.lf_tag_pair.LFTagPair]":
        _token = next_token
        while True:
            _response = await self.list_lf_tags(
                config_overrides=config_overrides,
                catalog_id=catalog_id,
                resource_share_type=resource_share_type,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("lf_tags",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_permissions(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        principal: Optional[
            "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
        ] = None,
        resource_type: Optional[
            "capo_lakeformation.types.data_lake_resource_type.DataLakeResourceType"
        ] = None,
        resource: Optional["capo_lakeformation.types.resource.Resource"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        include_related: Optional[
            "capo_lakeformation.types.true_false_string.TrueFalseString"
        ] = None,
    ) -> "capo_lakeformation.types.list_permissions_response.ListPermissionsResponse":
        """<p>Returns a list of the principal permissions on the resource, filtered by the permissions of the caller. For example, if you are granted an ALTER permission, you are able to see only the principal permissions for ALTER.</p> <p>This operation returns only those permissions that have been explicitly granted. If both <code>Principal</code> and <code>Resource</code> parameters are provided, the response returns effective permissions rather than the explicitly granted permissions.</p> <p>For information about permissions, see <a href="https://docs.aws.amazon.com/lake-formation/latest/dg/security-data-access.html">Security and Access Control to Metadata and Data</a>.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            principal (capo_lakeformation.types.data_lake_principal.DataLakePrincipal, optional): <p>Specifies a principal to filter the permissions returned.</p>
            resource_type (capo_lakeformation.types.data_lake_resource_type.DataLakeResourceType, optional): <p>Specifies a resource type to filter the permissions returned.</p>
            resource (capo_lakeformation.types.resource.Resource, optional): <p>A resource where you will get a list of the principal permissions.</p> <p>This operation does not support getting privileges on a table with columns. Instead, call this operation on the table, and the operation returns the table and the table w columns.</p>
            next_token (str, optional): <p>A continuation token, if this is not the first call to retrieve this list.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            include_related (str, optional): <p>Indicates that related permissions should be included in the results when listing permissions on a table resource.</p> <p>Set the field to <code>TRUE</code> to show the cell filters on a table resource. Default is <code>FALSE</code>. The Principal parameter must not be specified when requesting cell filter information.</p>

        Raises:
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_permissions_request.ListPermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_permissions_response.ListPermissionsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_permissions

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_permissions.async_list_permissions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPermissions")
        )
        input_: capo_lakeformation.types.list_permissions_request.ListPermissionsRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if principal is not None:
            input_["principal"] = principal
        if resource_type is not None:
            input_["resource_type"] = resource_type
        if resource is not None:
            input_["resource"] = resource
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if include_related is not None:
            input_["include_related"] = include_related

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
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        principal: Optional[
            "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
        ] = None,
        resource_type: Optional[
            "capo_lakeformation.types.data_lake_resource_type.DataLakeResourceType"
        ] = None,
        resource: Optional["capo_lakeformation.types.resource.Resource"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        include_related: Optional[
            "capo_lakeformation.types.true_false_string.TrueFalseString"
        ] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.list_permissions_response.ListPermissionsResponse]":
        _token = next_token
        while True:
            _response = await self.list_permissions(
                config_overrides=config_overrides,
                catalog_id=catalog_id,
                principal=principal,
                resource_type=resource_type,
                resource=resource,
                next_token=_token,
                max_results=max_results,
                include_related=include_related,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resources(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        filter_condition_list: Optional[
            "capo_lakeformation.types.filter_condition_list.FilterConditionList"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "capo_lakeformation.types.list_resources_response.ListResourcesResponse":
        """<p>Lists the resources registered to be managed by the Data Catalog.</p>

        Args:
            filter_condition_list (list[capo_lakeformation.types.filter_condition.FilterCondition], optional): <p>Any applicable row-level and/or column-level filtering conditions for the resources.</p>
            max_results (int, optional): <p>The maximum number of resource results.</p>
            next_token (str, optional): <p>A continuation token, if this is not the first call to retrieve these resources.</p>

        Raises:
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_resources_request.ListResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_resources_response.ListResourcesResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_resources

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_resources.async_list_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResources")
        )
        input_: capo_lakeformation.types.list_resources_request.ListResourcesRequest = {}
        if filter_condition_list is not None:
            input_["filter_condition_list"] = filter_condition_list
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

    async def iter_list_resources(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        filter_condition_list: Optional[
            "capo_lakeformation.types.filter_condition_list.FilterConditionList"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.list_resources_response.ListResourcesResponse]":
        _token = next_token
        while True:
            _response = await self.list_resources(
                config_overrides=config_overrides,
                filter_condition_list=filter_condition_list,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_rls_policies(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "capo_lakeformation.types.list_rls_policies_response.ListRLSPoliciesResponse":
        """<p>Lists the row-level security policies in the Data Catalog.</p>

        Args:
            max_results (int, optional): <p>The maximum number of row-level security policies to return in a single response.</p>
            next_token (str, optional): <p>A continuation token, if this is a continuation call.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_rls_policies_request.ListRLSPoliciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_rls_policies_response.ListRLSPoliciesResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_rls_policies

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_rls_policies.async_list_rls_policies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRLSPolicies")
        )
        input_: capo_lakeformation.types.list_rls_policies_request.ListRLSPoliciesRequest = {}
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

    async def iter_list_rls_policies(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.rls_policy.RLSPolicy]":
        _token = next_token
        while True:
            _response = await self.list_rls_policies(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("rls_policies",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_rls_policy_attachments(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        resource: Optional["capo_lakeformation.types.resource.Resource"] = None,
        principal: Optional[
            "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
        ] = None,
        policy_name: Optional["capo_lakeformation.types.name_string.NameString"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "capo_lakeformation.types.list_rls_policy_attachments_response.ListRLSPolicyAttachmentsResponse":
        """<p>Lists the row-level security policy attachments in the Data Catalog. You can filter the results by resource, principal, or policy name.</p>

        Args:
            resource (capo_lakeformation.types.resource.Resource, optional): <p>If specified, returns only the attachments for the given resource.</p>
            principal (capo_lakeformation.types.data_lake_principal.DataLakePrincipal, optional): <p>If specified, returns only the attachments for the given principal.</p>
            policy_name (str, optional): <p>If specified, returns only the attachments for the row-level security policy with this name.</p>
            max_results (int, optional): <p>The maximum number of attachments to return in a single response.</p>
            next_token (str, optional): <p>A continuation token, if this is a continuation call.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_rls_policy_attachments_request.ListRLSPolicyAttachmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_rls_policy_attachments_response.ListRLSPolicyAttachmentsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_rls_policy_attachments

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_rls_policy_attachments.async_list_rls_policy_attachments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRLSPolicyAttachments")
        )
        input_: capo_lakeformation.types.list_rls_policy_attachments_request.ListRLSPolicyAttachmentsRequest = {}
        if resource is not None:
            input_["resource"] = resource
        if principal is not None:
            input_["principal"] = principal
        if policy_name is not None:
            input_["policy_name"] = policy_name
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

    async def iter_list_rls_policy_attachments(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        resource: Optional["capo_lakeformation.types.resource.Resource"] = None,
        principal: Optional[
            "capo_lakeformation.types.data_lake_principal.DataLakePrincipal"
        ] = None,
        policy_name: Optional["capo_lakeformation.types.name_string.NameString"] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.rls_policy_attachment.RLSPolicyAttachment]":
        _token = next_token
        while True:
            _response = await self.list_rls_policy_attachments(
                config_overrides=config_overrides,
                resource=resource,
                principal=principal,
                policy_name=policy_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("rls_policy_attachments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_table_storage_optimizers(
        self,
        *,
        database_name: "capo_lakeformation.types.name_string.NameString",
        table_name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        storage_optimizer_type: Optional[
            "capo_lakeformation.types.optimizer_type.OptimizerType"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "capo_lakeformation.types.list_table_storage_optimizers_response.ListTableStorageOptimizersResponse":
        """<p>Returns the configuration of all storage optimizers associated with a specified table.</p>

        Args:
            catalog_id (str, optional): <p>The Catalog ID of the table.</p>
            database_name (str): <p>Name of the database where the table is present.</p>
            table_name (str): <p>Name of the table.</p>
            storage_optimizer_type (capo_lakeformation.types.optimizer_type.OptimizerType, optional): <p>The specific type of storage optimizers to list. The supported value is <code>compaction</code>.</p>
            max_results (int, optional): <p>The number of storage optimizers to return on each call.</p>
            next_token (str, optional): <p>A continuation token, if this is a continuation call.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_table_storage_optimizers_request.ListTableStorageOptimizersRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_table_storage_optimizers_response.ListTableStorageOptimizersResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_table_storage_optimizers

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_table_storage_optimizers.async_list_table_storage_optimizers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTableStorageOptimizers")
        )
        input_: capo_lakeformation.types.list_table_storage_optimizers_request.ListTableStorageOptimizersRequest = {
            "database_name": database_name,
            "table_name": table_name,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if storage_optimizer_type is not None:
            input_["storage_optimizer_type"] = storage_optimizer_type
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

    async def iter_list_table_storage_optimizers(
        self,
        *,
        database_name: "capo_lakeformation.types.name_string.NameString",
        table_name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        storage_optimizer_type: Optional[
            "capo_lakeformation.types.optimizer_type.OptimizerType"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.list_table_storage_optimizers_response.ListTableStorageOptimizersResponse]":
        _token = next_token
        while True:
            _response = await self.list_table_storage_optimizers(
                config_overrides=config_overrides,
                catalog_id=catalog_id,
                database_name=database_name,
                table_name=table_name,
                storage_optimizer_type=storage_optimizer_type,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_transactions(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        status_filter: Optional[
            "capo_lakeformation.types.transaction_status_filter.TransactionStatusFilter"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional[
            "capo_lakeformation.types.token_string.TokenString"
        ] = None,
    ) -> "capo_lakeformation.types.list_transactions_response.ListTransactionsResponse":
        """<p>Returns metadata about transactions and their status. To prevent the response from growing indefinitely, only uncommitted transactions and those available for time-travel queries are returned.</p> <p>This operation can help you identify uncommitted transactions or to get information about transactions.</p>

        Args:
            catalog_id (str, optional): <p>The catalog for which to list transactions. Defaults to the account ID of the caller.</p>
            status_filter (capo_lakeformation.types.transaction_status_filter.TransactionStatusFilter, optional): <p> A filter indicating the status of transactions to return. Options are ALL | COMPLETED | COMMITTED | ABORTED | ACTIVE. The default is <code>ALL</code>.</p>
            max_results (int, optional): <p>The maximum number of transactions to return in a single call.</p>
            next_token (str, optional): <p>A continuation token if this is not the first call to retrieve transactions.</p>

        Raises:
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.list_transactions_request.ListTransactionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.list_transactions_response.ListTransactionsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.list_transactions

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.list_transactions.async_list_transactions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTransactions")
        )
        input_: capo_lakeformation.types.list_transactions_request.ListTransactionsRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if status_filter is not None:
            input_["status_filter"] = status_filter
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

    async def iter_list_transactions(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        status_filter: Optional[
            "capo_lakeformation.types.transaction_status_filter.TransactionStatusFilter"
        ] = None,
        max_results: Optional["capo_lakeformation.types.page_size.PageSize"] = None,
        next_token: Optional[
            "capo_lakeformation.types.token_string.TokenString"
        ] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.list_transactions_response.ListTransactionsResponse]":
        _token = next_token
        while True:
            _response = await self.list_transactions(
                config_overrides=config_overrides,
                catalog_id=catalog_id,
                status_filter=status_filter,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_data_lake_settings(
        self,
        *,
        data_lake_settings: "capo_lakeformation.types.data_lake_settings.DataLakeSettings",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.put_data_lake_settings_response.PutDataLakeSettingsResponse":
        """<p>Sets the list of data lake administrators who have admin privileges on all resources managed by Lake Formation. For more information on admin privileges, see <a href="https://docs.aws.amazon.com/lake-formation/latest/dg/lake-formation-permissions.html">Granting Lake Formation Permissions</a>.</p> <p>This API replaces the current list of data lake admins with the new list being passed. To add an admin, fetch the current list and add the new admin to that list and pass that list in this API.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            data_lake_settings (capo_lakeformation.types.data_lake_settings.DataLakeSettings): <p>A structure representing a list of Lake Formation principals designated as data lake administrators.</p>

        Raises:
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.put_data_lake_settings_request.PutDataLakeSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.put_data_lake_settings_response.PutDataLakeSettingsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.put_data_lake_settings

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.put_data_lake_settings.async_put_data_lake_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutDataLakeSettings")
        )
        input_: capo_lakeformation.types.put_data_lake_settings_request.PutDataLakeSettingsRequest = {
            "data_lake_settings": data_lake_settings
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def register_resource(
        self,
        *,
        resource_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        use_service_linked_role: Optional[
            "capo_lakeformation.types.nullable_boolean.NullableBoolean"
        ] = None,
        role_arn: Optional["capo_lakeformation.types.iam_role_arn.IAMRoleArn"] = None,
        with_federation: Optional[
            "capo_lakeformation.types.nullable_boolean.NullableBoolean"
        ] = None,
        hybrid_access_enabled: Optional[
            "capo_lakeformation.types.nullable_boolean.NullableBoolean"
        ] = None,
        with_privileged_access: Optional[
            "capo_lakeformation.types.boolean.Boolean"
        ] = None,
        expected_resource_owner_account: Optional[
            "capo_lakeformation.types.account_id_string.AccountIdString"
        ] = None,
    ) -> "capo_lakeformation.types.register_resource_response.RegisterResourceResponse":
        """<p>Registers the resource as managed by the Data Catalog.</p> <p>To add or update data, Lake Formation needs read/write access to the chosen data location. Choose a role that you know has permission to do this, or choose the AWSServiceRoleForLakeFormationDataAccess service-linked role. When you register the first Amazon S3 path, the service-linked role and a new inline policy are created on your behalf. Lake Formation adds the first path to the inline policy and attaches it to the service-linked role. When you register subsequent paths, Lake Formation adds the path to the existing policy.</p> <p>The following request registers a new location and gives Lake Formation permission to use the service-linked role to access that location.</p> <p> <code>ResourceArn = arn:aws:s3:::my-bucket/ UseServiceLinkedRole = true</code> </p> <p>If <code>UseServiceLinkedRole</code> is not set to true, you must provide or set the <code>RoleArn</code>:</p> <p> <code>arn:aws:iam::12345:role/my-data-access-role</code> </p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to register.</p>
            use_service_linked_role (bool, optional): <p>Designates an Identity and Access Management (IAM) service-linked role by registering this role with the Data Catalog. A service-linked role is a unique type of IAM role that is linked directly to Lake Formation.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/lake-formation/latest/dg/service-linked-roles.html">Using Service-Linked Roles for Lake Formation</a>.</p>
            role_arn (str, optional): <p>The identifier for the role that registers the resource.</p>
            with_federation (bool, optional): <p>Whether or not the resource is a federated resource.</p>
            hybrid_access_enabled (bool, optional): <p> Specifies whether the data access of tables pointing to the location can be managed by both Lake Formation permissions as well as Amazon S3 bucket policies. </p>
            with_privileged_access (bool, optional): <p>Grants the calling principal the permissions to perform all supported Lake Formation operations on the registered data location. </p>
            expected_resource_owner_account (str, optional): <p>The Amazon Web Services account that owns the Glue tables associated with specific Amazon S3 locations. </p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.already_exists_exception.AlreadyExistsException: <p>A resource to be created or added already exists.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.register_resource_request.RegisterResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.register_resource_response.RegisterResourceResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.register_resource

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.register_resource.async_register_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RegisterResource")
        )
        input_: capo_lakeformation.types.register_resource_request.RegisterResourceRequest = {
            "resource_arn": resource_arn
        }
        if use_service_linked_role is not None:
            input_["use_service_linked_role"] = use_service_linked_role
        if role_arn is not None:
            input_["role_arn"] = role_arn
        if with_federation is not None:
            input_["with_federation"] = with_federation
        if hybrid_access_enabled is not None:
            input_["hybrid_access_enabled"] = hybrid_access_enabled
        if with_privileged_access is not None:
            input_["with_privileged_access"] = with_privileged_access
        if expected_resource_owner_account is not None:
            input_["expected_resource_owner_account"] = expected_resource_owner_account

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_lf_tags_from_resource(
        self,
        *,
        resource: "capo_lakeformation.types.resource.Resource",
        lf_tags: "capo_lakeformation.types.lf_tags_list.LFTagsList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.remove_lf_tags_from_resource_response.RemoveLFTagsFromResourceResponse":
        """<p>Removes an LF-tag from the resource. Only database, table, or tableWithColumns resource are allowed. To tag columns, use the column inclusion list in <code>tableWithColumns</code> to specify column input.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            resource (capo_lakeformation.types.resource.Resource): <p>The database, table, or column resource where you want to remove an LF-tag.</p>
            lf_tags (list[capo_lakeformation.types.lf_tag_pair.LFTagPair]): <p>The LF-tags to be removed from the resource.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.glue_encryption_exception.GlueEncryptionException: <p>An encryption operation failed.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.remove_lf_tags_from_resource_request.RemoveLFTagsFromResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.remove_lf_tags_from_resource_response.RemoveLFTagsFromResourceResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.remove_lf_tags_from_resource

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.remove_lf_tags_from_resource.async_remove_lf_tags_from_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemoveLFTagsFromResource")
        )
        input_: capo_lakeformation.types.remove_lf_tags_from_resource_request.RemoveLFTagsFromResourceRequest = {
            "resource": resource,
            "lf_tags": lf_tags,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_permissions(
        self,
        *,
        principal: "capo_lakeformation.types.data_lake_principal.DataLakePrincipal",
        resource: "capo_lakeformation.types.resource.Resource",
        permissions: "capo_lakeformation.types.permission_list.PermissionList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        condition: Optional["capo_lakeformation.types.condition.Condition"] = None,
        permissions_with_grant_option: Optional[
            "capo_lakeformation.types.permission_list.PermissionList"
        ] = None,
    ) -> (
        "capo_lakeformation.types.revoke_permissions_response.RevokePermissionsResponse"
    ):
        """<p>Revokes permissions to the principal to access metadata in the Data Catalog and data organized in underlying data storage such as Amazon S3.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            principal (capo_lakeformation.types.data_lake_principal.DataLakePrincipal): <p>The principal to be revoked permissions on the resource.</p>
            resource (capo_lakeformation.types.resource.Resource): <p>The resource to which permissions are to be revoked.</p>
            permissions (list[capo_lakeformation.types.permission.Permission]): <p>The permissions revoked to the principal on the resource. For information about permissions, see <a href="https://docs.aws.amazon.com/lake-formation/latest/dg/security-data-access.html">Security and Access Control to Metadata and Data</a>.</p>
            permissions_with_grant_option (list[capo_lakeformation.types.permission.Permission], optional): <p>Indicates a list of permissions for which to revoke the grant option allowing the principal to pass permissions to other principals.</p>

        Raises:
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.revoke_permissions_request.RevokePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.revoke_permissions_response.RevokePermissionsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.revoke_permissions

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.revoke_permissions.async_revoke_permissions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokePermissions")
        )
        input_: capo_lakeformation.types.revoke_permissions_request.RevokePermissionsRequest = {
            "principal": principal,
            "resource": resource,
            "permissions": permissions,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if condition is not None:
            input_["condition"] = condition
        if permissions_with_grant_option is not None:
            input_["permissions_with_grant_option"] = permissions_with_grant_option

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_databases_by_lf_tags(
        self,
        *,
        expression: "capo_lakeformation.types.expression.Expression",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional[
            "capo_lakeformation.types.search_page_size.SearchPageSize"
        ] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.search_databases_by_lf_tags_response.SearchDatabasesByLFTagsResponse":
        """<p>This operation allows a search on <code>DATABASE</code> resources by <code>TagCondition</code>. This operation is used by admins who want to grant user permissions on certain <code>TagConditions</code>. Before making a grant, the admin can use <code>SearchDatabasesByTags</code> to find all resources where the given <code>TagConditions</code> are valid to verify whether the returned resources can be shared.</p>

        Args:
            next_token (str, optional): <p>A continuation token, if this is not the first call to retrieve this list.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            expression (list[capo_lakeformation.types.lf_tag.LFTag]): <p>A list of conditions (<code>LFTag</code> structures) to search for in database resources.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.glue_encryption_exception.GlueEncryptionException: <p>An encryption operation failed.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.search_databases_by_lf_tags_request.SearchDatabasesByLFTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.search_databases_by_lf_tags_response.SearchDatabasesByLFTagsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.search_databases_by_lf_tags

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.search_databases_by_lf_tags.async_search_databases_by_lf_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchDatabasesByLFTags")
        )
        input_: capo_lakeformation.types.search_databases_by_lf_tags_request.SearchDatabasesByLFTagsRequest = {
            "expression": expression
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_databases_by_lf_tags(
        self,
        *,
        expression: "capo_lakeformation.types.expression.Expression",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional[
            "capo_lakeformation.types.search_page_size.SearchPageSize"
        ] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.tagged_database.TaggedDatabase]":
        _token = next_token
        while True:
            _response = await self.search_databases_by_lf_tags(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                catalog_id=catalog_id,
                expression=expression,
            )
            _page = _resolve_path(_response, ("database_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def search_tables_by_lf_tags(
        self,
        *,
        expression: "capo_lakeformation.types.expression.Expression",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional[
            "capo_lakeformation.types.search_page_size.SearchPageSize"
        ] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.search_tables_by_lf_tags_response.SearchTablesByLFTagsResponse":
        """<p>This operation allows a search on <code>TABLE</code> resources by <code>LFTag</code>s. This will be used by admins who want to grant user permissions on certain LF-tags. Before making a grant, the admin can use <code>SearchTablesByLFTags</code> to find all resources where the given <code>LFTag</code>s are valid to verify whether the returned resources can be shared.</p>

        Args:
            next_token (str, optional): <p>A continuation token, if this is not the first call to retrieve this list.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            expression (list[capo_lakeformation.types.lf_tag.LFTag]): <p>A list of conditions (<code>LFTag</code> structures) to search for in table resources.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.glue_encryption_exception.GlueEncryptionException: <p>An encryption operation failed.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.search_tables_by_lf_tags_request.SearchTablesByLFTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.search_tables_by_lf_tags_response.SearchTablesByLFTagsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.search_tables_by_lf_tags

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.search_tables_by_lf_tags.async_search_tables_by_lf_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchTablesByLFTags")
        )
        input_: capo_lakeformation.types.search_tables_by_lf_tags_request.SearchTablesByLFTagsRequest = {
            "expression": expression
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_tables_by_lf_tags(
        self,
        *,
        expression: "capo_lakeformation.types.expression.Expression",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        next_token: Optional["capo_lakeformation.types.token.Token"] = None,
        max_results: Optional[
            "capo_lakeformation.types.search_page_size.SearchPageSize"
        ] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "AsyncIterator[capo_lakeformation.types.tagged_table.TaggedTable]":
        _token = next_token
        while True:
            _response = await self.search_tables_by_lf_tags(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                catalog_id=catalog_id,
                expression=expression,
            )
            _page = _resolve_path(_response, ("table_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_query_planning(
        self,
        *,
        query_planning_context: "capo_lakeformation.types.query_planning_context.QueryPlanningContext",
        query_string: "capo_lakeformation.types.synthetic_start_query_planning_request_query_string.SyntheticStartQueryPlanningRequestQueryString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.start_query_planning_response.StartQueryPlanningResponse":
        """<p>Submits a request to process a query statement.</p> <p>This operation generates work units that can be retrieved with the <code>GetWorkUnits</code> operation as soon as the query state is WORKUNITS_AVAILABLE or FINISHED.</p>

        Args:
            query_planning_context (capo_lakeformation.types.query_planning_context.QueryPlanningContext): <p>A structure containing information about the query plan.</p>
            query_string (str): <p>A PartiQL query statement used as an input to the planner service.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.throttled_exception.ThrottledException: <p>Contains details about an error where the query request was throttled.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.start_query_planning_request.StartQueryPlanningRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.start_query_planning_response.StartQueryPlanningResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.start_query_planning

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.start_query_planning.async_start_query_planning(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_lakeformation.types.start_query_planning_request.StartQueryPlanningRequest",
        ) -> dict[str, Any]:
            import capo_lakeformation.types.start_query_planning_request

            return (
                capo_lakeformation.types.start_query_planning_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("StartQueryPlanning", redact_input=_redact_input),
        )
        input_: capo_lakeformation.types.start_query_planning_request.StartQueryPlanningRequest = {
            "query_planning_context": query_planning_context,
            "query_string": query_string,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_transaction(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        transaction_type: Optional[
            "capo_lakeformation.types.transaction_type.TransactionType"
        ] = None,
    ) -> "capo_lakeformation.types.start_transaction_response.StartTransactionResponse":
        """<p>Starts a new transaction and returns its transaction ID. Transaction IDs are opaque objects that you can use to identify a transaction.</p>

        Args:
            transaction_type (capo_lakeformation.types.transaction_type.TransactionType, optional): <p>Indicates whether this transaction should be read only or read and write. Writes made using a read-only transaction ID will be rejected. Read-only transactions do not need to be committed. </p>

        Raises:
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.start_transaction_request.StartTransactionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.start_transaction_response.StartTransactionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.start_transaction

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.start_transaction.async_start_transaction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartTransaction")
        )
        input_: capo_lakeformation.types.start_transaction_request.StartTransactionRequest = {}
        if transaction_type is not None:
            input_["transaction_type"] = transaction_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_data_cells_filter(
        self,
        *,
        table_data: "capo_lakeformation.types.data_cells_filter.DataCellsFilter",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
    ) -> "capo_lakeformation.types.update_data_cells_filter_response.UpdateDataCellsFilterResponse":
        """<p>Updates a data cell filter.</p>

        Args:
            table_data (capo_lakeformation.types.data_cells_filter.DataCellsFilter): <p>A <code>DataCellsFilter</code> structure containing information about the data cells filter.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.update_data_cells_filter_request.UpdateDataCellsFilterRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.update_data_cells_filter_response.UpdateDataCellsFilterResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.update_data_cells_filter

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.update_data_cells_filter.async_update_data_cells_filter(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDataCellsFilter")
        )
        input_: capo_lakeformation.types.update_data_cells_filter_request.UpdateDataCellsFilterRequest = {
            "table_data": table_data
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_lake_formation_identity_center_configuration(
        self,
        *,
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        share_recipients: Optional[
            "capo_lakeformation.types.data_lake_principal_list.DataLakePrincipalList"
        ] = None,
        service_integrations: Optional[
            "capo_lakeformation.types.service_integration_list.ServiceIntegrationList"
        ] = None,
        application_status: Optional[
            "capo_lakeformation.types.application_status.ApplicationStatus"
        ] = None,
        external_filtering: Optional[
            "capo_lakeformation.types.external_filtering_configuration.ExternalFilteringConfiguration"
        ] = None,
    ) -> "capo_lakeformation.types.update_lake_formation_identity_center_configuration_response.UpdateLakeFormationIdentityCenterConfigurationResponse":
        """<p>Updates the IAM Identity Center connection parameters.</p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, view definitions, and other control information to manage your Lake Formation environment.</p>
            share_recipients (list[capo_lakeformation.types.data_lake_principal.DataLakePrincipal], optional): <p>A list of Amazon Web Services account IDs or Amazon Web Services organization/organizational unit ARNs that are allowed to access to access data managed by Lake Formation. </p> <p>If the <code>ShareRecipients</code> list includes valid values, then the resource share is updated with the principals you want to have access to the resources.</p> <p>If the <code>ShareRecipients</code> value is null, both the list of share recipients and the resource share remain unchanged.</p> <p>If the <code>ShareRecipients</code> value is an empty list, then the existing share recipients list will be cleared, and the resource share will be deleted.</p>
            service_integrations (list[capo_lakeformation.types.service_integration_union.ServiceIntegrationUnion], optional): <p>A list of service integrations for enabling trusted identity propagation with external services such as Redshift.</p>
            application_status (capo_lakeformation.types.application_status.ApplicationStatus, optional): <p>Allows to enable or disable the IAM Identity Center connection.</p>
            external_filtering (capo_lakeformation.types.external_filtering_configuration.ExternalFilteringConfiguration, optional): <p>A list of the account IDs of Amazon Web Services accounts of third-party applications that are allowed to access data managed by Lake Formation.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.update_lake_formation_identity_center_configuration_request.UpdateLakeFormationIdentityCenterConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.update_lake_formation_identity_center_configuration_response.UpdateLakeFormationIdentityCenterConfigurationResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.update_lake_formation_identity_center_configuration

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.update_lake_formation_identity_center_configuration.async_update_lake_formation_identity_center_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateLakeFormationIdentityCenterConfiguration"),
        )
        input_: capo_lakeformation.types.update_lake_formation_identity_center_configuration_request.UpdateLakeFormationIdentityCenterConfigurationRequest = {}
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if share_recipients is not None:
            input_["share_recipients"] = share_recipients
        if service_integrations is not None:
            input_["service_integrations"] = service_integrations
        if application_status is not None:
            input_["application_status"] = application_status
        if external_filtering is not None:
            input_["external_filtering"] = external_filtering

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_lf_tag(
        self,
        *,
        tag_key: "capo_lakeformation.types.lf_tag_key.LFTagKey",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        tag_values_to_delete: Optional[
            "capo_lakeformation.types.tag_value_list.TagValueList"
        ] = None,
        tag_values_to_add: Optional[
            "capo_lakeformation.types.tag_value_list.TagValueList"
        ] = None,
    ) -> "capo_lakeformation.types.update_lf_tag_response.UpdateLFTagResponse":
        """<p>Updates the list of possible values for the specified LF-tag key. If the LF-tag does not exist, the operation throws an EntityNotFoundException. The values in the delete key values will be deleted from list of possible values. If any value in the delete key values is attached to a resource, then API errors out with a 400 Exception - "Update not allowed". Untag the attribute before deleting the LF-tag key's value. </p>

        Args:
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>
            tag_key (str): <p>The key-name for the LF-tag for which to add or delete values.</p>
            tag_values_to_delete (list[str], optional): <p>A list of LF-tag values to delete from the LF-tag.</p>
            tag_values_to_add (list[str], optional): <p>A list of LF-tag values to add from the LF-tag.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.update_lf_tag_request.UpdateLFTagRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.update_lf_tag_response.UpdateLFTagResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.update_lf_tag

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.update_lf_tag.async_update_lf_tag(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateLFTag")
        )
        input_: capo_lakeformation.types.update_lf_tag_request.UpdateLFTagRequest = {
            "tag_key": tag_key
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if tag_values_to_delete is not None:
            input_["tag_values_to_delete"] = tag_values_to_delete
        if tag_values_to_add is not None:
            input_["tag_values_to_add"] = tag_values_to_add

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_lf_tag_expression(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        expression: "capo_lakeformation.types.expression.Expression",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        description: Optional[
            "capo_lakeformation.types.description_string.DescriptionString"
        ] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.update_lf_tag_expression_response.UpdateLFTagExpressionResponse":
        """<p>Updates the name of the LF-Tag expression to the new description and expression body provided. Updating a LF-Tag expression immediately changes the permission boundaries of all existing <code>LFTagPolicy</code> permission grants that reference the given LF-Tag expression.</p>

        Args:
            name (str): <p>The name for the LF-Tag expression.</p>
            description (str, optional): <p>The description with information about the saved LF-Tag expression.</p>
            catalog_id (str, optional): <p>The identifier for the Data Catalog. By default, the account ID. </p>
            expression (list[capo_lakeformation.types.lf_tag.LFTag]): <p>The LF-Tag expression body composed of one more LF-Tag key-value pairs.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.update_lf_tag_expression_request.UpdateLFTagExpressionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.update_lf_tag_expression_response.UpdateLFTagExpressionResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.update_lf_tag_expression

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.update_lf_tag_expression.async_update_lf_tag_expression(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateLFTagExpression")
        )
        input_: capo_lakeformation.types.update_lf_tag_expression_request.UpdateLFTagExpressionRequest = {
            "name": name,
            "expression": expression,
        }
        if description is not None:
            input_["description"] = description
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_resource(
        self,
        *,
        role_arn: "capo_lakeformation.types.iam_role_arn.IAMRoleArn",
        resource_arn: "capo_lakeformation.types.resource_arn_string.ResourceArnString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        with_federation: Optional[
            "capo_lakeformation.types.nullable_boolean.NullableBoolean"
        ] = None,
        hybrid_access_enabled: Optional[
            "capo_lakeformation.types.nullable_boolean.NullableBoolean"
        ] = None,
        expected_resource_owner_account: Optional[
            "capo_lakeformation.types.account_id_string.AccountIdString"
        ] = None,
    ) -> "capo_lakeformation.types.update_resource_response.UpdateResourceResponse":
        """<p>Updates the data access role used for vending access to the given (registered) resource in Lake Formation. </p>

        Args:
            role_arn (str): <p>The new role to use for the given resource registered in Lake Formation.</p>
            resource_arn (str): <p>The resource ARN.</p>
            with_federation (bool, optional): <p>Whether or not the resource is a federated resource.</p>
            hybrid_access_enabled (bool, optional): <p> Specifies whether the data access of tables pointing to the location can be managed by both Lake Formation permissions as well as Amazon S3 bucket policies. </p>
            expected_resource_owner_account (str, optional): <p>The Amazon Web Services account that owns the Glue tables associated with specific Amazon S3 locations. </p>

        Raises:
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.update_resource_request.UpdateResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.update_resource_response.UpdateResourceResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.update_resource

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.update_resource.async_update_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateResource")
        )
        input_: capo_lakeformation.types.update_resource_request.UpdateResourceRequest = {
            "role_arn": role_arn,
            "resource_arn": resource_arn,
        }
        if with_federation is not None:
            input_["with_federation"] = with_federation
        if hybrid_access_enabled is not None:
            input_["hybrid_access_enabled"] = hybrid_access_enabled
        if expected_resource_owner_account is not None:
            input_["expected_resource_owner_account"] = expected_resource_owner_account

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_rls_policy(
        self,
        *,
        name: "capo_lakeformation.types.name_string.NameString",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        filter_expression: Optional[
            "capo_lakeformation.types.predicate_string.PredicateString"
        ] = None,
    ) -> "capo_lakeformation.types.update_rls_policy_response.UpdateRLSPolicyResponse":
        """<p>Updates the filter expression of an existing row-level security policy. The change applies to all attachments of the policy.</p>

        Args:
            name (str): <p>The name of the row-level security policy to update.</p>
            filter_expression (str, optional): <p>The new filter predicate, written in a SQL-like syntax, that replaces the policy's current filter expression.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_number_limit_exceeded_exception.ResourceNumberLimitExceededException: <p>A resource numerical limit was exceeded.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.update_rls_policy_request.UpdateRLSPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.update_rls_policy_response.UpdateRLSPolicyResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.update_rls_policy

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.update_rls_policy.async_update_rls_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateRLSPolicy")
        )
        input_: capo_lakeformation.types.update_rls_policy_request.UpdateRLSPolicyRequest = {
            "name": name
        }
        if filter_expression is not None:
            input_["filter_expression"] = filter_expression

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_table_objects(
        self,
        *,
        database_name: "capo_lakeformation.types.name_string.NameString",
        table_name: "capo_lakeformation.types.name_string.NameString",
        write_operations: "capo_lakeformation.types.write_operation_list.WriteOperationList",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
        transaction_id: Optional[
            "capo_lakeformation.types.transaction_id_string.TransactionIdString"
        ] = None,
    ) -> "capo_lakeformation.types.update_table_objects_response.UpdateTableObjectsResponse":
        """<p>Updates the manifest of Amazon S3 objects that make up the specified governed table.</p>

        Args:
            catalog_id (str, optional): <p>The catalog containing the governed table to update. Defaults to the caller’s account ID.</p>
            database_name (str): <p>The database containing the governed table to update.</p>
            table_name (str): <p>The governed table to update.</p>
            transaction_id (str, optional): <p>The transaction at which to do the write.</p>
            write_operations (list[capo_lakeformation.types.write_operation.WriteOperation]): <p>A list of <code>WriteOperation</code> objects that define an object to add to or delete from the manifest for a governed table.</p>

        Raises:
            capo_lakeformation.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Two processes are trying to modify a resource simultaneously.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.operation_timeout_exception.OperationTimeoutException: <p>The operation timed out.</p>
            capo_lakeformation.errors.resource_not_ready_exception.ResourceNotReadyException: <p>Contains details about an error related to a resource which is not ready for a transaction.</p>
            capo_lakeformation.errors.transaction_canceled_exception.TransactionCanceledException: <p>Contains details about an error related to a transaction that was cancelled.</p>
            capo_lakeformation.errors.transaction_commit_in_progress_exception.TransactionCommitInProgressException: <p>Contains details about an error related to a transaction commit that was in progress.</p>
            capo_lakeformation.errors.transaction_committed_exception.TransactionCommittedException: <p>Contains details about an error where the specified transaction has already been committed and cannot be used for <code>UpdateTableObjects</code>.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.update_table_objects_request.UpdateTableObjectsRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.update_table_objects_response.UpdateTableObjectsResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.update_table_objects

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.update_table_objects.async_update_table_objects(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTableObjects")
        )
        input_: capo_lakeformation.types.update_table_objects_request.UpdateTableObjectsRequest = {
            "database_name": database_name,
            "table_name": table_name,
            "write_operations": write_operations,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id
        if transaction_id is not None:
            input_["transaction_id"] = transaction_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_table_storage_optimizer(
        self,
        *,
        database_name: "capo_lakeformation.types.name_string.NameString",
        table_name: "capo_lakeformation.types.name_string.NameString",
        storage_optimizer_config: "capo_lakeformation.types.storage_optimizer_config_map.StorageOptimizerConfigMap",
        config_overrides: Optional[AsyncLakeFormationClientConfig] = None,
        catalog_id: Optional[
            "capo_lakeformation.types.catalog_id_string.CatalogIdString"
        ] = None,
    ) -> "capo_lakeformation.types.update_table_storage_optimizer_response.UpdateTableStorageOptimizerResponse":
        """<p>Updates the configuration of the storage optimizers for a table.</p>

        Args:
            catalog_id (str, optional): <p>The Catalog ID of the table.</p>
            database_name (str): <p>Name of the database where the table is present.</p>
            table_name (str): <p>Name of the table for which to enable the storage optimizer.</p>
            storage_optimizer_config (dict[capo_lakeformation.types.optimizer_type.OptimizerType, dict[str, str]]): <p>Name of the configuration for the storage optimizer.</p>

        Raises:
            capo_lakeformation.errors.access_denied_exception.AccessDeniedException: <p>Access to a resource was denied.</p>
            capo_lakeformation.errors.entity_not_found_exception.EntityNotFoundException: <p>A specified entity does not exist.</p>
            capo_lakeformation.errors.internal_service_exception.InternalServiceException: <p>An internal service error occurred.</p>
            capo_lakeformation.errors.invalid_input_exception.InvalidInputException: <p>The input provided was not valid.</p>
            capo_lakeformation.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lakeformation.types.update_table_storage_optimizer_request.UpdateTableStorageOptimizerRequest]",
        ) -> AsyncOperationResponse[
            "capo_lakeformation.types.update_table_storage_optimizer_response.UpdateTableStorageOptimizerResponse"
        ]:
            import capo_lakeformation._operations.aws_lake_formation.update_table_storage_optimizer

            (
                output,
                http_response,
            ) = await capo_lakeformation._operations.aws_lake_formation.update_table_storage_optimizer.async_update_table_storage_optimizer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTableStorageOptimizer")
        )
        input_: capo_lakeformation.types.update_table_storage_optimizer_request.UpdateTableStorageOptimizerRequest = {
            "database_name": database_name,
            "table_name": table_name,
            "storage_optimizer_config": storage_optimizer_config,
        }
        if catalog_id is not None:
            input_["catalog_id"] = catalog_id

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
