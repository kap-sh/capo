"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#Timestream_20181101``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_timestream_write._auth._signers
import capo_timestream_write._auth._sigv4
from capo_timestream_write._auth._identity import Credentials
from capo_timestream_write._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_timestream_write._auth._zapros_handler import AuthMiddleware
from capo_timestream_write._pagination import resolve_path as _resolve_path
from capo_timestream_write._services._aws_config import aaws_config
from capo_timestream_write._services._endpoint_discovery import (
    EndpointCache,
    adiscover_endpoint,
)
from capo_timestream_write._services._pipeline import (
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
    import capo_timestream_write.types.amazon_resource_name
    import capo_timestream_write.types.batch_load_status
    import capo_timestream_write.types.batch_load_task_id
    import capo_timestream_write.types.client_request_token
    import capo_timestream_write.types.create_batch_load_task_request
    import capo_timestream_write.types.create_batch_load_task_response
    import capo_timestream_write.types.create_database_request
    import capo_timestream_write.types.create_database_response
    import capo_timestream_write.types.create_table_request
    import capo_timestream_write.types.create_table_response
    import capo_timestream_write.types.data_model_configuration
    import capo_timestream_write.types.data_source_configuration
    import capo_timestream_write.types.delete_database_request
    import capo_timestream_write.types.delete_table_request
    import capo_timestream_write.types.describe_batch_load_task_request
    import capo_timestream_write.types.describe_batch_load_task_response
    import capo_timestream_write.types.describe_database_request
    import capo_timestream_write.types.describe_database_response
    import capo_timestream_write.types.describe_endpoints_request
    import capo_timestream_write.types.describe_endpoints_response
    import capo_timestream_write.types.describe_table_request
    import capo_timestream_write.types.describe_table_response
    import capo_timestream_write.types.list_batch_load_tasks_request
    import capo_timestream_write.types.list_batch_load_tasks_response
    import capo_timestream_write.types.list_databases_request
    import capo_timestream_write.types.list_databases_response
    import capo_timestream_write.types.list_tables_request
    import capo_timestream_write.types.list_tables_response
    import capo_timestream_write.types.list_tags_for_resource_request
    import capo_timestream_write.types.list_tags_for_resource_response
    import capo_timestream_write.types.magnetic_store_write_properties
    import capo_timestream_write.types.page_limit
    import capo_timestream_write.types.pagination_limit
    import capo_timestream_write.types.record
    import capo_timestream_write.types.record_version
    import capo_timestream_write.types.records
    import capo_timestream_write.types.report_configuration
    import capo_timestream_write.types.resource_create_api_name
    import capo_timestream_write.types.resource_name
    import capo_timestream_write.types.resume_batch_load_task_request
    import capo_timestream_write.types.resume_batch_load_task_response
    import capo_timestream_write.types.retention_properties
    import capo_timestream_write.types.schema
    import capo_timestream_write.types.string
    import capo_timestream_write.types.string_value2048
    import capo_timestream_write.types.tag_key_list
    import capo_timestream_write.types.tag_list
    import capo_timestream_write.types.tag_resource_request
    import capo_timestream_write.types.tag_resource_response
    import capo_timestream_write.types.untag_resource_request
    import capo_timestream_write.types.untag_resource_response
    import capo_timestream_write.types.update_database_request
    import capo_timestream_write.types.update_database_response
    import capo_timestream_write.types.update_table_request
    import capo_timestream_write.types.update_table_response
    import capo_timestream_write.types.write_records_request
    import capo_timestream_write.types.write_records_response


class AsyncTimestreamWriteClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncTimestreamWriteClient:
    """A client for the ``TimestreamWrite`` service.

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
        # The endpoints the service told us to use, shared by all operations.
        self._endpoint_cache = EndpointCache()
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
        self._config = AsyncTimestreamWriteClientConfig(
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
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        operation_logging: OperationLogging | None = None,
        discovers_endpoint: bool = False,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncTimestreamWriteClientConfig = config_overrides or {}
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
        if discovers_endpoint:
            interceptors_.append(adiscover_endpoint(self._endpoint_cache))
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

    async def create_batch_load_task(
        self,
        *,
        data_source_configuration: "capo_timestream_write.types.data_source_configuration.DataSourceConfiguration",
        report_configuration: "capo_timestream_write.types.report_configuration.ReportConfiguration",
        target_database_name: "capo_timestream_write.types.resource_create_api_name.ResourceCreateAPIName",
        target_table_name: "capo_timestream_write.types.resource_create_api_name.ResourceCreateAPIName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        client_token: Optional[
            "capo_timestream_write.types.client_request_token.ClientRequestToken"
        ] = None,
        data_model_configuration: Optional[
            "capo_timestream_write.types.data_model_configuration.DataModelConfiguration"
        ] = None,
        record_version: Optional[
            "capo_timestream_write.types.record_version.RecordVersion"
        ] = None,
    ) -> "capo_timestream_write.types.create_batch_load_task_response.CreateBatchLoadTaskResponse":
        """<p>Creates a new Timestream batch load task. A batch load task processes data from a CSV source in an S3 location and writes to a Timestream table. A mapping from source to target is defined in a batch load task. Errors and events are written to a report at an S3 location. For the report, if the KMS key is not specified, the report will be encrypted with an S3 managed key when <code>SSE_S3</code> is the option. Otherwise an error is thrown. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk">Amazon Web Services managed keys</a>. <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Service quotas apply</a>. For details, see <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.create-batch-load.html">code sample</a>.</p>

        Args:
            client_token (str, optional): <p></p>
            data_source_configuration (capo_timestream_write.types.data_source_configuration.DataSourceConfiguration): <p>Defines configuration details about the data source for a batch load task.</p>
            target_database_name (str): <p>Target Timestream database for a batch load task.</p>
            target_table_name (str): <p>Target Timestream table for a batch load task.</p>
            record_version (int, optional): <p></p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.conflict_exception.ConflictException: <p>Timestream was unable to process this request because it contains resource that already exists.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The instance quota of resource exceeded for this account.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.create_batch_load_task_request.CreateBatchLoadTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.create_batch_load_task_response.CreateBatchLoadTaskResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.create_batch_load_task

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.create_batch_load_task.async_create_batch_load_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_timestream_write.types.create_batch_load_task_request.CreateBatchLoadTaskRequest",
        ) -> dict[str, Any]:
            import capo_timestream_write.types.create_batch_load_task_request

            return capo_timestream_write.types.create_batch_load_task_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateBatchLoadTask", redact_input=_redact_input),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.create_batch_load_task_request.CreateBatchLoadTaskRequest = {
            "data_source_configuration": data_source_configuration,
            "report_configuration": report_configuration,
            "target_database_name": target_database_name,
            "target_table_name": target_table_name,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if data_model_configuration is not None:
            input_["data_model_configuration"] = data_model_configuration
        if record_version is not None:
            input_["record_version"] = record_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_database(
        self,
        *,
        database_name: "capo_timestream_write.types.resource_create_api_name.ResourceCreateAPIName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        kms_key_id: Optional[
            "capo_timestream_write.types.string_value2048.StringValue2048"
        ] = None,
        tags: Optional["capo_timestream_write.types.tag_list.TagList"] = None,
    ) -> "capo_timestream_write.types.create_database_response.CreateDatabaseResponse":
        """<p>Creates a new Timestream database. If the KMS key is not specified, the database will be encrypted with a Timestream managed KMS key located in your account. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk">Amazon Web Services managed keys</a>. <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Service quotas apply</a>. For details, see <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.create-db.html">code sample</a>. </p>

        Args:
            database_name (str): <p>The name of the Timestream database.</p>
            kms_key_id (str, optional): <p>The KMS key for the database. If the KMS key is not specified, the database will be encrypted with a Timestream managed KMS key located in your account. For more information, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk">Amazon Web Services managed keys</a>.</p>
            tags (list[capo_timestream_write.types.tag.Tag], optional): <p> A list of key-value pairs to label the table. </p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.conflict_exception.ConflictException: <p>Timestream was unable to process this request because it contains resource that already exists.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The instance quota of resource exceeded for this account.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.create_database_request.CreateDatabaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.create_database_response.CreateDatabaseResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.create_database

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.create_database.async_create_database(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateDatabase"),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.create_database_request.CreateDatabaseRequest = {
            "database_name": database_name
        }
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if tags is not None:
            input_["tags"] = tags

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
        database_name: "capo_timestream_write.types.resource_create_api_name.ResourceCreateAPIName",
        table_name: "capo_timestream_write.types.resource_create_api_name.ResourceCreateAPIName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        retention_properties: Optional[
            "capo_timestream_write.types.retention_properties.RetentionProperties"
        ] = None,
        tags: Optional["capo_timestream_write.types.tag_list.TagList"] = None,
        magnetic_store_write_properties: Optional[
            "capo_timestream_write.types.magnetic_store_write_properties.MagneticStoreWriteProperties"
        ] = None,
        schema: Optional["capo_timestream_write.types.schema.Schema"] = None,
    ) -> "capo_timestream_write.types.create_table_response.CreateTableResponse":
        """<p>Adds a new table to an existing database in your account. In an Amazon Web Services account, table names must be at least unique within each Region if they are in the same database. You might have identical table names in the same Region if the tables are in separate databases. While creating the table, you must specify the table name, database name, and the retention properties. <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Service quotas apply</a>. See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.create-table.html">code sample</a> for details. </p>

        Args:
            database_name (str): <p>The name of the Timestream database.</p>
            table_name (str): <p>The name of the Timestream table.</p>
            retention_properties (capo_timestream_write.types.retention_properties.RetentionProperties, optional): <p>The duration for which your time-series data must be stored in the memory store and the magnetic store.</p>
            tags (list[capo_timestream_write.types.tag.Tag], optional): <p> A list of key-value pairs to label the table. </p>
            magnetic_store_write_properties (capo_timestream_write.types.magnetic_store_write_properties.MagneticStoreWriteProperties, optional): <p>Contains properties to set on the table when enabling magnetic store writes.</p>
            schema (capo_timestream_write.types.schema.Schema, optional): <p> The schema of the table. </p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.conflict_exception.ConflictException: <p>Timestream was unable to process this request because it contains resource that already exists.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The instance quota of resource exceeded for this account.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.create_table_request.CreateTableRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.create_table_response.CreateTableResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.create_table

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.create_table.async_create_table(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTable"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.create_table_request.CreateTableRequest = {
            "database_name": database_name,
            "table_name": table_name,
        }
        if retention_properties is not None:
            input_["retention_properties"] = retention_properties
        if tags is not None:
            input_["tags"] = tags
        if magnetic_store_write_properties is not None:
            input_["magnetic_store_write_properties"] = magnetic_store_write_properties
        if schema is not None:
            input_["schema"] = schema

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_database(
        self,
        *,
        database_name: "capo_timestream_write.types.resource_name.ResourceName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> None:
        """<p>Deletes a given Timestream database. <i>This is an irreversible operation. After a database is deleted, the time-series data from its tables cannot be recovered.</i> </p> <note> <p>All tables in the database must be deleted first, or a ValidationException error will be thrown. </p> <p>Due to the nature of distributed retries, the operation can return either success or a ResourceNotFoundException. Clients should consider them equivalent.</p> </note> <p>See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.delete-db.html">code sample</a> for details.</p>

        Args:
            database_name (str): <p>The name of the Timestream database to be deleted.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.delete_database_request.DeleteDatabaseRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_timestream_write._operations.timestream_20181101.delete_database

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.delete_database.async_delete_database(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteDatabase"),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.delete_database_request.DeleteDatabaseRequest = {
            "database_name": database_name
        }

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
        database_name: "capo_timestream_write.types.resource_name.ResourceName",
        table_name: "capo_timestream_write.types.resource_name.ResourceName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> None:
        """<p>Deletes a given Timestream table. This is an irreversible operation. After a Timestream database table is deleted, the time-series data stored in the table cannot be recovered. </p> <note> <p>Due to the nature of distributed retries, the operation can return either success or a ResourceNotFoundException. Clients should consider them equivalent.</p> </note> <p>See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.delete-table.html">code sample</a> for details.</p>

        Args:
            database_name (str): <p>The name of the database where the Timestream database is to be deleted.</p>
            table_name (str): <p>The name of the Timestream table to be deleted.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.delete_table_request.DeleteTableRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_timestream_write._operations.timestream_20181101.delete_table

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.delete_table.async_delete_table(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTable"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.delete_table_request.DeleteTableRequest = {
            "database_name": database_name,
            "table_name": table_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_batch_load_task(
        self,
        *,
        task_id: "capo_timestream_write.types.batch_load_task_id.BatchLoadTaskId",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> "capo_timestream_write.types.describe_batch_load_task_response.DescribeBatchLoadTaskResponse":
        """<p>Returns information about the batch load task, including configurations, mappings, progress, and other details. <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Service quotas apply</a>. See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.describe-batch-load.html">code sample</a> for details.</p>

        Args:
            task_id (str): <p>The ID of the batch load task.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.describe_batch_load_task_request.DescribeBatchLoadTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.describe_batch_load_task_response.DescribeBatchLoadTaskResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.describe_batch_load_task

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.describe_batch_load_task.async_describe_batch_load_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeBatchLoadTask"),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.describe_batch_load_task_request.DescribeBatchLoadTaskRequest = {
            "task_id": task_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_database(
        self,
        *,
        database_name: "capo_timestream_write.types.resource_name.ResourceName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> "capo_timestream_write.types.describe_database_response.DescribeDatabaseResponse":
        """<p>Returns information about the database, including the database name, time that the database was created, and the total number of tables found within the database. <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Service quotas apply</a>. See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.describe-db.html">code sample</a> for details.</p>

        Args:
            database_name (str): <p>The name of the Timestream database.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.describe_database_request.DescribeDatabaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.describe_database_response.DescribeDatabaseResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.describe_database

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.describe_database.async_describe_database(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeDatabase"),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.describe_database_request.DescribeDatabaseRequest = {
            "database_name": database_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_endpoints(
        self, *, config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None
    ) -> "capo_timestream_write.types.describe_endpoints_response.DescribeEndpointsResponse":
        """<p>Returns a list of available endpoints to make Timestream API calls against. This API operation is available through both the Write and Query APIs.</p> <p>Because the Timestream SDKs are designed to transparently work with the service’s architecture, including the management and mapping of the service endpoints, <i>we don't recommend that you use this API operation unless</i>:</p> <ul> <li> <p>You are using <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/VPCEndpoints">VPC endpoints (Amazon Web Services PrivateLink) with Timestream</a> </p> </li> <li> <p>Your application uses a programming language that does not yet have SDK support</p> </li> <li> <p>You require better control over the client-side implementation</p> </li> </ul> <p>For detailed information on how and when to use and implement DescribeEndpoints, see <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/Using.API.html#Using-API.endpoint-discovery">The Endpoint Discovery Pattern</a>.</p>

        Raises:
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.describe_endpoints_request.DescribeEndpointsRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.describe_endpoints_response.DescribeEndpointsResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.describe_endpoints

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.describe_endpoints.async_describe_endpoints(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEndpoints")
        )
        input_: capo_timestream_write.types.describe_endpoints_request.DescribeEndpointsRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_table(
        self,
        *,
        database_name: "capo_timestream_write.types.resource_name.ResourceName",
        table_name: "capo_timestream_write.types.resource_name.ResourceName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> "capo_timestream_write.types.describe_table_response.DescribeTableResponse":
        """<p>Returns information about the table, including the table name, database name, retention duration of the memory store and the magnetic store. <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Service quotas apply</a>. See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.describe-table.html">code sample</a> for details. </p>

        Args:
            database_name (str): <p>The name of the Timestream database.</p>
            table_name (str): <p>The name of the Timestream table.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.describe_table_request.DescribeTableRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.describe_table_response.DescribeTableResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.describe_table

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.describe_table.async_describe_table(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeTable"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.describe_table_request.DescribeTableRequest = {
            "database_name": database_name,
            "table_name": table_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_batch_load_tasks(
        self,
        *,
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        next_token: Optional["capo_timestream_write.types.string.String"] = None,
        max_results: Optional[
            "capo_timestream_write.types.page_limit.PageLimit"
        ] = None,
        task_status: Optional[
            "capo_timestream_write.types.batch_load_status.BatchLoadStatus"
        ] = None,
    ) -> "capo_timestream_write.types.list_batch_load_tasks_response.ListBatchLoadTasksResponse":
        """<p>Provides a list of batch load tasks, along with the name, status, when the task is resumable until, and other details. See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.list-batch-load-tasks.html">code sample</a> for details.</p>

        Args:
            next_token (str, optional): <p>A token to specify where to start paginating. This is the NextToken from a previously truncated response.</p>
            max_results (int, optional): <p>The total number of items to return in the output. If the total number of items available is more than the value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as argument of a subsequent API invocation.</p>
            task_status (capo_timestream_write.types.batch_load_status.BatchLoadStatus, optional): <p>Status of the batch load task.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.list_batch_load_tasks_request.ListBatchLoadTasksRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.list_batch_load_tasks_response.ListBatchLoadTasksResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.list_batch_load_tasks

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.list_batch_load_tasks.async_list_batch_load_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListBatchLoadTasks"),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.list_batch_load_tasks_request.ListBatchLoadTasksRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if task_status is not None:
            input_["task_status"] = task_status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_batch_load_tasks(
        self,
        *,
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        next_token: Optional["capo_timestream_write.types.string.String"] = None,
        max_results: Optional[
            "capo_timestream_write.types.page_limit.PageLimit"
        ] = None,
        task_status: Optional[
            "capo_timestream_write.types.batch_load_status.BatchLoadStatus"
        ] = None,
    ) -> "AsyncIterator[capo_timestream_write.types.list_batch_load_tasks_response.ListBatchLoadTasksResponse]":
        _token = next_token
        while True:
            _response = await self.list_batch_load_tasks(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                task_status=task_status,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_databases(
        self,
        *,
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        next_token: Optional["capo_timestream_write.types.string.String"] = None,
        max_results: Optional[
            "capo_timestream_write.types.pagination_limit.PaginationLimit"
        ] = None,
    ) -> "capo_timestream_write.types.list_databases_response.ListDatabasesResponse":
        """<p>Returns a list of your Timestream databases. <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Service quotas apply</a>. See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.list-db.html">code sample</a> for details. </p>

        Args:
            next_token (str, optional): <p>The pagination token. To resume pagination, provide the NextToken value as argument of a subsequent API invocation.</p>
            max_results (int, optional): <p>The total number of items to return in the output. If the total number of items available is more than the value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as argument of a subsequent API invocation.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.list_databases_request.ListDatabasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.list_databases_response.ListDatabasesResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.list_databases

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.list_databases.async_list_databases(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDatabases"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.list_databases_request.ListDatabasesRequest = {}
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

    async def iter_list_databases(
        self,
        *,
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        next_token: Optional["capo_timestream_write.types.string.String"] = None,
        max_results: Optional[
            "capo_timestream_write.types.pagination_limit.PaginationLimit"
        ] = None,
    ) -> "AsyncIterator[capo_timestream_write.types.list_databases_response.ListDatabasesResponse]":
        _token = next_token
        while True:
            _response = await self.list_databases(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tables(
        self,
        *,
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        database_name: Optional[
            "capo_timestream_write.types.resource_name.ResourceName"
        ] = None,
        next_token: Optional["capo_timestream_write.types.string.String"] = None,
        max_results: Optional[
            "capo_timestream_write.types.pagination_limit.PaginationLimit"
        ] = None,
    ) -> "capo_timestream_write.types.list_tables_response.ListTablesResponse":
        """<p>Provides a list of tables, along with the name, status, and retention properties of each table. See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.list-table.html">code sample</a> for details. </p>

        Args:
            database_name (str, optional): <p>The name of the Timestream database.</p>
            next_token (str, optional): <p>The pagination token. To resume pagination, provide the NextToken value as argument of a subsequent API invocation.</p>
            max_results (int, optional): <p>The total number of items to return in the output. If the total number of items available is more than the value specified, a NextToken is provided in the output. To resume pagination, provide the NextToken value as argument of a subsequent API invocation.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.list_tables_request.ListTablesRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.list_tables_response.ListTablesResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.list_tables

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.list_tables.async_list_tables(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTables"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.list_tables_request.ListTablesRequest = {}
        if database_name is not None:
            input_["database_name"] = database_name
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

    async def iter_list_tables(
        self,
        *,
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        database_name: Optional[
            "capo_timestream_write.types.resource_name.ResourceName"
        ] = None,
        next_token: Optional["capo_timestream_write.types.string.String"] = None,
        max_results: Optional[
            "capo_timestream_write.types.pagination_limit.PaginationLimit"
        ] = None,
    ) -> "AsyncIterator[capo_timestream_write.types.list_tables_response.ListTablesResponse]":
        _token = next_token
        while True:
            _response = await self.list_tables(
                config_overrides=config_overrides,
                database_name=database_name,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_timestream_write.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> "capo_timestream_write.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p> Lists all tags on a Timestream resource. </p>

        Args:
            resource_arn (str): <p> The Timestream resource with tags to be listed. This value is an Amazon Resource Name (ARN). </p>

        Raises:
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListTagsForResource"),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def resume_batch_load_task(
        self,
        *,
        task_id: "capo_timestream_write.types.batch_load_task_id.BatchLoadTaskId",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> "capo_timestream_write.types.resume_batch_load_task_response.ResumeBatchLoadTaskResponse":
        """<p> </p>

        Args:
            task_id (str): <p>The ID of the batch load task to resume.</p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.resume_batch_load_task_request.ResumeBatchLoadTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.resume_batch_load_task_response.ResumeBatchLoadTaskResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.resume_batch_load_task

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.resume_batch_load_task.async_resume_batch_load_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ResumeBatchLoadTask"),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.resume_batch_load_task_request.ResumeBatchLoadTaskRequest = {
            "task_id": task_id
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
        resource_arn: "capo_timestream_write.types.amazon_resource_name.AmazonResourceName",
        tags: "capo_timestream_write.types.tag_list.TagList",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> "capo_timestream_write.types.tag_resource_response.TagResourceResponse":
        """<p> Associates a set of tags with a Timestream resource. You can then activate these user-defined tags so that they appear on the Billing and Cost Management console for cost allocation tracking. </p>

        Args:
            resource_arn (str): <p> Identifies the Timestream resource to which tags should be added. This value is an Amazon Resource Name (ARN). </p>
            tags (list[capo_timestream_write.types.tag.Tag]): <p> The tags to be assigned to the Timestream resource. </p>

        Raises:
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The instance quota of resource exceeded for this account.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.tag_resource

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_timestream_write.types.amazon_resource_name.AmazonResourceName",
        tag_keys: "capo_timestream_write.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> "capo_timestream_write.types.untag_resource_response.UntagResourceResponse":
        """<p> Removes the association of tags from a Timestream resource. </p>

        Args:
            resource_arn (str): <p> The Timestream resource that the tags will be removed from. This value is an Amazon Resource Name (ARN). </p>
            tag_keys (list[str]): <p> A list of tags keys. Existing tags of the resource whose keys are members of this list will be removed from the Timestream resource. </p>

        Raises:
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The instance quota of resource exceeded for this account.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.untag_resource

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_database(
        self,
        *,
        database_name: "capo_timestream_write.types.resource_name.ResourceName",
        kms_key_id: "capo_timestream_write.types.string_value2048.StringValue2048",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
    ) -> "capo_timestream_write.types.update_database_response.UpdateDatabaseResponse":
        """<p> Modifies the KMS key for an existing database. While updating the database, you must specify the database name and the identifier of the new KMS key to be used (<code>KmsKeyId</code>). If there are any concurrent <code>UpdateDatabase</code> requests, first writer wins. </p> <p>See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.update-db.html">code sample</a> for details.</p>

        Args:
            database_name (str): <p> The name of the database. </p>
            kms_key_id (str): <p> The identifier of the new KMS key (<code>KmsKeyId</code>) to be used to encrypt the data stored in the database. If the <code>KmsKeyId</code> currently registered with the database is the same as the <code>KmsKeyId</code> in the request, there will not be any update. </p> <p>You can specify the <code>KmsKeyId</code> using any of the following:</p> <ul> <li> <p>Key ID: <code>1234abcd-12ab-34cd-56ef-1234567890ab</code> </p> </li> <li> <p>Key ARN: <code>arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab</code> </p> </li> <li> <p>Alias name: <code>alias/ExampleAlias</code> </p> </li> <li> <p>Alias ARN: <code>arn:aws:kms:us-east-1:111122223333:alias/ExampleAlias</code> </p> </li> </ul>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> The instance quota of resource exceeded for this account.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.update_database_request.UpdateDatabaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.update_database_response.UpdateDatabaseResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.update_database

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.update_database.async_update_database(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateDatabase"),
            discovers_endpoint=True,
        )
        input_: capo_timestream_write.types.update_database_request.UpdateDatabaseRequest = {
            "database_name": database_name,
            "kms_key_id": kms_key_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_table(
        self,
        *,
        database_name: "capo_timestream_write.types.resource_name.ResourceName",
        table_name: "capo_timestream_write.types.resource_name.ResourceName",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        retention_properties: Optional[
            "capo_timestream_write.types.retention_properties.RetentionProperties"
        ] = None,
        magnetic_store_write_properties: Optional[
            "capo_timestream_write.types.magnetic_store_write_properties.MagneticStoreWriteProperties"
        ] = None,
        schema: Optional["capo_timestream_write.types.schema.Schema"] = None,
    ) -> "capo_timestream_write.types.update_table_response.UpdateTableResponse":
        """<p>Modifies the retention duration of the memory store and magnetic store for your Timestream table. Note that the change in retention duration takes effect immediately. For example, if the retention period of the memory store was initially set to 2 hours and then changed to 24 hours, the memory store will be capable of holding 24 hours of data, but will be populated with 24 hours of data 22 hours after this change was made. Timestream does not retrieve data from the magnetic store to populate the memory store. </p> <p>See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.update-table.html">code sample</a> for details.</p>

        Args:
            database_name (str): <p>The name of the Timestream database.</p>
            table_name (str): <p>The name of the Timestream table.</p>
            retention_properties (capo_timestream_write.types.retention_properties.RetentionProperties, optional): <p>The retention duration of the memory store and the magnetic store.</p>
            magnetic_store_write_properties (capo_timestream_write.types.magnetic_store_write_properties.MagneticStoreWriteProperties, optional): <p>Contains properties to set on the table when enabling magnetic store writes.</p>
            schema (capo_timestream_write.types.schema.Schema, optional): <p> The schema of the table. </p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.update_table_request.UpdateTableRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.update_table_response.UpdateTableResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.update_table

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.update_table.async_update_table(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTable"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.update_table_request.UpdateTableRequest = {
            "database_name": database_name,
            "table_name": table_name,
        }
        if retention_properties is not None:
            input_["retention_properties"] = retention_properties
        if magnetic_store_write_properties is not None:
            input_["magnetic_store_write_properties"] = magnetic_store_write_properties
        if schema is not None:
            input_["schema"] = schema

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def write_records(
        self,
        *,
        database_name: "capo_timestream_write.types.resource_name.ResourceName",
        table_name: "capo_timestream_write.types.resource_name.ResourceName",
        records: "capo_timestream_write.types.records.Records",
        config_overrides: Optional[AsyncTimestreamWriteClientConfig] = None,
        common_attributes: Optional["capo_timestream_write.types.record.Record"] = None,
    ) -> "capo_timestream_write.types.write_records_response.WriteRecordsResponse":
        """<p>Enables you to write your time-series data into Timestream. You can specify a single data point or a batch of data points to be inserted into the system. Timestream offers you a flexible schema that auto detects the column names and data types for your Timestream tables based on the dimension names and data types of the data points you specify when invoking writes into the database. </p> <p>Timestream supports eventual consistency read semantics. This means that when you query data immediately after writing a batch of data into Timestream, the query results might not reflect the results of a recently completed write operation. The results may also include some stale data. If you repeat the query request after a short time, the results should return the latest data. <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Service quotas apply</a>. </p> <p>See <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/code-samples.write.html">code sample</a> for details.</p> <p> <b>Upserts</b> </p> <p>You can use the <code>Version</code> parameter in a <code>WriteRecords</code> request to update data points. Timestream tracks a version number with each record. <code>Version</code> defaults to <code>1</code> when it's not specified for the record in the request. Timestream updates an existing record’s measure value along with its <code>Version</code> when it receives a write request with a higher <code>Version</code> number for that record. When it receives an update request where the measure value is the same as that of the existing record, Timestream still updates <code>Version</code>, if it is greater than the existing value of <code>Version</code>. You can update a data point as many times as desired, as long as the value of <code>Version</code> continuously increases. </p> <p> For example, suppose you write a new record without indicating <code>Version</code> in the request. Timestream stores this record, and set <code>Version</code> to <code>1</code>. Now, suppose you try to update this record with a <code>WriteRecords</code> request of the same record with a different measure value but, like before, do not provide <code>Version</code>. In this case, Timestream will reject this update with a <code>RejectedRecordsException</code> since the updated record’s version is not greater than the existing value of Version. </p> <p>However, if you were to resend the update request with <code>Version</code> set to <code>2</code>, Timestream would then succeed in updating the record’s value, and the <code>Version</code> would be set to <code>2</code>. Next, suppose you sent a <code>WriteRecords</code> request with this same record and an identical measure value, but with <code>Version</code> set to <code>3</code>. In this case, Timestream would only update <code>Version</code> to <code>3</code>. Any further updates would need to send a version number greater than <code>3</code>, or the update requests would receive a <code>RejectedRecordsException</code>. </p>

        Args:
            database_name (str): <p>The name of the Timestream database.</p>
            table_name (str): <p>The name of the Timestream table.</p>
            common_attributes (capo_timestream_write.types.record.Record, optional): <p>A record that contains the common measure, dimension, time, and version attributes shared across all the records in the request. The measure and dimension attributes specified will be merged with the measure and dimension attributes in the records object when the data is written into Timestream. Dimensions may not overlap, or a <code>ValidationException</code> will be thrown. In other words, a record must contain dimensions with unique names. </p>
            records (list[capo_timestream_write.types.record.Record]): <p>An array of records that contain the unique measure, dimension, time, and version attributes for each time-series data point. </p>

        Raises:
            capo_timestream_write.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to perform this action.</p>
            capo_timestream_write.errors.internal_server_exception.InternalServerException: <p> Timestream was unable to fully process this request because of an internal server error.</p>
            capo_timestream_write.errors.invalid_endpoint_exception.InvalidEndpointException: <p>The requested endpoint was not valid.</p>
            capo_timestream_write.errors.rejected_records_exception.RejectedRecordsException: <p> WriteRecords would throw this exception in the following cases: </p> <ul> <li> <p>Records with duplicate data where there are multiple records with the same dimensions, timestamps, and measure names but: </p> <ul> <li> <p>Measure values are different</p> </li> <li> <p>Version is not present in the request <i>or</i> the value of version in the new record is equal to or lower than the existing value</p> </li> </ul> <p> In this case, if Timestream rejects data, the <code>ExistingVersion</code> field in the <code>RejectedRecords</code> response will indicate the current record’s version. To force an update, you can resend the request with a version for the record set to a value greater than the <code>ExistingVersion</code>.</p> </li> <li> <p> Records with timestamps that lie outside the retention duration of the memory store. </p> </li> <li> <p> Records with dimensions or measures that exceed the Timestream defined limits. </p> </li> </ul> <p> For more information, see <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html">Quotas</a> in the Amazon Timestream Developer Guide. </p>
            capo_timestream_write.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation tried to access a nonexistent resource. The resource might not be specified correctly, or its status might not be ACTIVE.</p>
            capo_timestream_write.errors.throttling_exception.ThrottlingException: <p> Too many requests were made by a user and they exceeded the service quotas. The request was throttled.</p>
            capo_timestream_write.errors.validation_exception.ValidationException: <p> An invalid or malformed request.</p>
            capo_timestream_write.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_timestream_write.types.write_records_request.WriteRecordsRequest]",
        ) -> AsyncOperationResponse[
            "capo_timestream_write.types.write_records_response.WriteRecordsResponse"
        ]:
            import capo_timestream_write._operations.timestream_20181101.write_records

            (
                output,
                http_response,
            ) = await capo_timestream_write._operations.timestream_20181101.write_records.async_write_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("WriteRecords"), discovers_endpoint=True
        )
        input_: capo_timestream_write.types.write_records_request.WriteRecordsRequest = {
            "database_name": database_name,
            "table_name": table_name,
            "records": records,
        }
        if common_attributes is not None:
            input_["common_attributes"] = common_attributes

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
