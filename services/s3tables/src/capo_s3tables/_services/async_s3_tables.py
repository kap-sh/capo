"""Generated from Smithy shape ``com.amazonaws.s3tables#S3TableBuckets``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_s3tables._auth._signers
import capo_s3tables._auth._sigv4
from capo_s3tables._auth._identity import Credentials
from capo_s3tables._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_s3tables._auth._zapros_handler import AuthMiddleware
from capo_s3tables._pagination import resolve_path as _resolve_path
from capo_s3tables._resources.s3_table_buckets.namespace_resource import (
    AsyncNamespaceResource,
)
from capo_s3tables._resources.s3_table_buckets.storage_lens_resource import (
    AsyncStorageLensResource,
)
from capo_s3tables._resources.s3_table_buckets.table_bucket_encryption_resource import (
    AsyncTableBucketEncryptionResource,
)
from capo_s3tables._resources.s3_table_buckets.table_bucket_logging_resource import (
    AsyncTableBucketLoggingResource,
)
from capo_s3tables._resources.s3_table_buckets.table_bucket_policy_resource import (
    AsyncTableBucketPolicyResource,
)
from capo_s3tables._resources.s3_table_buckets.table_bucket_replication_resource import (
    AsyncTableBucketReplicationResource,
)
from capo_s3tables._resources.s3_table_buckets.table_bucket_resource import (
    AsyncTableBucketResource,
)
from capo_s3tables._resources.s3_table_buckets.table_encryption_resource import (
    AsyncTableEncryptionResource,
)
from capo_s3tables._resources.s3_table_buckets.table_policy_resource import (
    AsyncTablePolicyResource,
)
from capo_s3tables._resources.s3_table_buckets.table_replication_resource import (
    AsyncTableReplicationResource,
)
from capo_s3tables._resources.s3_table_buckets.table_resource import AsyncTableResource
from capo_s3tables._services._aws_config import aaws_config
from capo_s3tables._services._pipeline import (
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
    import capo_s3tables.types.channel_id
    import capo_s3tables.types.checksum_algorithm
    import capo_s3tables.types.complete_table_migration_request
    import capo_s3tables.types.create_namespace_request
    import capo_s3tables.types.create_namespace_response
    import capo_s3tables.types.create_table_bucket_request
    import capo_s3tables.types.create_table_bucket_response
    import capo_s3tables.types.create_table_request
    import capo_s3tables.types.create_table_response
    import capo_s3tables.types.data_migration_settings
    import capo_s3tables.types.delete_namespace_request
    import capo_s3tables.types.delete_storage_lens_configuration_request
    import capo_s3tables.types.delete_table_bucket_encryption_request
    import capo_s3tables.types.delete_table_bucket_metrics_configuration_request
    import capo_s3tables.types.delete_table_bucket_policy_request
    import capo_s3tables.types.delete_table_bucket_replication_request
    import capo_s3tables.types.delete_table_bucket_request
    import capo_s3tables.types.delete_table_policy_request
    import capo_s3tables.types.delete_table_replication_request
    import capo_s3tables.types.delete_table_request
    import capo_s3tables.types.destination_table
    import capo_s3tables.types.disassociate_table_replication_request
    import capo_s3tables.types.disassociate_table_replication_response
    import capo_s3tables.types.encryption_configuration
    import capo_s3tables.types.get_channel_request
    import capo_s3tables.types.get_channel_response
    import capo_s3tables.types.get_namespace_request
    import capo_s3tables.types.get_namespace_response
    import capo_s3tables.types.get_storage_lens_configuration_request
    import capo_s3tables.types.get_storage_lens_configuration_response
    import capo_s3tables.types.get_table_bucket_encryption_request
    import capo_s3tables.types.get_table_bucket_encryption_response
    import capo_s3tables.types.get_table_bucket_logging_request
    import capo_s3tables.types.get_table_bucket_logging_response
    import capo_s3tables.types.get_table_bucket_maintenance_configuration_request
    import capo_s3tables.types.get_table_bucket_maintenance_configuration_response
    import capo_s3tables.types.get_table_bucket_metrics_configuration_request
    import capo_s3tables.types.get_table_bucket_metrics_configuration_response
    import capo_s3tables.types.get_table_bucket_policy_request
    import capo_s3tables.types.get_table_bucket_policy_response
    import capo_s3tables.types.get_table_bucket_replication_request
    import capo_s3tables.types.get_table_bucket_replication_response
    import capo_s3tables.types.get_table_bucket_request
    import capo_s3tables.types.get_table_bucket_response
    import capo_s3tables.types.get_table_bucket_storage_class_request
    import capo_s3tables.types.get_table_bucket_storage_class_response
    import capo_s3tables.types.get_table_encryption_request
    import capo_s3tables.types.get_table_encryption_response
    import capo_s3tables.types.get_table_maintenance_configuration_request
    import capo_s3tables.types.get_table_maintenance_configuration_response
    import capo_s3tables.types.get_table_maintenance_job_status_request
    import capo_s3tables.types.get_table_maintenance_job_status_response
    import capo_s3tables.types.get_table_metadata_location_request
    import capo_s3tables.types.get_table_metadata_location_response
    import capo_s3tables.types.get_table_migration_request
    import capo_s3tables.types.get_table_migration_response
    import capo_s3tables.types.get_table_policy_request
    import capo_s3tables.types.get_table_policy_response
    import capo_s3tables.types.get_table_record_expiration_configuration_request
    import capo_s3tables.types.get_table_record_expiration_configuration_response
    import capo_s3tables.types.get_table_record_expiration_job_status_request
    import capo_s3tables.types.get_table_record_expiration_job_status_response
    import capo_s3tables.types.get_table_replication_request
    import capo_s3tables.types.get_table_replication_response
    import capo_s3tables.types.get_table_replication_status_request
    import capo_s3tables.types.get_table_replication_status_response
    import capo_s3tables.types.get_table_request
    import capo_s3tables.types.get_table_response
    import capo_s3tables.types.get_table_storage_class_request
    import capo_s3tables.types.get_table_storage_class_response
    import capo_s3tables.types.list_namespaces_limit
    import capo_s3tables.types.list_namespaces_request
    import capo_s3tables.types.list_namespaces_response
    import capo_s3tables.types.list_storage_lens_configurations_request
    import capo_s3tables.types.list_storage_lens_configurations_response
    import capo_s3tables.types.list_table_buckets_limit
    import capo_s3tables.types.list_table_buckets_request
    import capo_s3tables.types.list_table_buckets_response
    import capo_s3tables.types.list_table_migrations_limit
    import capo_s3tables.types.list_table_migrations_request
    import capo_s3tables.types.list_table_migrations_response
    import capo_s3tables.types.list_tables_limit
    import capo_s3tables.types.list_tables_request
    import capo_s3tables.types.list_tables_response
    import capo_s3tables.types.list_tags_for_resource_request
    import capo_s3tables.types.list_tags_for_resource_response
    import capo_s3tables.types.metadata_location
    import capo_s3tables.types.migration_id
    import capo_s3tables.types.migration_output_configuration
    import capo_s3tables.types.migration_requested_state
    import capo_s3tables.types.migration_source_type
    import capo_s3tables.types.migration_state
    import capo_s3tables.types.migration_summary
    import capo_s3tables.types.namespace_list
    import capo_s3tables.types.namespace_name
    import capo_s3tables.types.namespace_summary
    import capo_s3tables.types.next_token
    import capo_s3tables.types.open_table_format
    import capo_s3tables.types.payload_format
    import capo_s3tables.types.put_rows_request
    import capo_s3tables.types.put_rows_response
    import capo_s3tables.types.put_storage_lens_configuration_request
    import capo_s3tables.types.put_storage_lens_configuration_response
    import capo_s3tables.types.put_table_bucket_encryption_request
    import capo_s3tables.types.put_table_bucket_logging_request
    import capo_s3tables.types.put_table_bucket_maintenance_configuration_request
    import capo_s3tables.types.put_table_bucket_metrics_configuration_request
    import capo_s3tables.types.put_table_bucket_policy_request
    import capo_s3tables.types.put_table_bucket_replication_request
    import capo_s3tables.types.put_table_bucket_replication_response
    import capo_s3tables.types.put_table_bucket_storage_class_request
    import capo_s3tables.types.put_table_maintenance_configuration_request
    import capo_s3tables.types.put_table_policy_request
    import capo_s3tables.types.put_table_record_expiration_configuration_request
    import capo_s3tables.types.put_table_replication_request
    import capo_s3tables.types.put_table_replication_response
    import capo_s3tables.types.rename_table_request
    import capo_s3tables.types.resource_arn
    import capo_s3tables.types.resource_policy
    import capo_s3tables.types.role_arn
    import capo_s3tables.types.source_configuration
    import capo_s3tables.types.start_table_migration_request
    import capo_s3tables.types.start_table_migration_response
    import capo_s3tables.types.storage_class_configuration
    import capo_s3tables.types.storage_lens_configuration
    import capo_s3tables.types.storage_lens_configuration_id
    import capo_s3tables.types.storage_lens_configuration_summary
    import capo_s3tables.types.sync_table_migration_request
    import capo_s3tables.types.sync_table_migration_response
    import capo_s3tables.types.table_arn
    import capo_s3tables.types.table_bucket_arn
    import capo_s3tables.types.table_bucket_logging_status
    import capo_s3tables.types.table_bucket_maintenance_configuration_value
    import capo_s3tables.types.table_bucket_maintenance_type
    import capo_s3tables.types.table_bucket_name
    import capo_s3tables.types.table_bucket_replication_configuration
    import capo_s3tables.types.table_bucket_summary
    import capo_s3tables.types.table_bucket_type
    import capo_s3tables.types.table_maintenance_configuration_value
    import capo_s3tables.types.table_maintenance_type
    import capo_s3tables.types.table_metadata
    import capo_s3tables.types.table_name
    import capo_s3tables.types.table_record_expiration_configuration_value
    import capo_s3tables.types.table_replication_configuration
    import capo_s3tables.types.table_summary
    import capo_s3tables.types.tag_key_list
    import capo_s3tables.types.tag_resource_request
    import capo_s3tables.types.tag_resource_response
    import capo_s3tables.types.tags
    import capo_s3tables.types.untag_resource_request
    import capo_s3tables.types.untag_resource_response
    import capo_s3tables.types.update_table_metadata_location_request
    import capo_s3tables.types.update_table_metadata_location_response
    import capo_s3tables.types.update_table_migration_request
    import capo_s3tables.types.update_table_migration_response
    import capo_s3tables.types.version_token


class AsyncS3TablesClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncS3TablesClient:
    """A client for the ``S3Tables`` service.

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
        self._config = AsyncS3TablesClientConfig(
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
        self.namespace_resource = AsyncNamespaceResource(self)
        self.storage_lens_resource = AsyncStorageLensResource(self)
        self.table_bucket_encryption_resource = AsyncTableBucketEncryptionResource(self)
        self.table_bucket_logging_resource = AsyncTableBucketLoggingResource(self)
        self.table_bucket_policy_resource = AsyncTableBucketPolicyResource(self)
        self.table_bucket_replication_resource = AsyncTableBucketReplicationResource(
            self
        )
        self.table_bucket_resource = AsyncTableBucketResource(self)
        self.table_encryption_resource = AsyncTableEncryptionResource(self)
        self.table_policy_resource = AsyncTablePolicyResource(self)
        self.table_replication_resource = AsyncTableReplicationResource(self)
        self.table_resource = AsyncTableResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncS3TablesClientConfig = config_overrides or {}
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_s3tables.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists all of the tags applied to a specified Amazon S3 Tables resource. Each tag is a label consisting of a key and value pair. Tags can help you organize, track costs for, and control access to resources. </p> <note> <p>For a list of S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p> </note> <dl> <dt>Permissions</dt> <dd> <p>For tables, table buckets, and S3 Storage Lens for Tables configurations, you must have the <code>s3tables:ListTagsForResource</code> permission to use this operation.</p> </dd> </dl>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the Amazon S3 Tables resource that you want to list tags for. The tagged resource can be a table bucket, a table, or an S3 Storage Lens for Tables configuration. For a list of all S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_s3tables.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: "capo_s3tables.types.resource_arn.ResourceArn",
        tags: "capo_s3tables.types.tags.Tags",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.tag_resource_response.TagResourceResponse":
        """<p>Applies one or more user-defined tags to an Amazon S3 Tables resource or updates existing tags. Each tag is a label consisting of a key and value pair. Tags can help you organize, track costs for, and control access to your resources. You can add up to 50 tags for each S3 resource. </p> <note> <p>For a list of S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p> </note> <dl> <dt>Permissions</dt> <dd> <p>For tables, table buckets, and S3 Storage Lens for Tables configurations, you must have the <code>s3tables:TagResource</code> permission to use this operation.</p> </dd> </dl>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the Amazon S3 Tables resource that you're applying tags to. The tagged resource can be a table bucket, a table, or an S3 Storage Lens for Tables configuration. For a list of all S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p>
            tags (dict[str, str]): <p>The user-defined tag that you want to add to the specified S3 Tables resource. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.tag_resource

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_s3tables.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_s3tables.types.resource_arn.ResourceArn",
        tag_keys: "capo_s3tables.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes the specified user-defined tags from an Amazon S3 Tables resource. You can pass one or more tag keys. </p> <note> <p>For a list of S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p> </note> <dl> <dt>Permissions</dt> <dd> <p>For tables, table buckets, and S3 Storage Lens for Tables configurations, you must have the <code>s3tables:UntagResource</code> permission to use this operation.</p> </dd> </dl>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the Amazon S3 Tables resource that you're removing tags from. The tagged resource can be a table bucket, a table, or an S3 Storage Lens for Tables configuration. For a list of all S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p>
            tag_keys (list[str]): <p>The array of tag keys that you're removing from the S3 Tables resource. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.untag_resource

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_s3tables.types.untag_resource_request.UntagResourceRequest = {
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

    async def create_namespace(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_list.NamespaceList",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.create_namespace_response.CreateNamespaceResponse":
        """<p>Creates a namespace. A namespace is a logical grouping of tables within your table bucket, which you can use to organize tables. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-create.html">Create a namespace</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:CreateNamespace</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket to create the namespace in.</p>
            namespace (list[str]): <p>A name for the namespace.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.create_namespace_request.CreateNamespaceRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.create_namespace_response.CreateNamespaceResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.create_namespace

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.create_namespace.async_create_namespace(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateNamespace")
        )
        input_: capo_s3tables.types.create_namespace_request.CreateNamespaceRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_namespace(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Deletes a namespace. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-delete.html">Delete a namespace</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteNamespace</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket associated with the namespace.</p>
            namespace (str): <p>The name of the namespace.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_namespace_request.DeleteNamespaceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_namespace

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_namespace.async_delete_namespace(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteNamespace")
        )
        input_: capo_s3tables.types.delete_namespace_request.DeleteNamespaceRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_namespace(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_namespace_response.GetNamespaceResponse":
        """<p>Gets details about a namespace. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace.html">Table namespaces</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetNamespace</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            namespace (str): <p>The name of the namespace.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_namespace_request.GetNamespaceRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_namespace_response.GetNamespaceResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_namespace

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_namespace.async_get_namespace(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNamespace")
        )
        input_: capo_s3tables.types.get_namespace_request.GetNamespaceRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_namespaces(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        prefix: Optional[str] = None,
        continuation_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
        max_namespaces: Optional[
            "capo_s3tables.types.list_namespaces_limit.ListNamespacesLimit"
        ] = None,
    ) -> "capo_s3tables.types.list_namespaces_response.ListNamespacesResponse":
        """<p>Lists the namespaces within a table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace.html">Table namespaces</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:ListNamespaces</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            prefix (str, optional): <p>The prefix of the namespaces.</p>
            continuation_token (str, optional): <p> <code>ContinuationToken</code> indicates to Amazon S3 that the list is being continued on this bucket with a token. <code>ContinuationToken</code> is obfuscated and is not a real key. You can use this <code>ContinuationToken</code> for pagination of the list results.</p>
            max_namespaces (int, optional): <p>The maximum number of namespaces to return in the list.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.list_namespaces_request.ListNamespacesRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.list_namespaces_response.ListNamespacesResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.list_namespaces

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.list_namespaces.async_list_namespaces(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNamespaces")
        )
        input_: capo_s3tables.types.list_namespaces_request.ListNamespacesRequest = {
            "table_bucket_arn": table_bucket_arn
        }
        if prefix is not None:
            input_["prefix"] = prefix
        if continuation_token is not None:
            input_["continuation_token"] = continuation_token
        if max_namespaces is not None:
            input_["max_namespaces"] = max_namespaces

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_namespaces(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        prefix: Optional[str] = None,
        continuation_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
        max_namespaces: Optional[
            "capo_s3tables.types.list_namespaces_limit.ListNamespacesLimit"
        ] = None,
    ) -> "AsyncIterator[capo_s3tables.types.namespace_summary.NamespaceSummary]":
        _token = continuation_token
        while True:
            _response = await self.list_namespaces(
                config_overrides=config_overrides,
                table_bucket_arn=table_bucket_arn,
                prefix=prefix,
                continuation_token=_token,
                max_namespaces=max_namespaces,
            )
            _page = _resolve_path(_response, ("namespaces",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("continuation_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def delete_storage_lens_configuration(
        self,
        *,
        storage_lens_id: "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Deletes an Amazon S3 Storage Lens for Tables configuration. Send the request to the configuration's home Region. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html">Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteStorageLensConfiguration</code> permission to use this operation. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html">Setting Amazon S3 Storage Lens for Tables permissions</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> </dd> </dl>

        Args:
            storage_lens_id (str): <p>The ID of the S3 Storage Lens configuration.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_storage_lens_configuration_request.DeleteStorageLensConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_storage_lens_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_storage_lens_configuration.async_delete_storage_lens_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteStorageLensConfiguration")
        )
        input_: capo_s3tables.types.delete_storage_lens_configuration_request.DeleteStorageLensConfigurationRequest = {
            "storage_lens_id": storage_lens_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_storage_lens_configuration(
        self,
        *,
        storage_lens_id: "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_storage_lens_configuration_response.GetStorageLensConfigurationResponse":
        """<p>Gets an Amazon S3 Storage Lens for Tables configuration. Send the request to the configuration's home Region. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html">Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables</a> in the <i>Amazon Simple Storage Service User Guide</i>. For a complete list of S3 Storage Lens for Tables metrics, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html">Amazon S3 Storage Lens for Tables metrics glossary</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetStorageLensConfiguration</code> permission to use this operation. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html">Setting Amazon S3 Storage Lens for Tables permissions</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> </dd> </dl>

        Args:
            storage_lens_id (str): <p>The ID of the S3 Storage Lens configuration.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_storage_lens_configuration_request.GetStorageLensConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_storage_lens_configuration_response.GetStorageLensConfigurationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_storage_lens_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_storage_lens_configuration.async_get_storage_lens_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetStorageLensConfiguration")
        )
        input_: capo_s3tables.types.get_storage_lens_configuration_request.GetStorageLensConfigurationRequest = {
            "storage_lens_id": storage_lens_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_storage_lens_configurations(
        self,
        *,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        next_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
    ) -> "capo_s3tables.types.list_storage_lens_configurations_response.ListStorageLensConfigurationsResponse":
        """<p>Lists the Amazon S3 Storage Lens for Tables configurations in your account whose home Region is the Region that you send the request to. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html">Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <p>Results are paginated. To get the next page of results, pass the <code>nextToken</code> from a response in your next request. Continue until a response has no <code>nextToken</code>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:ListStorageLensConfigurations</code> permission to use this operation. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html">Setting Amazon S3 Storage Lens for Tables permissions</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> </dd> </dl>

        Args:
            next_token (str, optional): <p>The <code>nextToken</code> from a previous response, to get the next page of results.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.list_storage_lens_configurations_request.ListStorageLensConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.list_storage_lens_configurations_response.ListStorageLensConfigurationsResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.list_storage_lens_configurations

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.list_storage_lens_configurations.async_list_storage_lens_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListStorageLensConfigurations")
        )
        input_: capo_s3tables.types.list_storage_lens_configurations_request.ListStorageLensConfigurationsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_storage_lens_configurations(
        self,
        *,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        next_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_s3tables.types.storage_lens_configuration_summary.StorageLensConfigurationSummary]":
        _token = next_token
        while True:
            _response = await self.list_storage_lens_configurations(
                config_overrides=config_overrides,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("storage_lens_configurations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_storage_lens_configuration(
        self,
        *,
        storage_lens_id: "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId",
        storage_lens_configuration: "capo_s3tables.types.storage_lens_configuration.StorageLensConfiguration",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        tags: Optional["capo_s3tables.types.tags.Tags"] = None,
    ) -> "capo_s3tables.types.put_storage_lens_configuration_response.PutStorageLensConfigurationResponse":
        """<p>Creates a new Amazon S3 Storage Lens for Tables configuration, or replaces an existing configuration that has the same ID. A configuration reports daily metrics about how the data in your table buckets is stored, accessed, and maintained. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html">Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables</a> in the <i>Amazon Simple Storage Service User Guide</i>. For a complete list of S3 Storage Lens for Tables metrics, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html">Amazon S3 Storage Lens for Tables metrics glossary</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <p>The Amazon Web Services Region that you send the request to becomes the configuration's home Region, and you can't change it later. You can create a configuration only in a supported home Region.</p> <dl> <dt>Permissions</dt> <dd> <p>To use this operation, you must have the following permissions:</p> <ul> <li> <p> <code>s3tables:PutStorageLensConfiguration</code> </p> </li> <li> <p> <code>s3tables:TagResource</code> – Required if you specify <code>tags</code>.</p> </li> <li> <p> <code>s3tables:UntagResource</code> – Required if the request removes tags from an existing configuration.</p> </li> <li> <p> <code>s3tables:CreateTableBucket</code> and <code>s3tables:PutTableBucketPolicy</code> – Required if you enable <code>storageLensTableDestination</code>. S3 Storage Lens uses them to create the Amazon Web Services managed table bucket <code>aws-s3</code> in your account.</p> </li> <li> <p> <code>organizations:DescribeOrganization</code> and <code>organizations:ListAWSServiceAccessForOrganization</code> – Required if you specify <code>awsOrg</code>.</p> </li> <li> <p> <code>organizations:ListDelegatedAdministrators</code> – Required if you specify <code>awsOrg</code> in a delegated administrator account.</p> </li> <li> <p> <code>iam:CreateServiceLinkedRole</code> – Required if you specify <code>awsOrg</code> and the service-linked role <code>AWSServiceRoleForS3StorageLens</code> doesn't exist in your account.</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html">Setting Amazon S3 Storage Lens for Tables permissions</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> </dd> </dl>

        Args:
            storage_lens_id (str): <p>The ID of the S3 Storage Lens configuration. It must match the <code>id</code> in <code>storageLensConfiguration</code>.</p>
            storage_lens_configuration (capo_s3tables.types.storage_lens_configuration.StorageLensConfiguration): <p>The S3 Storage Lens configuration.</p>
            tags (dict[str, str], optional): <p>A map of user-defined tags that you would like to apply to the S3 Storage Lens configuration. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs for, and control access to resources. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p> <p>If you specify <code>tags</code> for an existing configuration, they replace all of its tags. To remove all of its tags, specify an empty map. If you don't specify <code>tags</code>, the existing tags don't change. A configuration can have up to 50 tags.</p> <note> <p>You must have the <code>s3tables:TagResource</code> permission in addition to the <code>s3tables:PutStorageLensConfiguration</code> permission to apply tags. To remove tags from an existing configuration, you must also have the <code>s3tables:UntagResource</code> permission.</p> </note>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_storage_lens_configuration_request.PutStorageLensConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.put_storage_lens_configuration_response.PutStorageLensConfigurationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.put_storage_lens_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_storage_lens_configuration.async_put_storage_lens_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutStorageLensConfiguration")
        )
        input_: capo_s3tables.types.put_storage_lens_configuration_request.PutStorageLensConfigurationRequest = {
            "storage_lens_id": storage_lens_id,
            "storage_lens_configuration": storage_lens_configuration,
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

    async def delete_table_bucket_encryption(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Deletes the encryption configuration for a table bucket.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteTableBucketEncryption</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_table_bucket_encryption_request.DeleteTableBucketEncryptionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_table_bucket_encryption

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_table_bucket_encryption.async_delete_table_bucket_encryption(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTableBucketEncryption")
        )
        input_: capo_s3tables.types.delete_table_bucket_encryption_request.DeleteTableBucketEncryptionRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_bucket_encryption(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_bucket_encryption_response.GetTableBucketEncryptionResponse":
        """<p>Gets the encryption configuration for a table bucket.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableBucketEncryption</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_bucket_encryption_request.GetTableBucketEncryptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_bucket_encryption_response.GetTableBucketEncryptionResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_bucket_encryption

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_bucket_encryption.async_get_table_bucket_encryption(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableBucketEncryption")
        )
        input_: capo_s3tables.types.get_table_bucket_encryption_request.GetTableBucketEncryptionRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_bucket_encryption(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        encryption_configuration: "capo_s3tables.types.encryption_configuration.EncryptionConfiguration",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Sets the encryption configuration for a table bucket.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTableBucketEncryption</code> permission to use this operation.</p> <note> <p>If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html">Permissions requirements for S3 Tables SSE-KMS encryption</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> </note> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            encryption_configuration (capo_s3tables.types.encryption_configuration.EncryptionConfiguration): <p>The encryption configuration to apply to the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_bucket_encryption_request.PutTableBucketEncryptionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_bucket_encryption

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_bucket_encryption.async_put_table_bucket_encryption(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableBucketEncryption")
        )
        input_: capo_s3tables.types.put_table_bucket_encryption_request.PutTableBucketEncryptionRequest = {
            "table_bucket_arn": table_bucket_arn,
            "encryption_configuration": encryption_configuration,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_bucket_logging(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_bucket_logging_response.GetTableBucketLoggingResponse":
        """<p>Gets the server access logging configuration for a table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-server-logs.html">Server access logging for table buckets</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableBucketLogging</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the server access logging configuration of a table bucket
            The following example gets the server access logging configuration of a table bucket that has logging enabled.

            >>> await client.get_table_bucket_logging(table_bucket_arn='arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket')
            To get the server access logging configuration of a table bucket that has logging disabled
            The following example gets the server access logging configuration of a table bucket that has logging disabled. The response has an empty logging status.

            >>> await client.get_table_bucket_logging(table_bucket_arn='arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_bucket_logging_request.GetTableBucketLoggingRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_bucket_logging_response.GetTableBucketLoggingResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_bucket_logging

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_bucket_logging.async_get_table_bucket_logging(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableBucketLogging")
        )
        input_: capo_s3tables.types.get_table_bucket_logging_request.GetTableBucketLoggingRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_bucket_logging(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        table_bucket_logging_status: "capo_s3tables.types.table_bucket_logging_status.TableBucketLoggingStatus",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Sets, updates, or removes the server access logging configuration for a table bucket. When logging is enabled, Amazon S3 delivers a record of the requests made to the table bucket and its tables to the target general purpose bucket that you specify. To disable logging, call this operation with an empty <code>tableBucketLoggingStatus</code>. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-server-logs.html">Server access logging for table buckets</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTableBucketLogging</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            table_bucket_logging_status (capo_s3tables.types.table_bucket_logging_status.TableBucketLoggingStatus): <p>The logging status to apply to the table bucket. To disable logging, specify an empty <code>tableBucketLoggingStatus</code>.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To enable server access logging for a table bucket
            The following example enables server access logging for a table bucket. Logs are delivered to the specified general purpose bucket, with object keys partitioned by the time of the logged events.

            >>> await client.put_table_bucket_logging(table_bucket_arn='arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket', table_bucket_logging_status={'loggingEnabled': {'targetBucket': 'amzn-s3-demo-destination-bucket', 'targetPrefix': 'logs/', 'targetObjectKeyFormat': {'partitionedPrefix': {'partitionDateSource': 'EventTime'}}}})
            To disable server access logging for a table bucket
            The following example disables server access logging for a table bucket by specifying an empty logging status.

            >>> await client.put_table_bucket_logging(table_bucket_arn='arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket', table_bucket_logging_status={})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_bucket_logging_request.PutTableBucketLoggingRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_bucket_logging

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_bucket_logging.async_put_table_bucket_logging(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableBucketLogging")
        )
        input_: capo_s3tables.types.put_table_bucket_logging_request.PutTableBucketLoggingRequest = {
            "table_bucket_arn": table_bucket_arn,
            "table_bucket_logging_status": table_bucket_logging_status,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_table_bucket_policy(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Deletes a table bucket policy. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html#table-bucket-policy-delete">Deleting a table bucket policy</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteTableBucketPolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_table_bucket_policy_request.DeleteTableBucketPolicyRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_table_bucket_policy

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_table_bucket_policy.async_delete_table_bucket_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTableBucketPolicy")
        )
        input_: capo_s3tables.types.delete_table_bucket_policy_request.DeleteTableBucketPolicyRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_bucket_policy(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_bucket_policy_response.GetTableBucketPolicyResponse":
        """<p>Gets details about a table bucket policy. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html#table-bucket-policy-get">Viewing a table bucket policy</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableBucketPolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_bucket_policy_request.GetTableBucketPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_bucket_policy_response.GetTableBucketPolicyResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_bucket_policy

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_bucket_policy.async_get_table_bucket_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableBucketPolicy")
        )
        input_: capo_s3tables.types.get_table_bucket_policy_request.GetTableBucketPolicyRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_bucket_policy(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        resource_policy: "capo_s3tables.types.resource_policy.ResourcePolicy",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Creates a new table bucket policy or replaces an existing table bucket policy for a table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-bucket-policy.html#table-bucket-policy-add">Adding a table bucket policy</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTableBucketPolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            resource_policy (str): <p>The <code>JSON</code> that defines the policy.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_bucket_policy_request.PutTableBucketPolicyRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_bucket_policy

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_bucket_policy.async_put_table_bucket_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableBucketPolicy")
        )
        input_: capo_s3tables.types.put_table_bucket_policy_request.PutTableBucketPolicyRequest = {
            "table_bucket_arn": table_bucket_arn,
            "resource_policy": resource_policy,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_table_bucket_replication(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        version_token: Optional[
            "capo_s3tables.types.version_token.VersionToken"
        ] = None,
    ) -> None:
        """<p>Deletes the replication configuration for a table bucket. After deletion, new table updates will no longer be replicated to destination buckets, though existing replicated tables will remain in destination buckets.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteTableBucketReplication</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            version_token (str, optional): <p>A version token from a previous GetTableBucketReplication call. Use this token to ensure you're deleting the expected version of the configuration.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_table_bucket_replication_request.DeleteTableBucketReplicationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_table_bucket_replication

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_table_bucket_replication.async_delete_table_bucket_replication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTableBucketReplication")
        )
        input_: capo_s3tables.types.delete_table_bucket_replication_request.DeleteTableBucketReplicationRequest = {
            "table_bucket_arn": table_bucket_arn
        }
        if version_token is not None:
            input_["version_token"] = version_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_bucket_replication(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_bucket_replication_response.GetTableBucketReplicationResponse":
        """<p>Retrieves the replication configuration for a table bucket.This operation returns the IAM role, <code>versionToken</code>, and replication rules that define how tables in this bucket are replicated to other buckets.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableBucketReplication</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_bucket_replication_request.GetTableBucketReplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_bucket_replication_response.GetTableBucketReplicationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_bucket_replication

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_bucket_replication.async_get_table_bucket_replication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableBucketReplication")
        )
        input_: capo_s3tables.types.get_table_bucket_replication_request.GetTableBucketReplicationRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_bucket_replication(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        configuration: "capo_s3tables.types.table_bucket_replication_configuration.TableBucketReplicationConfiguration",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        version_token: Optional[
            "capo_s3tables.types.version_token.VersionToken"
        ] = None,
    ) -> "capo_s3tables.types.put_table_bucket_replication_response.PutTableBucketReplicationResponse":
        """<p>Creates or updates the replication configuration for a table bucket. This operation defines how tables in the source bucket are replicated to destination buckets. Replication helps ensure data availability and disaster recovery across regions or accounts.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:PutTableBucketReplication</code> permission to use this operation. The IAM role specified in the configuration must have permissions to read from the source bucket and write permissions to all destination buckets.</p> </li> <li> <p>You must also have the following permissions:</p> <ul> <li> <p> <code>s3tables:GetTable</code> permission on the source table.</p> </li> <li> <p> <code>s3tables:ListTables</code> permission on the bucket containing the table.</p> </li> <li> <p> <code>s3tables:CreateTable</code> permission for the destination.</p> </li> <li> <p> <code>s3tables:CreateNamespace</code> permission for the destination.</p> </li> <li> <p> <code>s3tables:GetTableMaintenanceConfig</code> permission for the source bucket.</p> </li> <li> <p> <code>s3tables:PutTableMaintenanceConfig</code> permission for the destination bucket.</p> </li> </ul> </li> <li> <p>You must have <code>iam:PassRole</code> permission with condition allowing roles to be passed to <code>replication.s3tables.amazonaws.com</code>.</p> </li> </ul> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the source table bucket.</p>
            version_token (str, optional): <p>A version token from a previous GetTableBucketReplication call. Use this token to ensure you're updating the expected version of the configuration.</p>
            configuration (capo_s3tables.types.table_bucket_replication_configuration.TableBucketReplicationConfiguration): <p>The replication configuration to apply, including the IAM role and replication rules.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_bucket_replication_request.PutTableBucketReplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.put_table_bucket_replication_response.PutTableBucketReplicationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.put_table_bucket_replication

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_bucket_replication.async_put_table_bucket_replication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableBucketReplication")
        )
        input_: capo_s3tables.types.put_table_bucket_replication_request.PutTableBucketReplicationRequest = {
            "table_bucket_arn": table_bucket_arn,
            "configuration": configuration,
        }
        if version_token is not None:
            input_["version_token"] = version_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_table_bucket(
        self,
        *,
        name: "capo_s3tables.types.table_bucket_name.TableBucketName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        encryption_configuration: Optional[
            "capo_s3tables.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        storage_class_configuration: Optional[
            "capo_s3tables.types.storage_class_configuration.StorageClassConfiguration"
        ] = None,
        tags: Optional["capo_s3tables.types.tags.Tags"] = None,
    ) -> "capo_s3tables.types.create_table_bucket_response.CreateTableBucketResponse":
        """<p>Creates a table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html">Creating a table bucket</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:CreateTableBucket</code> permission to use this operation. </p> </li> <li> <p>If you use this operation with the optional <code>encryptionConfiguration</code> parameter you must have the <code>s3tables:PutTableBucketEncryption</code> permission.</p> </li> <li> <p>If you use this operation with the <code>storageClassConfiguration</code> request parameter, you must have the <code>s3tables:PutTableBucketStorageClass</code> permission.</p> </li> <li> <p>To create a table bucket with tags, you must have the <code>s3tables:TagResource</code> permission in addition to <code>s3tables:CreateTableBucket</code> permission.</p> </li> </ul> </dd> </dl>

        Args:
            name (str): <p>The name for the table bucket.</p>
            encryption_configuration (capo_s3tables.types.encryption_configuration.EncryptionConfiguration, optional): <p>The encryption configuration to use for the table bucket. This configuration specifies the default encryption settings that will be applied to all tables created in this bucket unless overridden at the table level. The configuration includes the encryption algorithm and, if using SSE-KMS, the KMS key to use.</p>
            storage_class_configuration (capo_s3tables.types.storage_class_configuration.StorageClassConfiguration, optional): <p>The default storage class configuration for the table bucket. This configuration will be applied to all new tables created in this bucket unless overridden at the table level. If not specified, the service default storage class will be used.</p>
            tags (dict[str, str], optional): <p>A map of user-defined tags that you would like to apply to the table bucket that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize and control access to resources. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p> <note> <p>You must have the <code>s3tables:TagResource</code> permission in addition to <code>s3tables:CreateTableBucket</code> permisson to create a table bucket with tags.</p> </note>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.create_table_bucket_request.CreateTableBucketRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.create_table_bucket_response.CreateTableBucketResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.create_table_bucket

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.create_table_bucket.async_create_table_bucket(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTableBucket")
        )
        input_: capo_s3tables.types.create_table_bucket_request.CreateTableBucketRequest = {
            "name": name
        }
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if storage_class_configuration is not None:
            input_["storage_class_configuration"] = storage_class_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_table_bucket(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Deletes a table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-delete.html">Deleting a table bucket</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteTableBucket</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_table_bucket_request.DeleteTableBucketRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_table_bucket

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_table_bucket.async_delete_table_bucket(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTableBucket")
        )
        input_: capo_s3tables.types.delete_table_bucket_request.DeleteTableBucketRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_table_bucket_metrics_configuration(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Deletes the metrics configuration for a table bucket.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteTableBucketMetricsConfiguration</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_table_bucket_metrics_configuration_request.DeleteTableBucketMetricsConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_table_bucket_metrics_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_table_bucket_metrics_configuration.async_delete_table_bucket_metrics_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTableBucketMetricsConfiguration")
        )
        input_: capo_s3tables.types.delete_table_bucket_metrics_configuration_request.DeleteTableBucketMetricsConfigurationRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_bucket(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_bucket_response.GetTableBucketResponse":
        """<p>Gets details on a table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-details.html">Viewing details about an Amazon S3 table bucket</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableBucket</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_bucket_request.GetTableBucketRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_bucket_response.GetTableBucketResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_bucket

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_bucket.async_get_table_bucket(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableBucket")
        )
        input_: capo_s3tables.types.get_table_bucket_request.GetTableBucketRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_bucket_maintenance_configuration(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_bucket_maintenance_configuration_response.GetTableBucketMaintenanceConfigurationResponse":
        """<p>Gets details about a maintenance configuration for a given table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html">Amazon S3 table bucket maintenance</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableBucketMaintenanceConfiguration</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket associated with the maintenance configuration.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_bucket_maintenance_configuration_request.GetTableBucketMaintenanceConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_bucket_maintenance_configuration_response.GetTableBucketMaintenanceConfigurationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_bucket_maintenance_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_bucket_maintenance_configuration.async_get_table_bucket_maintenance_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableBucketMaintenanceConfiguration")
        )
        input_: capo_s3tables.types.get_table_bucket_maintenance_configuration_request.GetTableBucketMaintenanceConfigurationRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_bucket_metrics_configuration(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_bucket_metrics_configuration_response.GetTableBucketMetricsConfigurationResponse":
        """<p>Gets the metrics configuration for a table bucket.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableBucketMetricsConfiguration</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_bucket_metrics_configuration_request.GetTableBucketMetricsConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_bucket_metrics_configuration_response.GetTableBucketMetricsConfigurationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_bucket_metrics_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_bucket_metrics_configuration.async_get_table_bucket_metrics_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableBucketMetricsConfiguration")
        )
        input_: capo_s3tables.types.get_table_bucket_metrics_configuration_request.GetTableBucketMetricsConfigurationRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_bucket_storage_class(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_bucket_storage_class_response.GetTableBucketStorageClassResponse":
        """<p>Retrieves the storage class configuration for a specific table. This allows you to view the storage class settings that apply to an individual table, which may differ from the table bucket's default configuration.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableBucketStorageClass</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_bucket_storage_class_request.GetTableBucketStorageClassRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_bucket_storage_class_response.GetTableBucketStorageClassResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_bucket_storage_class

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_bucket_storage_class.async_get_table_bucket_storage_class(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableBucketStorageClass")
        )
        input_: capo_s3tables.types.get_table_bucket_storage_class_request.GetTableBucketStorageClassRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_table_buckets(
        self,
        *,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        prefix: Optional[str] = None,
        continuation_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
        max_buckets: Optional[
            "capo_s3tables.types.list_table_buckets_limit.ListTableBucketsLimit"
        ] = None,
        type: Optional["capo_s3tables.types.table_bucket_type.TableBucketType"] = None,
    ) -> "capo_s3tables.types.list_table_buckets_response.ListTableBucketsResponse":
        """<p>Lists table buckets for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets.html">S3 Table buckets</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:ListTableBuckets</code> permission to use this operation. </p> </dd> </dl>

        Args:
            prefix (str, optional): <p>The prefix of the table buckets.</p>
            continuation_token (str, optional): <p> <code>ContinuationToken</code> indicates to Amazon S3 that the list is being continued on this bucket with a token. <code>ContinuationToken</code> is obfuscated and is not a real key. You can use this <code>ContinuationToken</code> for pagination of the list results.</p>
            max_buckets (int, optional): <p>The maximum number of table buckets to return in the list.</p>
            type (capo_s3tables.types.table_bucket_type.TableBucketType, optional): <p>The type of table buckets to filter by in the list.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.list_table_buckets_request.ListTableBucketsRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.list_table_buckets_response.ListTableBucketsResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.list_table_buckets

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.list_table_buckets.async_list_table_buckets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTableBuckets")
        )
        input_: capo_s3tables.types.list_table_buckets_request.ListTableBucketsRequest = {}
        if prefix is not None:
            input_["prefix"] = prefix
        if continuation_token is not None:
            input_["continuation_token"] = continuation_token
        if max_buckets is not None:
            input_["max_buckets"] = max_buckets
        if type is not None:
            input_["type"] = type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_table_buckets(
        self,
        *,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        prefix: Optional[str] = None,
        continuation_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
        max_buckets: Optional[
            "capo_s3tables.types.list_table_buckets_limit.ListTableBucketsLimit"
        ] = None,
        type: Optional["capo_s3tables.types.table_bucket_type.TableBucketType"] = None,
    ) -> "AsyncIterator[capo_s3tables.types.table_bucket_summary.TableBucketSummary]":
        _token = continuation_token
        while True:
            _response = await self.list_table_buckets(
                config_overrides=config_overrides,
                prefix=prefix,
                continuation_token=_token,
                max_buckets=max_buckets,
                type=type,
            )
            _page = _resolve_path(_response, ("table_buckets",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("continuation_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_table_bucket_maintenance_configuration(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        type: "capo_s3tables.types.table_bucket_maintenance_type.TableBucketMaintenanceType",
        value: "capo_s3tables.types.table_bucket_maintenance_configuration_value.TableBucketMaintenanceConfigurationValue",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Creates a new maintenance configuration or replaces an existing maintenance configuration for a table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html">Amazon S3 table bucket maintenance</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTableBucketMaintenanceConfiguration</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket associated with the maintenance configuration.</p>
            type (capo_s3tables.types.table_bucket_maintenance_type.TableBucketMaintenanceType): <p>The type of the maintenance configuration.</p>
            value (capo_s3tables.types.table_bucket_maintenance_configuration_value.TableBucketMaintenanceConfigurationValue): <p>Defines the values of the maintenance configuration for the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_bucket_maintenance_configuration_request.PutTableBucketMaintenanceConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_bucket_maintenance_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_bucket_maintenance_configuration.async_put_table_bucket_maintenance_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableBucketMaintenanceConfiguration")
        )
        input_: capo_s3tables.types.put_table_bucket_maintenance_configuration_request.PutTableBucketMaintenanceConfigurationRequest = {
            "table_bucket_arn": table_bucket_arn,
            "type": type,
            "value": value,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_bucket_metrics_configuration(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Sets the metrics configuration for a table bucket.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTableBucketMetricsConfiguration</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_bucket_metrics_configuration_request.PutTableBucketMetricsConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_bucket_metrics_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_bucket_metrics_configuration.async_put_table_bucket_metrics_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableBucketMetricsConfiguration")
        )
        input_: capo_s3tables.types.put_table_bucket_metrics_configuration_request.PutTableBucketMetricsConfigurationRequest = {
            "table_bucket_arn": table_bucket_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_bucket_storage_class(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        storage_class_configuration: "capo_s3tables.types.storage_class_configuration.StorageClassConfiguration",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Sets or updates the storage class configuration for a table bucket. This configuration serves as the default storage class for all new tables created in the bucket, allowing you to optimize storage costs at the bucket level.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTableBucketStorageClass</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            storage_class_configuration (capo_s3tables.types.storage_class_configuration.StorageClassConfiguration): <p>The storage class configuration to apply to the table bucket. This configuration will serve as the default for new tables created in this bucket.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_bucket_storage_class_request.PutTableBucketStorageClassRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_bucket_storage_class

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_bucket_storage_class.async_put_table_bucket_storage_class(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableBucketStorageClass")
        )
        input_: capo_s3tables.types.put_table_bucket_storage_class_request.PutTableBucketStorageClassRequest = {
            "table_bucket_arn": table_bucket_arn,
            "storage_class_configuration": storage_class_configuration,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_encryption(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_encryption_response.GetTableEncryptionResponse":
        """<p>Gets the encryption configuration for a table.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableEncryption</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket containing the table.</p>
            namespace (str): <p>The namespace associated with the table.</p>
            name (str): <p>The name of the table.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_encryption_request.GetTableEncryptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_encryption_response.GetTableEncryptionResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_encryption

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_encryption.async_get_table_encryption(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableEncryption")
        )
        input_: capo_s3tables.types.get_table_encryption_request.GetTableEncryptionRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_table_policy(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Deletes a table policy. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html#table-policy-delete">Deleting a table policy</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteTablePolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket that contains the table.</p>
            namespace (str): <p>The namespace associated with the table. </p>
            name (str): <p>The table name.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_table_policy_request.DeleteTablePolicyRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_table_policy

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_table_policy.async_delete_table_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTablePolicy")
        )
        input_: capo_s3tables.types.delete_table_policy_request.DeleteTablePolicyRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_policy(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_policy_response.GetTablePolicyResponse":
        """<p>Gets details about a table policy. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html#table-policy-get">Viewing a table policy</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTablePolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket that contains the table.</p>
            namespace (str): <p>The namespace associated with the table.</p>
            name (str): <p>The name of the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_policy_request.GetTablePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_policy_response.GetTablePolicyResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_policy

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_policy.async_get_table_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTablePolicy")
        )
        input_: capo_s3tables.types.get_table_policy_request.GetTablePolicyRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_policy(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        resource_policy: "capo_s3tables.types.resource_policy.ResourcePolicy",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Creates a new table policy or replaces an existing table policy for a table. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-policy.html#table-policy-add">Adding a table policy</a> in the <i>Amazon Simple Storage Service User Guide</i>. </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTablePolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket that contains the table.</p>
            namespace (str): <p>The namespace associated with the table.</p>
            name (str): <p>The name of the table.</p>
            resource_policy (str): <p>The <code>JSON</code> that defines the policy.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_policy_request.PutTablePolicyRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_policy

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_policy.async_put_table_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTablePolicy")
        )
        input_: capo_s3tables.types.put_table_policy_request.PutTablePolicyRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
            "resource_policy": resource_policy,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_table_replication(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        version_token: str,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Deletes the replication configuration for a specific table. After deletion, new updates to this table will no longer be replicated to destination tables, though existing replicated copies will remain in destination buckets.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteTableReplication</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the table.</p>
            version_token (str): <p>A version token from a previous GetTableReplication call. Use this token to ensure you're deleting the expected version of the configuration.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_table_replication_request.DeleteTableReplicationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_table_replication

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_table_replication.async_delete_table_replication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTableReplication")
        )
        input_: capo_s3tables.types.delete_table_replication_request.DeleteTableReplicationRequest = {
            "table_arn": table_arn,
            "version_token": version_token,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_table_replication(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.disassociate_table_replication_response.DisassociateTableReplicationResponse":
        """<p>Disassociates a replica table from replication, making it a standalone writable table. Any in-progress replication to the table stops, and in-flight commits fail without being committed to the table. Disassociating a table from replication is permanent and can't be reversed.</p> <p>You can only disassociate a replica table. If you call this operation on a table that isn't a replica table, including a table that you have already disassociated, the request fails.</p> <p>After you disassociate a table from replication, you can write to the table as you do any other table. <code>GetTable</code> no longer returns <code>managedByService</code> and <code>managedTableInformation</code> for the table, and <code>ListTables</code> no longer returns <code>managedByService</code> for it. On the source table, <code>GetTableReplicationStatus</code> reports a failure for this destination the next time replication to it is attempted.</p> <p>Disassociating a table from replication doesn't change its maintenance configuration. Review the maintenance settings of the table, such as compaction, after you disassociate it.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DisassociateTableReplication</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the replica table to disassociate from replication.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.disassociate_table_replication_request.DisassociateTableReplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.disassociate_table_replication_response.DisassociateTableReplicationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.disassociate_table_replication

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.disassociate_table_replication.async_disassociate_table_replication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateTableReplication")
        )
        input_: capo_s3tables.types.disassociate_table_replication_request.DisassociateTableReplicationRequest = {
            "table_arn": table_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_replication(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> (
        "capo_s3tables.types.get_table_replication_response.GetTableReplicationResponse"
    ):
        """<p>Retrieves the replication configuration for a specific table.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableReplication</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the table.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_replication_request.GetTableReplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_replication_response.GetTableReplicationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_replication

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_replication.async_get_table_replication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableReplication")
        )
        input_: capo_s3tables.types.get_table_replication_request.GetTableReplicationRequest = {
            "table_arn": table_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_replication_status(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_replication_status_response.GetTableReplicationStatusResponse":
        """<p>Retrieves the replication status for a table, including the status of replication to each destination. This operation provides visibility into replication health and progress.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableReplicationStatus</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_replication_status_request.GetTableReplicationStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_replication_status_response.GetTableReplicationStatusResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_replication_status

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_replication_status.async_get_table_replication_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableReplicationStatus")
        )
        input_: capo_s3tables.types.get_table_replication_status_request.GetTableReplicationStatusRequest = {
            "table_arn": table_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_replication(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        configuration: "capo_s3tables.types.table_replication_configuration.TableReplicationConfiguration",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        version_token: Optional[str] = None,
    ) -> (
        "capo_s3tables.types.put_table_replication_response.PutTableReplicationResponse"
    ):
        """<p>Creates or updates the replication configuration for a specific table. This operation allows you to define table-level replication independently of bucket-level replication, providing granular control over which tables are replicated and where.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:PutTableReplication</code> permission to use this operation. The IAM role specified in the configuration must have permissions to read from the source table and write to all destination tables.</p> </li> <li> <p>You must also have the following permissions:</p> <ul> <li> <p> <code>s3tables:GetTable</code> permission on the source table being replicated.</p> </li> <li> <p> <code>s3tables:CreateTable</code> permission for the destination.</p> </li> <li> <p> <code>s3tables:CreateNamespace</code> permission for the destination.</p> </li> <li> <p> <code>s3tables:GetTableMaintenanceConfig</code> permission for the source table.</p> </li> <li> <p> <code>s3tables:PutTableMaintenanceConfig</code> permission for the destination table.</p> </li> </ul> </li> <li> <p>You must have <code>iam:PassRole</code> permission with condition allowing roles to be passed to <code>replication.s3tables.amazonaws.com</code>.</p> </li> </ul> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the source table.</p>
            version_token (str, optional): <p>A version token from a previous GetTableReplication call. Use this token to ensure you're updating the expected version of the configuration.</p>
            configuration (capo_s3tables.types.table_replication_configuration.TableReplicationConfiguration): <p>The replication configuration to apply to the table, including the IAM role and replication rules.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_replication_request.PutTableReplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.put_table_replication_response.PutTableReplicationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.put_table_replication

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_replication.async_put_table_replication(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableReplication")
        )
        input_: capo_s3tables.types.put_table_replication_request.PutTableReplicationRequest = {
            "table_arn": table_arn,
            "configuration": configuration,
        }
        if version_token is not None:
            input_["version_token"] = version_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def complete_table_migration(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Completes the migration of a table. The table's most recent migration must be in the <code>succeeded</code>, <code>failed</code> or <code>cancelled</code> state. After you complete the migration, you can't sync the table again, and you can write to and maintain the table as you do any other table: compaction starts, and unreferenced file removal follows the table bucket's configuration. You can't undo this operation. Calling it again for the same table returns a <code>ConflictException</code>.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:CompleteTableMigration</code> permission to use this operation.</p> </li> </ul> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the migrated table to complete the migration of.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.complete_table_migration_request.CompleteTableMigrationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.complete_table_migration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.complete_table_migration.async_complete_table_migration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CompleteTableMigration")
        )
        input_: capo_s3tables.types.complete_table_migration_request.CompleteTableMigrationRequest = {
            "table_arn": table_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_table(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        format: "capo_s3tables.types.open_table_format.OpenTableFormat",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        metadata: Optional["capo_s3tables.types.table_metadata.TableMetadata"] = None,
        encryption_configuration: Optional[
            "capo_s3tables.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        storage_class_configuration: Optional[
            "capo_s3tables.types.storage_class_configuration.StorageClassConfiguration"
        ] = None,
        tags: Optional["capo_s3tables.types.tags.Tags"] = None,
    ) -> "capo_s3tables.types.create_table_response.CreateTableResponse":
        """<p>Creates a new table associated with the given namespace in a table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-create.html">Creating an Amazon S3 table</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:CreateTable</code> permission to use this operation. </p> </li> <li> <p>If you use this operation with the optional <code>metadata</code> request parameter you must have the <code>s3tables:PutTableData</code> permission. </p> </li> <li> <p>If you use this operation with the optional <code>encryptionConfiguration</code> request parameter you must have the <code>s3tables:PutTableEncryption</code> permission. </p> </li> <li> <p>If you use this operation with the <code>storageClassConfiguration</code> request parameter, you must have the <code>s3tables:PutTableStorageClass</code> permission.</p> </li> <li> <p>To create a table with tags, you must have the <code>s3tables:TagResource</code> permission in addition to <code>s3tables:CreateTable</code> permission.</p> </li> </ul> <note> <p>Additionally, If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html">Permissions requirements for S3 Tables SSE-KMS encryption</a>. </p> </note> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket to create the table in.</p>
            namespace (str): <p>The namespace to associated with the table.</p>
            name (str): <p>The name for the table.</p>
            format (capo_s3tables.types.open_table_format.OpenTableFormat): <p>The format for the table.</p>
            metadata (capo_s3tables.types.table_metadata.TableMetadata, optional): <p>The metadata for the table.</p>
            encryption_configuration (capo_s3tables.types.encryption_configuration.EncryptionConfiguration, optional): <p>The encryption configuration to use for the table. This configuration specifies the encryption algorithm and, if using SSE-KMS, the KMS key to use for encrypting the table. </p> <note> <p>If you choose SSE-KMS encryption you must grant the S3 Tables maintenance principal access to your KMS key. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html">Permissions requirements for S3 Tables SSE-KMS encryption</a>.</p> </note>
            storage_class_configuration (capo_s3tables.types.storage_class_configuration.StorageClassConfiguration, optional): <p>The storage class configuration for the table. If not specified, the table inherits the storage class configuration from its table bucket. Specify this parameter to override the bucket's default storage class for this table.</p>
            tags (dict[str, str], optional): <p>A map of user-defined tags that you would like to apply to the table that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs for, and control access to resources. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p> <note> <p>You must have the <code>s3tables:TagResource</code> permission in addition to <code>s3tables:CreateTable</code> permission to create a table with tags.</p> </note>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.create_table_request.CreateTableRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.create_table_response.CreateTableResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.create_table

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.create_table.async_create_table(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTable")
        )
        input_: capo_s3tables.types.create_table_request.CreateTableRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
            "format": format,
        }
        if metadata is not None:
            input_["metadata"] = metadata
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if storage_class_configuration is not None:
            input_["storage_class_configuration"] = storage_class_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_table(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        version_token: Optional[
            "capo_s3tables.types.version_token.VersionToken"
        ] = None,
    ) -> None:
        """<p>Deletes a table. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-delete.html">Deleting an Amazon S3 table</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:DeleteTable</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket that contains the table.</p>
            namespace (str): <p>The namespace associated with the table.</p>
            name (str): <p>The name of the table.</p>
            version_token (str, optional): <p>The version token of the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.delete_table_request.DeleteTableRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_table

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.delete_table.async_delete_table(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTable")
        )
        input_: capo_s3tables.types.delete_table_request.DeleteTableRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }
        if version_token is not None:
            input_["version_token"] = version_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_channel(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        channel_id: Optional["capo_s3tables.types.channel_id.ChannelId"] = None,
    ) -> "capo_s3tables.types.get_channel_response.GetChannelResponse":
        """<p>Gets the current state of a table's channel in Amazon S3 Tables.</p> <p>The operation returns the following information about the channel:</p> <ul> <li> <p>The state of the channel</p> </li> <li> <p>The approximate number of rows that the channel has buffered and not yet committed to the table</p> </li> <li> <p>An error code and a message that describe the error, if an error blocks commits</p> </li> </ul> <p>The default channel is created the first time that <code>PutRows</code> writes to the table. Until then, <code>GetChannel</code> fails with a <code>NotFoundException</code> error.</p> <dl> <dt>Permissions</dt> <dd> <p>To use this operation, you must have the <code>s3tables:GetChannel</code> permission on the table.</p> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the table that the channel belongs to.</p>
            channel_id (str, optional): <p>The identifier of the channel whose state you want to get. If you don't specify a channel, the operation uses <code>default</code>. Only <code>default</code> is supported.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_channel_request.GetChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_channel_response.GetChannelResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_channel

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_channel.async_get_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetChannel")
        )
        input_: capo_s3tables.types.get_channel_request.GetChannelRequest = {
            "table_arn": table_arn
        }
        if channel_id is not None:
            input_["channel_id"] = channel_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table(
        self,
        *,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        table_bucket_arn: Optional[
            "capo_s3tables.types.table_bucket_arn.TableBucketARN"
        ] = None,
        namespace: Optional["capo_s3tables.types.namespace_name.NamespaceName"] = None,
        name: Optional["capo_s3tables.types.table_name.TableName"] = None,
        table_arn: Optional["capo_s3tables.types.table_arn.TableARN"] = None,
    ) -> "capo_s3tables.types.get_table_response.GetTableResponse":
        """<p>Gets details about a table. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-tables.html">S3 Tables</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTable</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str, optional): <p>The Amazon Resource Name (ARN) of the table bucket associated with the table.</p>
            namespace (str, optional): <p>The name of the namespace the table is associated with.</p>
            name (str, optional): <p>The name of the table.</p>
            table_arn (str, optional): <p>The Amazon Resource Name (ARN) of the table.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_request.GetTableRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_response.GetTableResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table.async_get_table(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTable")
        )
        input_: capo_s3tables.types.get_table_request.GetTableRequest = {}
        if table_bucket_arn is not None:
            input_["table_bucket_arn"] = table_bucket_arn
        if namespace is not None:
            input_["namespace"] = namespace
        if name is not None:
            input_["name"] = name
        if table_arn is not None:
            input_["table_arn"] = table_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_maintenance_configuration(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_maintenance_configuration_response.GetTableMaintenanceConfigurationResponse":
        """<p>Gets details about the maintenance configuration of a table. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html">S3 Tables maintenance</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:GetTableMaintenanceConfiguration</code> permission to use this operation. </p> </li> <li> <p>You must have the <code>s3tables:GetTableData</code> permission to use set the compaction strategy to <code>sort</code> or <code>zorder</code>.</p> </li> </ul> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            namespace (str): <p>The namespace associated with the table.</p>
            name (str): <p>The name of the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_maintenance_configuration_request.GetTableMaintenanceConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_maintenance_configuration_response.GetTableMaintenanceConfigurationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_maintenance_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_maintenance_configuration.async_get_table_maintenance_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableMaintenanceConfiguration")
        )
        input_: capo_s3tables.types.get_table_maintenance_configuration_request.GetTableMaintenanceConfigurationRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_maintenance_job_status(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_maintenance_job_status_response.GetTableMaintenanceJobStatusResponse":
        """<p>Gets the status of a maintenance job for a table. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html">S3 Tables maintenance</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableMaintenanceJobStatus</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            namespace (str): <p>The name of the namespace the table is associated with. </p>
            name (str): <p>The name of the table containing the maintenance job status you want to check.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_maintenance_job_status_request.GetTableMaintenanceJobStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_maintenance_job_status_response.GetTableMaintenanceJobStatusResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_maintenance_job_status

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_maintenance_job_status.async_get_table_maintenance_job_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableMaintenanceJobStatus")
        )
        input_: capo_s3tables.types.get_table_maintenance_job_status_request.GetTableMaintenanceJobStatusRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_metadata_location(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_metadata_location_response.GetTableMetadataLocationResponse":
        """<p>Gets the location of the table metadata.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableMetadataLocation</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket.</p>
            namespace (str): <p>The namespace of the table.</p>
            name (str): <p>The name of the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_metadata_location_request.GetTableMetadataLocationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_metadata_location_response.GetTableMetadataLocationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_metadata_location

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_metadata_location.async_get_table_metadata_location(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableMetadataLocation")
        )
        input_: capo_s3tables.types.get_table_metadata_location_request.GetTableMetadataLocationRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_migration(
        self,
        *,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        migration_id: Optional["capo_s3tables.types.migration_id.MigrationId"] = None,
        table_arn: Optional["capo_s3tables.types.table_arn.TableARN"] = None,
    ) -> "capo_s3tables.types.get_table_migration_response.GetTableMigrationResponse":
        """<p>Gets the details of a migration, including its state, the reason it failed, its statistics and the location of its reports. Identify the migration by its <code>migrationId</code>, or specify the <code>tableARN</code> of a destination table to get that table's most recent migration.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:GetTableMigration</code> permission to use this operation.</p> </li> </ul> </dd> </dl>

        Args:
            migration_id (str, optional): <p>The ID of the migration to get. Specify either <code>migrationId</code> or <code>tableARN</code>, not both.</p>
            table_arn (str, optional): <p>The Amazon Resource Name (ARN) of the destination table. Gets the table's most recent migration. Specify either <code>tableARN</code> or <code>migrationId</code>, not both.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_migration_request.GetTableMigrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_migration_response.GetTableMigrationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_migration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_migration.async_get_table_migration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableMigration")
        )
        input_: capo_s3tables.types.get_table_migration_request.GetTableMigrationRequest = {}
        if migration_id is not None:
            input_["migration_id"] = migration_id
        if table_arn is not None:
            input_["table_arn"] = table_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_record_expiration_configuration(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_record_expiration_configuration_response.GetTableRecordExpirationConfigurationResponse":
        """<p>Retrieves the expiration configuration settings for records in a table, and the status of the configuration. If the status of the configuration is <code>enabled</code>, records expire and are automatically removed from the table after the specified number of days.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableRecordExpirationConfiguration</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.method_not_allowed_exception.MethodNotAllowedException: <p>The requested operation is not allowed on this resource. This may occur when attempting to modify a resource that is managed by a service or has restrictions that prevent the operation.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_record_expiration_configuration_request.GetTableRecordExpirationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_record_expiration_configuration_response.GetTableRecordExpirationConfigurationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_record_expiration_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_record_expiration_configuration.async_get_table_record_expiration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableRecordExpirationConfiguration")
        )
        input_: capo_s3tables.types.get_table_record_expiration_configuration_request.GetTableRecordExpirationConfigurationRequest = {
            "table_arn": table_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_record_expiration_job_status(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_record_expiration_job_status_response.GetTableRecordExpirationJobStatusResponse":
        """<p>Retrieves the status, metrics, and details of the latest record expiration job for a table. This includes when the job ran, and whether it succeeded or failed. If the job ran successfully, this also includes statistics about the records that were removed.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableRecordExpirationJobStatus</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.method_not_allowed_exception.MethodNotAllowedException: <p>The requested operation is not allowed on this resource. This may occur when attempting to modify a resource that is managed by a service or has restrictions that prevent the operation.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_record_expiration_job_status_request.GetTableRecordExpirationJobStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_record_expiration_job_status_response.GetTableRecordExpirationJobStatusResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_record_expiration_job_status

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_record_expiration_job_status.async_get_table_record_expiration_job_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableRecordExpirationJobStatus")
        )
        input_: capo_s3tables.types.get_table_record_expiration_job_status_request.GetTableRecordExpirationJobStatusRequest = {
            "table_arn": table_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_table_storage_class(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.get_table_storage_class_response.GetTableStorageClassResponse":
        """<p>Retrieves the storage class configuration for a specific table. This allows you to view the storage class settings that apply to an individual table, which may differ from the table bucket's default configuration.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:GetTableStorageClass</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket that contains the table.</p>
            namespace (str): <p>The namespace associated with the table.</p>
            name (str): <p>The name of the table.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.get_table_storage_class_request.GetTableStorageClassRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.get_table_storage_class_response.GetTableStorageClassResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_table_storage_class

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.get_table_storage_class.async_get_table_storage_class(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTableStorageClass")
        )
        input_: capo_s3tables.types.get_table_storage_class_request.GetTableStorageClassRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_table_migrations(
        self,
        *,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        table_bucket_arn: Optional[
            "capo_s3tables.types.table_bucket_arn.TableBucketARN"
        ] = None,
        namespace: Optional["capo_s3tables.types.namespace_name.NamespaceName"] = None,
        name: Optional["capo_s3tables.types.table_name.TableName"] = None,
        table_arn: Optional["capo_s3tables.types.table_arn.TableARN"] = None,
        state: Optional["capo_s3tables.types.migration_state.MigrationState"] = None,
        has_valid_plan: Optional[bool] = None,
        max_results: Optional[
            "capo_s3tables.types.list_table_migrations_limit.ListTableMigrationsLimit"
        ] = None,
        next_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
    ) -> (
        "capo_s3tables.types.list_table_migrations_response.ListTableMigrationsResponse"
    ):
        """<p>Lists the migrations whose destination is in a table bucket, a namespace or a table. Specify a <code>tableBucketARN</code> to list the migrations into a table bucket, and add a <code>namespace</code>, or a <code>namespace</code> and a <code>name</code>, to narrow the list. Or specify a <code>tableARN</code> to list the migrations into a table.</p> <p>Migrations are listed newest first. Results are paginated: use <code>maxResults</code> to set the page size, and pass the <code>nextToken</code> from a response to retrieve the next page of results. A page can contain fewer migrations than <code>maxResults</code>, or none, and still return a <code>nextToken</code>. Continue until a response has no <code>nextToken</code>.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:ListTableMigrations</code> permission to use this operation.</p> </li> </ul> </dd> </dl>

        Args:
            table_bucket_arn (str, optional): <p>The Amazon Resource Name (ARN) of the table bucket to list migrations for.</p>
            namespace (str, optional): <p>The namespace to list migrations for. Requires <code>tableBucketARN</code>.</p>
            name (str, optional): <p>The name of the table to list migrations for. Requires <code>tableBucketARN</code> and <code>namespace</code>.</p>
            table_arn (str, optional): <p>The Amazon Resource Name (ARN) of the table to list migrations for. The list includes the migrations into this table. To also list migrations into an earlier table of the same name, specify <code>tableBucketARN</code>, <code>namespace</code> and <code>name</code> instead. Specify either <code>tableARN</code> or <code>tableBucketARN</code>, not both.</p>
            state (capo_s3tables.types.migration_state.MigrationState, optional): <p>The state to filter the list by. For the valid values, see the <code>state</code> member of <code>GetTableMigration</code>.</p>
            has_valid_plan (bool, optional): <p>The <code>hasValidPlan</code> value to filter the list by. Whichever value you specify, <code>ListTableMigrations</code> lists a migration only after planning records a result.</p>
            max_results (int, optional): <p>The maximum number of migrations to return, from 1 to 1,000. If you don't specify a value, the default is 100.</p>
            next_token (str, optional): <p>The <code>nextToken</code> from a previous response, to get the next page of results.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.list_table_migrations_request.ListTableMigrationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.list_table_migrations_response.ListTableMigrationsResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.list_table_migrations

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.list_table_migrations.async_list_table_migrations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTableMigrations")
        )
        input_: capo_s3tables.types.list_table_migrations_request.ListTableMigrationsRequest = {}
        if table_bucket_arn is not None:
            input_["table_bucket_arn"] = table_bucket_arn
        if namespace is not None:
            input_["namespace"] = namespace
        if name is not None:
            input_["name"] = name
        if table_arn is not None:
            input_["table_arn"] = table_arn
        if state is not None:
            input_["state"] = state
        if has_valid_plan is not None:
            input_["has_valid_plan"] = has_valid_plan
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

    async def iter_list_table_migrations(
        self,
        *,
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        table_bucket_arn: Optional[
            "capo_s3tables.types.table_bucket_arn.TableBucketARN"
        ] = None,
        namespace: Optional["capo_s3tables.types.namespace_name.NamespaceName"] = None,
        name: Optional["capo_s3tables.types.table_name.TableName"] = None,
        table_arn: Optional["capo_s3tables.types.table_arn.TableARN"] = None,
        state: Optional["capo_s3tables.types.migration_state.MigrationState"] = None,
        has_valid_plan: Optional[bool] = None,
        max_results: Optional[
            "capo_s3tables.types.list_table_migrations_limit.ListTableMigrationsLimit"
        ] = None,
        next_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_s3tables.types.migration_summary.MigrationSummary]":
        _token = next_token
        while True:
            _response = await self.list_table_migrations(
                config_overrides=config_overrides,
                table_bucket_arn=table_bucket_arn,
                namespace=namespace,
                name=name,
                table_arn=table_arn,
                state=state,
                has_valid_plan=has_valid_plan,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("migrations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tables(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        namespace: Optional["capo_s3tables.types.namespace_name.NamespaceName"] = None,
        prefix: Optional[str] = None,
        continuation_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
        max_tables: Optional[
            "capo_s3tables.types.list_tables_limit.ListTablesLimit"
        ] = None,
    ) -> "capo_s3tables.types.list_tables_response.ListTablesResponse":
        """<p>List tables in the given table bucket. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-tables.html">S3 Tables</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:ListTables</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon resource Name (ARN) of the table bucket.</p>
            namespace (str, optional): <p>The namespace of the tables.</p>
            prefix (str, optional): <p>The prefix of the tables.</p>
            continuation_token (str, optional): <p> <code>ContinuationToken</code> indicates to Amazon S3 that the list is being continued on this bucket with a token. <code>ContinuationToken</code> is obfuscated and is not a real key. You can use this <code>ContinuationToken</code> for pagination of the list results.</p>
            max_tables (int, optional): <p>The maximum number of tables to return.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.list_tables_request.ListTablesRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.list_tables_response.ListTablesResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.list_tables

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.list_tables.async_list_tables(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTables")
        )
        input_: capo_s3tables.types.list_tables_request.ListTablesRequest = {
            "table_bucket_arn": table_bucket_arn
        }
        if namespace is not None:
            input_["namespace"] = namespace
        if prefix is not None:
            input_["prefix"] = prefix
        if continuation_token is not None:
            input_["continuation_token"] = continuation_token
        if max_tables is not None:
            input_["max_tables"] = max_tables

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_tables(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        namespace: Optional["capo_s3tables.types.namespace_name.NamespaceName"] = None,
        prefix: Optional[str] = None,
        continuation_token: Optional["capo_s3tables.types.next_token.NextToken"] = None,
        max_tables: Optional[
            "capo_s3tables.types.list_tables_limit.ListTablesLimit"
        ] = None,
    ) -> "AsyncIterator[capo_s3tables.types.table_summary.TableSummary]":
        _token = continuation_token
        while True:
            _response = await self.list_tables(
                config_overrides=config_overrides,
                table_bucket_arn=table_bucket_arn,
                namespace=namespace,
                prefix=prefix,
                continuation_token=_token,
                max_tables=max_tables,
            )
            _page = _resolve_path(_response, ("tables",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("continuation_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_rows(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        payload: bytes,
        payload_format: "capo_s3tables.types.payload_format.PayloadFormat",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        channel_id: Optional["capo_s3tables.types.channel_id.ChannelId"] = None,
        checksum_algorithm: Optional[
            "capo_s3tables.types.checksum_algorithm.ChecksumAlgorithm"
        ] = None,
    ) -> "capo_s3tables.types.put_rows_response.PutRowsResponse":
        """<p>The <code>PutRows</code> operation writes rows to a channel of a table in Amazon S3 Tables, so that you can stream data into the table.</p> <p>The following limits apply to each request:</p> <ul> <li> <p>The maximum payload size is 50 MiB (52,428,800 bytes). If the payload is larger, the request fails with a <code>BadRequestException</code> error.</p> </li> <li> <p>The maximum number of rows in a payload is 100,000. If the payload contains more rows, the request fails with a <code>BadRequestException</code> error.</p> </li> <li> <p>Only the <code>default</code> channel is supported. If you specify any other <code>channelId</code>, the request fails with a <code>BadRequestException</code> error.</p> </li> </ul> <p>You can gzip-compress the request body and set <code>Content-Encoding: gzip</code>. The 50 MiB limit applies to the request body and, if the body is compressed, also to the decompressed body. The data decoded from the payload is also limited to 50 MiB.</p> <p>To send Avro, set <code>payloadFormat</code> to <code>AVRO</code>. The payload of each request must be a single Apache Avro Object Container File (OCF) with at least one row. To write more files, send a separate request for each one. Each field of the writer schema must match a column of the table. The row limit counts the rows in the file.</p> <dl> <dt>Permissions</dt> <dd> <p>To use this operation, you must have all of the following permissions on the table. Amazon S3 Tables doesn't have a separate <code>s3tables:PutRows</code> permission.</p> <ul> <li> <p> <code>s3tables:GetTableData</code> </p> </li> <li> <p> <code>s3tables:PutTableData</code> </p> </li> <li> <p> <code>s3tables:GetTableMetadataLocation</code> </p> </li> <li> <p> <code>s3tables:UpdateTableMetadataLocation</code> </p> </li> </ul> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the table to write rows to.</p>
            channel_id (str, optional): <p>The identifier of the channel to write rows to. If you don't specify a channel, the operation uses <code>default</code>. Only <code>default</code> is supported.</p>
            payload (bytes): <p>The rows to write, encoded in the format that you specify in <code>payloadFormat</code>. The maximum payload size is 50 MiB (52,428,800 bytes), and the maximum number of rows is 100,000.</p>
            payload_format (capo_s3tables.types.payload_format.PayloadFormat): <p>Specifies the format of the rows in <code>payload</code>. The following values are valid:</p> <ul> <li> <p> <code>JSON</code> – Newline-delimited JSON: each row is one JSON object on its own line.</p> </li> <li> <p> <code>AVRO</code> – Apache Avro data in the Object Container File (OCF) format. Other Avro encodings, such as single-object encoding or Avro data without the container, aren't accepted. Each field of the writer schema must match a column of the table.</p> </li> </ul>
            checksum_algorithm (capo_s3tables.types.checksum_algorithm.ChecksumAlgorithm, optional): <p>(Optional) The algorithm to use to calculate the checksum of the payload. Each <code>PutRows</code> request must include a payload checksum. If you use an AWS SDK, the SDK calculates the checksum for you. If the checksum doesn't match the payload, the request fails with a <code>BadRequestException</code> error.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request failed because the service is temporarily unavailable. Retry your request.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_rows_request.PutRowsRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.put_rows_response.PutRowsResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.put_rows

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_rows.async_put_rows(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutRows")
        )
        input_: capo_s3tables.types.put_rows_request.PutRowsRequest = {
            "table_arn": table_arn,
            "payload": payload,
            "payload_format": payload_format,
        }
        if channel_id is not None:
            input_["channel_id"] = channel_id
        if checksum_algorithm is not None:
            input_["checksum_algorithm"] = checksum_algorithm

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_maintenance_configuration(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        type: "capo_s3tables.types.table_maintenance_type.TableMaintenanceType",
        value: "capo_s3tables.types.table_maintenance_configuration_value.TableMaintenanceConfigurationValue",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Creates a new maintenance configuration or replaces an existing maintenance configuration for a table. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html">S3 Tables maintenance</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTableMaintenanceConfiguration</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table associated with the maintenance configuration.</p>
            namespace (str): <p>The namespace of the table.</p>
            name (str): <p>The name of the table.</p>
            type (capo_s3tables.types.table_maintenance_type.TableMaintenanceType): <p>The type of the maintenance configuration.</p>
            value (capo_s3tables.types.table_maintenance_configuration_value.TableMaintenanceConfigurationValue): <p>Defines the values of the maintenance configuration for the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_maintenance_configuration_request.PutTableMaintenanceConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_maintenance_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_maintenance_configuration.async_put_table_maintenance_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableMaintenanceConfiguration")
        )
        input_: capo_s3tables.types.put_table_maintenance_configuration_request.PutTableMaintenanceConfigurationRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
            "type": type,
            "value": value,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_table_record_expiration_configuration(
        self,
        *,
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        value: "capo_s3tables.types.table_record_expiration_configuration_value.TableRecordExpirationConfigurationValue",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> None:
        """<p>Creates or updates the expiration configuration settings for records in a table, including the status of the configuration. If you enable record expiration for a table, records expire and are automatically removed from the table after the number of days that you specify.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:PutTableRecordExpirationConfiguration</code> permission to use this operation.</p> </dd> </dl>

        Args:
            table_arn (str): <p>The Amazon Resource Name (ARN) of the table.</p>
            value (capo_s3tables.types.table_record_expiration_configuration_value.TableRecordExpirationConfigurationValue): <p>The record expiration configuration to apply to the table, including the status (<code>enabled</code> or <code>disabled</code>) and retention period in days.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.method_not_allowed_exception.MethodNotAllowedException: <p>The requested operation is not allowed on this resource. This may occur when attempting to modify a resource that is managed by a service or has restrictions that prevent the operation.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.put_table_record_expiration_configuration_request.PutTableRecordExpirationConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.put_table_record_expiration_configuration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.put_table_record_expiration_configuration.async_put_table_record_expiration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTableRecordExpirationConfiguration")
        )
        input_: capo_s3tables.types.put_table_record_expiration_configuration_request.PutTableRecordExpirationConfigurationRequest = {
            "table_arn": table_arn,
            "value": value,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def rename_table(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        new_namespace_name: Optional[
            "capo_s3tables.types.namespace_name.NamespaceName"
        ] = None,
        new_name: Optional["capo_s3tables.types.table_name.TableName"] = None,
        version_token: Optional[
            "capo_s3tables.types.version_token.VersionToken"
        ] = None,
    ) -> None:
        """<p>Renames a table or a namespace. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-tables.html">S3 Tables</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:RenameTable</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket. </p>
            namespace (str): <p>The namespace associated with the table. </p>
            name (str): <p>The current name of the table.</p>
            new_namespace_name (str, optional): <p>The new name for the namespace.</p>
            new_name (str, optional): <p>The new name for the table.</p>
            version_token (str, optional): <p>The version token of the table.</p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.rename_table_request.RenameTableRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.rename_table

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.rename_table.async_rename_table(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RenameTable")
        )
        input_: capo_s3tables.types.rename_table_request.RenameTableRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
        }
        if new_namespace_name is not None:
            input_["new_namespace_name"] = new_namespace_name
        if new_name is not None:
            input_["new_name"] = new_name
        if version_token is not None:
            input_["version_token"] = version_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_table_migration(
        self,
        *,
        role_arn: "capo_s3tables.types.role_arn.RoleArn",
        destination_table: "capo_s3tables.types.destination_table.DestinationTable",
        source_type: "capo_s3tables.types.migration_source_type.MigrationSourceType",
        source: "capo_s3tables.types.source_configuration.SourceConfiguration",
        migration_output: "capo_s3tables.types.migration_output_configuration.MigrationOutputConfiguration",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        data_migration: Optional[
            "capo_s3tables.types.data_migration_settings.DataMigrationSettings"
        ] = None,
        review_migration_plan: Optional[bool] = None,
    ) -> (
        "capo_s3tables.types.start_table_migration_response.StartTableMigrationResponse"
    ):
        """<p>Starts migrating an Amazon Web Services Glue Data Catalog table into a new table in a table bucket. The migration runs asynchronously: this operation returns the migration ID and its initial state, and you track progress with <code>GetTableMigration</code>.</p> <p>The namespace must already exist. If a table with the specified name already exists, the request fails with a <code>ConflictException</code>. The request has no client token. If a request times out, call <code>ListTableMigrations</code> to check whether the migration started before you retry.</p> <p>The migration creates the table during planning and commits data to it as it runs. Until you call <code>CompleteTableMigration</code>, you can read the table, but you can't write to it. If the migration fails or is cancelled, the table and the data already committed to it remain.</p> <p>The migration first checks the source and the destination, and writes the table compatibility and object compatibility reports to the bucket that you specify in <code>migrationOutput</code>. If you set <code>reviewMigrationPlan</code> to <code>true</code>, the migration waits in the <code>pendingReview</code> state so that you can review the reports, and continues only when you call <code>UpdateTableMigration</code> with <code>requestedState</code> set to <code>queued</code>. Otherwise, it continues to migrate the data, and writes the object migration report when the migration ends. If planning fails, the migration writes no object migration report.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:StartTableMigration</code> permission to use this operation.</p> </li> <li> <p>You must have the <code>iam:PassRole</code> permission on the role that you specify in <code>roleARN</code>, with a condition that allows passing it to <code>migration.s3tables.amazonaws.com</code>. Set the <code>iam:AssociatedResourceArn</code> condition key to the table bucket ARN.</p> </li> <li> <p>If <code>destinationTable</code> specifies SSE-KMS encryption, you must have the <code>kms:DescribeKey</code> and <code>kms:GenerateDataKey</code> permissions on the KMS key. You must also grant the S3 Tables maintenance principal access to the key. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html">Permissions requirements for S3 Tables SSE-KMS encryption</a>.</p> </li> </ul> </dd> </dl>

        Args:
            role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role that the migration uses to read the source table and its data and to write the destination table and the reports. The role must be in your account, and its trust policy must allow <code>migration.s3tables.amazonaws.com</code> to assume it. You can limit the trust policy to the destination table bucket with the <code>aws:SourceArn</code> and <code>aws:SourceAccount</code> condition keys.</p>
            destination_table (capo_s3tables.types.destination_table.DestinationTable): <p>The table to create and migrate the source into.</p>
            source_type (capo_s3tables.types.migration_source_type.MigrationSourceType): <p>The type of the source. It must match the member that you set in <code>source</code>.</p>
            source (capo_s3tables.types.source_configuration.SourceConfiguration): <p>The source table to migrate.</p>
            data_migration (capo_s3tables.types.data_migration_settings.DataMigrationSettings, optional): <p>The maintenance settings and migration policies for the destination table.</p>
            review_migration_plan (bool, optional): <p>Specifies whether the migration waits in the <code>pendingReview</code> state, so that you can review the compatibility reports before it migrates any data. Valid values:</p> <ul> <li> <p> <code>true</code> - The migration waits in <code>pendingReview</code> until you call <code>UpdateTableMigration</code> with <code>requestedState</code> set to <code>queued</code>. If you don't continue or cancel the migration within 30 days, the migration fails with <code>internalError</code>.</p> </li> <li> <p> <code>false</code> - The migration continues without waiting for review. This is the default.</p> </li> </ul>
            migration_output (capo_s3tables.types.migration_output_configuration.MigrationOutputConfiguration): <p>The bucket and prefixes that the migration writes its reports to. The bucket must be a general purpose bucket in your account and in the same Region as the table bucket, and the migration role must be able to write objects to it. Otherwise, the migration fails when it writes its first report.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.start_table_migration_request.StartTableMigrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.start_table_migration_response.StartTableMigrationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.start_table_migration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.start_table_migration.async_start_table_migration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartTableMigration")
        )
        input_: capo_s3tables.types.start_table_migration_request.StartTableMigrationRequest = {
            "role_arn": role_arn,
            "destination_table": destination_table,
            "source_type": source_type,
            "source": source,
            "migration_output": migration_output,
        }
        if data_migration is not None:
            input_["data_migration"] = data_migration
        if review_migration_plan is not None:
            input_["review_migration_plan"] = review_migration_plan

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def sync_table_migration(
        self,
        *,
        role_arn: "capo_s3tables.types.role_arn.RoleArn",
        table_arn: "capo_s3tables.types.table_arn.TableARN",
        migration_output: "capo_s3tables.types.migration_output_configuration.MigrationOutputConfiguration",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        review_migration_plan: Optional[bool] = None,
    ) -> "capo_s3tables.types.sync_table_migration_response.SyncTableMigrationResponse":
        """<p>Migrates the changes in the source table since the previous start or sync, such as added and deleted source objects, into the destination table. The sync runs asynchronously: this operation returns the migration ID of the sync and its initial state, and you track progress with <code>GetTableMigration</code>.</p> <p>A sync uses the source, destination, and data migration settings of the table's migration, and plans the work and writes its reports in the same way as <code>StartTableMigration</code>. You can sync after a start or sync that succeeded, failed, or was cancelled, if an earlier start or sync of the table has a valid plan (<code>hasValidPlan</code>). You can't sync a table while a start or sync is in progress for it, and you can sync a table until you call <code>CompleteTableMigration</code> for it.</p> <p>If you overwrite a source object after an earlier migration migrated it, the sync fails. If no earlier start or sync of the table has a valid plan, you can't sync the table. To migrate it again, delete the destination table and start a new migration.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:SyncTableMigration</code> permission to use this operation.</p> </li> <li> <p>You must have the <code>iam:PassRole</code> permission on the role that you specify in <code>roleARN</code>, with a condition that allows passing it to <code>migration.s3tables.amazonaws.com</code>. Set the <code>iam:AssociatedResourceArn</code> condition key to the table ARN.</p> </li> </ul> </dd> </dl>

        Args:
            role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role that the sync uses to read the source table and its data and to write the destination table and the reports. The role must be in your account, and its trust policy must allow <code>migration.s3tables.amazonaws.com</code> to assume it. You can limit the trust policy to the destination table bucket with the <code>aws:SourceArn</code> and <code>aws:SourceAccount</code> condition keys.</p>
            table_arn (str): <p>The Amazon Resource Name (ARN) of the destination table to sync. The table must have a migration, and you must not have called <code>CompleteTableMigration</code> for it.</p>
            review_migration_plan (bool, optional): <p>Specifies whether the sync waits in the <code>pendingReview</code> state, so that you can review the compatibility reports before it migrates any data. Valid values:</p> <ul> <li> <p> <code>true</code> - The sync waits in <code>pendingReview</code> until you call <code>UpdateTableMigration</code> with <code>requestedState</code> set to <code>queued</code>. If you don't continue or cancel the sync within 30 days, the sync fails with <code>internalError</code>.</p> </li> <li> <p> <code>false</code> - The sync continues without waiting for review. This is the default.</p> </li> </ul>
            migration_output (capo_s3tables.types.migration_output_configuration.MigrationOutputConfiguration): <p>The bucket and prefixes that the sync writes its reports to. The bucket must be a general purpose bucket in your account and in the same Region as the table bucket, and the migration role must be able to write objects to it. Otherwise, the migration fails when it writes its first report.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.sync_table_migration_request.SyncTableMigrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.sync_table_migration_response.SyncTableMigrationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.sync_table_migration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.sync_table_migration.async_sync_table_migration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SyncTableMigration")
        )
        input_: capo_s3tables.types.sync_table_migration_request.SyncTableMigrationRequest = {
            "role_arn": role_arn,
            "table_arn": table_arn,
            "migration_output": migration_output,
        }
        if review_migration_plan is not None:
            input_["review_migration_plan"] = review_migration_plan

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_table_metadata_location(
        self,
        *,
        table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN",
        namespace: "capo_s3tables.types.namespace_name.NamespaceName",
        name: "capo_s3tables.types.table_name.TableName",
        version_token: "capo_s3tables.types.version_token.VersionToken",
        metadata_location: "capo_s3tables.types.metadata_location.MetadataLocation",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
    ) -> "capo_s3tables.types.update_table_metadata_location_response.UpdateTableMetadataLocationResponse":
        """<p>Updates the metadata location for a table. The metadata location of a table must be an S3 URI that begins with the table's warehouse location. The metadata location for an Apache Iceberg table must end with <code>.metadata.json</code>, or if the metadata file is Gzip-compressed, <code>.metadata.json.gz</code>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3tables:UpdateTableMetadataLocation</code> permission to use this operation. </p> </dd> </dl>

        Args:
            table_bucket_arn (str): <p>The Amazon Resource Name (ARN) of the table bucket. </p>
            namespace (str): <p>The namespace of the table.</p>
            name (str): <p>The name of the table.</p>
            version_token (str): <p>The version token of the table. </p>
            metadata_location (str): <p>The new metadata location for the table. </p>

        Raises:
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.update_table_metadata_location_request.UpdateTableMetadataLocationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.update_table_metadata_location_response.UpdateTableMetadataLocationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.update_table_metadata_location

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.update_table_metadata_location.async_update_table_metadata_location(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTableMetadataLocation")
        )
        input_: capo_s3tables.types.update_table_metadata_location_request.UpdateTableMetadataLocationRequest = {
            "table_bucket_arn": table_bucket_arn,
            "namespace": namespace,
            "name": name,
            "version_token": version_token,
            "metadata_location": metadata_location,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_table_migration(
        self,
        *,
        requested_state: "capo_s3tables.types.migration_requested_state.MigrationRequestedState",
        config_overrides: Optional[AsyncS3TablesClientConfig] = None,
        table_arn: Optional["capo_s3tables.types.table_arn.TableARN"] = None,
        migration_id: Optional["capo_s3tables.types.migration_id.MigrationId"] = None,
        update_description: Optional[str] = None,
    ) -> "capo_s3tables.types.update_table_migration_response.UpdateTableMigrationResponse":
        """<p>Requests a state change for a migration. Identify the migration by its <code>migrationId</code> or by the <code>tableARN</code> of its destination table.</p> <p>Set <code>requestedState</code> to <code>queued</code> to continue a migration in the <code>pendingReview</code> state. The migration then moves to <code>queued</code> or <code>migrating</code>. Set it to <code>cancelled</code> to cancel a migration that's <code>new</code>, <code>planning</code>, <code>pendingReview</code>, <code>queued</code>, or <code>migrating</code>. A migration in the <code>new</code> state moves directly to <code>cancelled</code>. From the other states, the migration moves to <code>cancelling</code> and finishes the work in progress. It then ends in the <code>cancelled</code> state, or in the <code>failed</code> state if any objects failed to migrate. Data that the migration already committed stays in the destination table.</p> <p>If you request <code>queued</code> for a migration that's already <code>queued</code> or <code>migrating</code>, the request fails with a <code>ConflictException</code>. From any other state except <code>pendingReview</code>, it fails with a <code>BadRequestException</code>.</p> <dl> <dt>Permissions</dt> <dd> <ul> <li> <p>You must have the <code>s3tables:UpdateTableMigration</code> permission to use this operation.</p> </li> </ul> </dd> </dl>

        Args:
            table_arn (str, optional): <p>The Amazon Resource Name (ARN) of the destination table. Updates the table's most recent migration. Until the migration creates the destination table, specify <code>migrationId</code>. Specify either <code>tableARN</code> or <code>migrationId</code>, not both.</p>
            migration_id (str, optional): <p>The ID of the migration to update. Specify either <code>migrationId</code> or <code>tableARN</code>, not both.</p>
            requested_state (capo_s3tables.types.migration_requested_state.MigrationRequestedState): <p>The state to move the migration to: <code>queued</code> to continue a migration in the <code>pendingReview</code> state, or <code>cancelled</code> to cancel a migration in the <code>new</code>, <code>planning</code>, <code>pendingReview</code>, <code>queued</code>, or <code>migrating</code> state.</p>
            update_description (str, optional): <p>A description of the update, up to 1,024 characters, with no control characters. <code>GetTableMigration</code> doesn't return it.</p>

        Raises:
            capo_s3tables.errors.access_denied_exception.AccessDeniedException: <p>The action cannot be performed because you do not have the required permission.</p>
            capo_s3tables.errors.bad_request_exception.BadRequestException: <p>The request is invalid or malformed.</p>
            capo_s3tables.errors.conflict_exception.ConflictException: <p>The request conflicts with the resource's current state, such as a previous write, an existing table, or a migration that's in progress or already in the requested state. If the conflict is with a concurrent write, you can retry the request.</p>
            capo_s3tables.errors.forbidden_exception.ForbiddenException: <p>The caller isn't authorized to make the request.</p>
            capo_s3tables.errors.internal_server_error_exception.InternalServerErrorException: <p>The request failed due to an internal server error.</p>
            capo_s3tables.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource could not be found.</p>
            capo_s3tables.errors.too_many_requests_exception.TooManyRequestsException: <p>The limit on the number of requests per second was exceeded.</p>
            capo_s3tables.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3tables.types.update_table_migration_request.UpdateTableMigrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_s3tables.types.update_table_migration_response.UpdateTableMigrationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.update_table_migration

            (
                output,
                http_response,
            ) = await capo_s3tables._operations.s3_table_buckets.update_table_migration.async_update_table_migration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTableMigration")
        )
        input_: capo_s3tables.types.update_table_migration_request.UpdateTableMigrationRequest = {
            "requested_state": requested_state
        }
        if table_arn is not None:
            input_["table_arn"] = table_arn
        if migration_id is not None:
            input_["migration_id"] = migration_id
        if update_description is not None:
            input_["update_description"] = update_description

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
