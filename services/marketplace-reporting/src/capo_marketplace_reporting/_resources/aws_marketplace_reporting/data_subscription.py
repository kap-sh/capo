from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_marketplace_reporting._auth._signers
import capo_marketplace_reporting._auth._sigv4
from capo_marketplace_reporting._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_marketplace_reporting.types.client_token
    import capo_marketplace_reporting.types.create_data_subscription_input
    import capo_marketplace_reporting.types.create_data_subscription_output
    import capo_marketplace_reporting.types.data_subscription_identifier
    import capo_marketplace_reporting.types.data_subscription_summary
    import capo_marketplace_reporting.types.delete_data_subscription_input
    import capo_marketplace_reporting.types.delete_data_subscription_output
    import capo_marketplace_reporting.types.delivery_method
    import capo_marketplace_reporting.types.get_data_subscription_input
    import capo_marketplace_reporting.types.get_data_subscription_output
    import capo_marketplace_reporting.types.kms_key_arn
    import capo_marketplace_reporting.types.list_data_subscriptions_input
    import capo_marketplace_reporting.types.list_data_subscriptions_output
    import capo_marketplace_reporting.types.next_token
    import capo_marketplace_reporting.types.s3_bucket_arn
    import capo_marketplace_reporting.types.seller_dataset_identifier
    import capo_marketplace_reporting.types.tag_map
    from capo_marketplace_reporting._services.async_marketplace_reporting import (
        AsyncMarketplaceReportingClient,
        AsyncMarketplaceReportingClientConfig,
    )
    from capo_marketplace_reporting._services.marketplace_reporting import (
        MarketplaceReportingClient,
        MarketplaceReportingClientConfig,
    )


