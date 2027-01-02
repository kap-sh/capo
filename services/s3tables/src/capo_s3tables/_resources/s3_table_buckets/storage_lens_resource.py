from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_s3tables._auth._signers
import capo_s3tables._auth._sigv4
from capo_s3tables._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_s3tables.types.delete_storage_lens_configuration_request
    import capo_s3tables.types.get_storage_lens_configuration_request
    import capo_s3tables.types.get_storage_lens_configuration_response
    import capo_s3tables.types.list_storage_lens_configurations_request
    import capo_s3tables.types.list_storage_lens_configurations_response
    import capo_s3tables.types.next_token
    import capo_s3tables.types.put_storage_lens_configuration_request
    import capo_s3tables.types.put_storage_lens_configuration_response
    import capo_s3tables.types.storage_lens_configuration
    import capo_s3tables.types.storage_lens_configuration_id
    import capo_s3tables.types.storage_lens_configuration_summary
    import capo_s3tables.types.tags
    from capo_s3tables._services.async_s3_tables import (
        AsyncS3TablesClient,
        AsyncS3TablesClientConfig,
    )
    from capo_s3tables._services.s3_tables import S3TablesClient, S3TablesClientConfig


class StorageLensResource:
    def __init__(self, service: S3TablesClient) -> None:
        self._service = service

    def delete_storage_lens_configuration(
        self,
        *,
        storage_lens_id: "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId",
        config_overrides: Optional[S3TablesClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_s3tables.types.delete_storage_lens_configuration_request.DeleteStorageLensConfigurationRequest]",
        ) -> OperationResponse[None]:
            import capo_s3tables._operations.s3_table_buckets.delete_storage_lens_configuration

            output, http_response = (
                capo_s3tables._operations.s3_table_buckets.delete_storage_lens_configuration.delete_storage_lens_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteStorageLensConfiguration")
        )
        input_: capo_s3tables.types.delete_storage_lens_configuration_request.DeleteStorageLensConfigurationRequest = {
            "storage_lens_id": storage_lens_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_storage_lens_configuration(
        self,
        *,
        storage_lens_id: "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId",
        config_overrides: Optional[S3TablesClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_s3tables.types.get_storage_lens_configuration_request.GetStorageLensConfigurationRequest]",
        ) -> OperationResponse[
            "capo_s3tables.types.get_storage_lens_configuration_response.GetStorageLensConfigurationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.get_storage_lens_configuration

            output, http_response = (
                capo_s3tables._operations.s3_table_buckets.get_storage_lens_configuration.get_storage_lens_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetStorageLensConfiguration")
        )
        input_: capo_s3tables.types.get_storage_lens_configuration_request.GetStorageLensConfigurationRequest = {
            "storage_lens_id": storage_lens_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_storage_lens_configurations(
        self,
        *,
        config_overrides: Optional[S3TablesClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_s3tables.types.list_storage_lens_configurations_request.ListStorageLensConfigurationsRequest]",
        ) -> OperationResponse[
            "capo_s3tables.types.list_storage_lens_configurations_response.ListStorageLensConfigurationsResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.list_storage_lens_configurations

            output, http_response = (
                capo_s3tables._operations.s3_table_buckets.list_storage_lens_configurations.list_storage_lens_configurations(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListStorageLensConfigurations")
        )
        input_: capo_s3tables.types.list_storage_lens_configurations_request.ListStorageLensConfigurationsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_storage_lens_configuration(
        self,
        *,
        storage_lens_id: "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId",
        storage_lens_configuration: "capo_s3tables.types.storage_lens_configuration.StorageLensConfiguration",
        config_overrides: Optional[S3TablesClientConfig] = None,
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

        def _handler(
            req: "OperationRequest[capo_s3tables.types.put_storage_lens_configuration_request.PutStorageLensConfigurationRequest]",
        ) -> OperationResponse[
            "capo_s3tables.types.put_storage_lens_configuration_response.PutStorageLensConfigurationResponse"
        ]:
            import capo_s3tables._operations.s3_table_buckets.put_storage_lens_configuration

            output, http_response = (
                capo_s3tables._operations.s3_table_buckets.put_storage_lens_configuration.put_storage_lens_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutStorageLensConfiguration")
        )
        input_: capo_s3tables.types.put_storage_lens_configuration_request.PutStorageLensConfigurationRequest = {
            "storage_lens_id": storage_lens_id,
            "storage_lens_configuration": storage_lens_configuration,
        }
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncStorageLensResource:
    def __init__(self, service: AsyncS3TablesClient) -> None:
        self._service = service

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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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

        interceptors_, options_ = self._service._operation_options(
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