class DataSubscription:
    def __init__(self, service: MarketplaceReportingClient) -> None:
        self._service = service

    def create(
        self,
        *,
        dataset_identifier: "capo_marketplace_reporting.types.seller_dataset_identifier.SellerDatasetIdentifier",
        delivery_method: "capo_marketplace_reporting.types.delivery_method.DeliveryMethod",
        s3_arn: "capo_marketplace_reporting.types.s3_bucket_arn.S3BucketArn",
        kms_key_arn: "capo_marketplace_reporting.types.kms_key_arn.KmsKeyArn",
        config_overrides: Optional[MarketplaceReportingClientConfig] = None,
        client_token: Optional[
            "capo_marketplace_reporting.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_marketplace_reporting.types.tag_map.TagMap"] = None,
    ) -> "capo_marketplace_reporting.types.create_data_subscription_output.CreateDataSubscriptionOutput":
        """Creates a data subscription that delivers a seller dataset to an S3 bucket in the caller's AWS account on a schedule. The delivery destination is validated before the subscription is created: the service performs a test write to the bucket as its delivery principal using the supplied KMS key. Subscriptions are immutable; delete and recreate to change one.

        Args:
            dataset_identifier (str): The ARN of the seller dataset to subscribe to. The account in the ARN must be the calling account.
            delivery_method (capo_marketplace_reporting.types.delivery_method.DeliveryMethod): How the dataset is delivered.
            s3_arn (str): The ARN of the S3 bucket in the caller's account that receives deliveries.
            kms_key_arn (str): The ARN of the caller-owned KMS key used to encrypt delivered objects.
            client_token (str, optional): A unique, case-sensitive identifier that ensures the idempotency of the request. Reusing a token within 24 hours with the same parameters returns the original subscription; reusing it with different parameters is rejected.
            tags (dict[str, str], optional): Tags to apply to the new subscription. Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.conflict_exception.ConflictException: An active data subscription with the same dataset, delivery method, and destination already exists for the caller.
            capo_marketplace_reporting.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: The supplied clientToken was used on a prior successful request with different parameters.
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.kms_key_access_exception.KmsKeyAccessException: The KMS key is not usable by the delivery principal for the destination bucket. Check the key policy.
            capo_marketplace_reporting.errors.s3_access_exception.S3AccessException: The destination S3 bucket is not accessible to the delivery principal. Check the bucket policy and ownership.
            capo_marketplace_reporting.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: Creating the data subscription would exceed the per-dataset subscription quota for the caller.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Creating a data subscription
            The following example creates a subscription that delivers the billed revenue dataset to an S3 bucket in the calling account, encrypted with a KMS key the account owns.

            >>> client.create(dataset_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/Dataset/BilledRevenue_V1', delivery_method='S3', s3_arn='arn:aws:s3:::example-seller-reporting-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab')
            Creating a data subscription with tags and an idempotency token
            The following example creates a subscription to the collections and disbursements dataset, applies tags at creation, and supplies a client token so the request can be retried safely for 24 hours.

            >>> client.create(dataset_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/Dataset/CollectionsAndDisbursements_V1', delivery_method='S3', s3_arn='arn:aws:s3:::example-seller-reporting-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab', client_token='7d3c1f0e-5b2a-4c9d-8e6f-0a1b2c3d4e5f', tags={'team': 'finance', 'environment': 'production'})
        """

        def _handler(
            req: "OperationRequest[capo_marketplace_reporting.types.create_data_subscription_input.CreateDataSubscriptionInput]",
        ) -> OperationResponse[
            "capo_marketplace_reporting.types.create_data_subscription_output.CreateDataSubscriptionOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.create_data_subscription

            output, http_response = (
                capo_marketplace_reporting._operations.aws_marketplace_reporting.create_data_subscription.create_data_subscription(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateDataSubscription")
        )
        input_: capo_marketplace_reporting.types.create_data_subscription_input.CreateDataSubscriptionInput = {
            "dataset_identifier": dataset_identifier,
            "delivery_method": delivery_method,
            "s3_arn": s3_arn,
            "kms_key_arn": kms_key_arn,
        }
        if client_token is not None:
            input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def read(
        self,
        *,
        data_subscription_identifier: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[MarketplaceReportingClientConfig] = None,
    ) -> "capo_marketplace_reporting.types.get_data_subscription_output.GetDataSubscriptionOutput":
        """Returns the full details of a data subscription owned by the calling account, including its delivery status and how far delivery has progressed.

        Args:
            data_subscription_identifier (str): The ARN of the data subscription.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.resource_not_found_exception.ResourceNotFoundException: The requested data subscription does not exist or is not owned by the calling account.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Getting a data subscription
            The following example returns a data subscription, including its delivery status and the extract date through which data has been delivered.

            >>> client.read(data_subscription_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde')
        """

        def _handler(
            req: "OperationRequest[capo_marketplace_reporting.types.get_data_subscription_input.GetDataSubscriptionInput]",
        ) -> OperationResponse[
            "capo_marketplace_reporting.types.get_data_subscription_output.GetDataSubscriptionOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.get_data_subscription

            output, http_response = (
                capo_marketplace_reporting._operations.aws_marketplace_reporting.get_data_subscription.get_data_subscription(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetDataSubscription")
        )
        input_: capo_marketplace_reporting.types.get_data_subscription_input.GetDataSubscriptionInput = {
            "data_subscription_identifier": data_subscription_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        *,
        data_subscription_identifier: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[MarketplaceReportingClientConfig] = None,
    ) -> "capo_marketplace_reporting.types.delete_data_subscription_output.DeleteDataSubscriptionOutput":
        """Deletes a data subscription owned by the calling account. Delivery stops immediately; data already delivered stays in the caller's bucket. Deleting an already-deleted subscription succeeds.

        Args:
            data_subscription_identifier (str): The ARN of the data subscription to delete.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.resource_not_found_exception.ResourceNotFoundException: The requested data subscription does not exist or is not owned by the calling account.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Deleting a data subscription
            The following example deletes a data subscription. Delivery stops immediately; objects already delivered remain in the bucket.

            >>> client.delete(data_subscription_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde')
        """

        def _handler(
            req: "OperationRequest[capo_marketplace_reporting.types.delete_data_subscription_input.DeleteDataSubscriptionInput]",
        ) -> OperationResponse[
            "capo_marketplace_reporting.types.delete_data_subscription_output.DeleteDataSubscriptionOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.delete_data_subscription

            output, http_response = (
                capo_marketplace_reporting._operations.aws_marketplace_reporting.delete_data_subscription.delete_data_subscription(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteDataSubscription")
        )
        input_: capo_marketplace_reporting.types.delete_data_subscription_input.DeleteDataSubscriptionInput = {
            "data_subscription_identifier": data_subscription_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list(
        self,
        *,
        config_overrides: Optional[MarketplaceReportingClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_reporting.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_reporting.types.list_data_subscriptions_output.ListDataSubscriptionsOutput":
        """Lists the data subscriptions owned by the calling account. Deleted subscriptions are not listed; use GetDataSubscription to retrieve a deleted subscription by its ARN.

        Args:
            max_results (int, optional): The maximum number of subscriptions to return per page.
            next_token (str, optional): Opaque pagination token from a previous response.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Listing data subscriptions
            The following example lists the active data subscriptions owned by the calling account, up to ten per page. The response carries no nextToken, so there are no further pages.

            >>> client.list(max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_marketplace_reporting.types.list_data_subscriptions_input.ListDataSubscriptionsInput]",
        ) -> OperationResponse[
            "capo_marketplace_reporting.types.list_data_subscriptions_output.ListDataSubscriptionsOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.list_data_subscriptions

            output, http_response = (
                capo_marketplace_reporting._operations.aws_marketplace_reporting.list_data_subscriptions.list_data_subscriptions(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListDataSubscriptions")
        )
        input_: capo_marketplace_reporting.types.list_data_subscriptions_input.ListDataSubscriptionsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncDataSubscription:
    def __init__(self, service: AsyncMarketplaceReportingClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        dataset_identifier: "capo_marketplace_reporting.types.seller_dataset_identifier.SellerDatasetIdentifier",
        delivery_method: "capo_marketplace_reporting.types.delivery_method.DeliveryMethod",
        s3_arn: "capo_marketplace_reporting.types.s3_bucket_arn.S3BucketArn",
        kms_key_arn: "capo_marketplace_reporting.types.kms_key_arn.KmsKeyArn",
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
        client_token: Optional[
            "capo_marketplace_reporting.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_marketplace_reporting.types.tag_map.TagMap"] = None,
    ) -> "capo_marketplace_reporting.types.create_data_subscription_output.CreateDataSubscriptionOutput":
        """Creates a data subscription that delivers a seller dataset to an S3 bucket in the caller's AWS account on a schedule. The delivery destination is validated before the subscription is created: the service performs a test write to the bucket as its delivery principal using the supplied KMS key. Subscriptions are immutable; delete and recreate to change one.

        Args:
            dataset_identifier (str): The ARN of the seller dataset to subscribe to. The account in the ARN must be the calling account.
            delivery_method (capo_marketplace_reporting.types.delivery_method.DeliveryMethod): How the dataset is delivered.
            s3_arn (str): The ARN of the S3 bucket in the caller's account that receives deliveries.
            kms_key_arn (str): The ARN of the caller-owned KMS key used to encrypt delivered objects.
            client_token (str, optional): A unique, case-sensitive identifier that ensures the idempotency of the request. Reusing a token within 24 hours with the same parameters returns the original subscription; reusing it with different parameters is rejected.
            tags (dict[str, str], optional): Tags to apply to the new subscription. Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.conflict_exception.ConflictException: An active data subscription with the same dataset, delivery method, and destination already exists for the caller.
            capo_marketplace_reporting.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: The supplied clientToken was used on a prior successful request with different parameters.
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.kms_key_access_exception.KmsKeyAccessException: The KMS key is not usable by the delivery principal for the destination bucket. Check the key policy.
            capo_marketplace_reporting.errors.s3_access_exception.S3AccessException: The destination S3 bucket is not accessible to the delivery principal. Check the bucket policy and ownership.
            capo_marketplace_reporting.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: Creating the data subscription would exceed the per-dataset subscription quota for the caller.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Creating a data subscription
            The following example creates a subscription that delivers the billed revenue dataset to an S3 bucket in the calling account, encrypted with a KMS key the account owns.

            >>> await client.create(dataset_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/Dataset/BilledRevenue_V1', delivery_method='S3', s3_arn='arn:aws:s3:::example-seller-reporting-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab')
            Creating a data subscription with tags and an idempotency token
            The following example creates a subscription to the collections and disbursements dataset, applies tags at creation, and supplies a client token so the request can be retried safely for 24 hours.

            >>> await client.create(dataset_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/Dataset/CollectionsAndDisbursements_V1', delivery_method='S3', s3_arn='arn:aws:s3:::example-seller-reporting-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab', client_token='7d3c1f0e-5b2a-4c9d-8e6f-0a1b2c3d4e5f', tags={'team': 'finance', 'environment': 'production'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_reporting.types.create_data_subscription_input.CreateDataSubscriptionInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_reporting.types.create_data_subscription_output.CreateDataSubscriptionOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.create_data_subscription

            (
                output,
                http_response,
            ) = await capo_marketplace_reporting._operations.aws_marketplace_reporting.create_data_subscription.async_create_data_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateDataSubscription")
        )
        input_: capo_marketplace_reporting.types.create_data_subscription_input.CreateDataSubscriptionInput = {
            "dataset_identifier": dataset_identifier,
            "delivery_method": delivery_method,
            "s3_arn": s3_arn,
            "kms_key_arn": kms_key_arn,
        }
        if client_token is not None:
            input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def read(
        self,
        *,
        data_subscription_identifier: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
    ) -> "capo_marketplace_reporting.types.get_data_subscription_output.GetDataSubscriptionOutput":
        """Returns the full details of a data subscription owned by the calling account, including its delivery status and how far delivery has progressed.

        Args:
            data_subscription_identifier (str): The ARN of the data subscription.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.resource_not_found_exception.ResourceNotFoundException: The requested data subscription does not exist or is not owned by the calling account.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Getting a data subscription
            The following example returns a data subscription, including its delivery status and the extract date through which data has been delivered.

            >>> await client.read(data_subscription_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_reporting.types.get_data_subscription_input.GetDataSubscriptionInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_reporting.types.get_data_subscription_output.GetDataSubscriptionOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.get_data_subscription

            (
                output,
                http_response,
            ) = await capo_marketplace_reporting._operations.aws_marketplace_reporting.get_data_subscription.async_get_data_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetDataSubscription")
        )
        input_: capo_marketplace_reporting.types.get_data_subscription_input.GetDataSubscriptionInput = {
            "data_subscription_identifier": data_subscription_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self,
        *,
        data_subscription_identifier: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
    ) -> "capo_marketplace_reporting.types.delete_data_subscription_output.DeleteDataSubscriptionOutput":
        """Deletes a data subscription owned by the calling account. Delivery stops immediately; data already delivered stays in the caller's bucket. Deleting an already-deleted subscription succeeds.

        Args:
            data_subscription_identifier (str): The ARN of the data subscription to delete.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.resource_not_found_exception.ResourceNotFoundException: The requested data subscription does not exist or is not owned by the calling account.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Deleting a data subscription
            The following example deletes a data subscription. Delivery stops immediately; objects already delivered remain in the bucket.

            >>> await client.delete(data_subscription_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_reporting.types.delete_data_subscription_input.DeleteDataSubscriptionInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_reporting.types.delete_data_subscription_output.DeleteDataSubscriptionOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.delete_data_subscription

            (
                output,
                http_response,
            ) = await capo_marketplace_reporting._operations.aws_marketplace_reporting.delete_data_subscription.async_delete_data_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteDataSubscription")
        )
        input_: capo_marketplace_reporting.types.delete_data_subscription_input.DeleteDataSubscriptionInput = {
            "data_subscription_identifier": data_subscription_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_reporting.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_reporting.types.list_data_subscriptions_output.ListDataSubscriptionsOutput":
        """Lists the data subscriptions owned by the calling account. Deleted subscriptions are not listed; use GetDataSubscription to retrieve a deleted subscription by its ARN.

        Args:
            max_results (int, optional): The maximum number of subscriptions to return per page.
            next_token (str, optional): Opaque pagination token from a previous response.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Listing data subscriptions
            The following example lists the active data subscriptions owned by the calling account, up to ten per page. The response carries no nextToken, so there are no further pages.

            >>> await client.list(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_reporting.types.list_data_subscriptions_input.ListDataSubscriptionsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_reporting.types.list_data_subscriptions_output.ListDataSubscriptionsOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.list_data_subscriptions

            (
                output,
                http_response,
            ) = await capo_marketplace_reporting._operations.aws_marketplace_reporting.list_data_subscriptions.async_list_data_subscriptions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListDataSubscriptions")
        )
        input_: capo_marketplace_reporting.types.list_data_subscriptions_input.ListDataSubscriptionsInput = {}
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
