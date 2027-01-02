from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_partnercentral_analytics._auth._signers
import capo_partnercentral_analytics._auth._sigv4
from capo_partnercentral_analytics._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.client_token
    import capo_partnercentral_analytics.types.create_data_subscription_input
    import capo_partnercentral_analytics.types.create_data_subscription_output
    import capo_partnercentral_analytics.types.data_subscription_identifier
    import capo_partnercentral_analytics.types.data_subscription_summary
    import capo_partnercentral_analytics.types.dataset_name
    import capo_partnercentral_analytics.types.delete_data_subscription_input
    import capo_partnercentral_analytics.types.delete_data_subscription_output
    import capo_partnercentral_analytics.types.delivery_method
    import capo_partnercentral_analytics.types.get_data_subscription_input
    import capo_partnercentral_analytics.types.get_data_subscription_output
    import capo_partnercentral_analytics.types.kms_key_arn
    import capo_partnercentral_analytics.types.list_data_subscriptions_input
    import capo_partnercentral_analytics.types.list_data_subscriptions_output
    import capo_partnercentral_analytics.types.next_token
    import capo_partnercentral_analytics.types.s3_bucket_arn
    import capo_partnercentral_analytics.types.tag_map
    from capo_partnercentral_analytics._services.async_partner_central_analytics import (
        AsyncPartnerCentralAnalyticsClient,
        AsyncPartnerCentralAnalyticsClientConfig,
    )
    from capo_partnercentral_analytics._services.partner_central_analytics import (
        PartnerCentralAnalyticsClient,
        PartnerCentralAnalyticsClientConfig,
    )


class DataSubscription:
    def __init__(self, service: PartnerCentralAnalyticsClient) -> None:
        self._service = service

    def create(
        self,
        *,
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        dataset_name: "capo_partnercentral_analytics.types.dataset_name.DatasetName",
        delivery_method: "capo_partnercentral_analytics.types.delivery_method.DeliveryMethod",
        s3_arn: "capo_partnercentral_analytics.types.s3_bucket_arn.S3BucketArn",
        kms_key_arn: "capo_partnercentral_analytics.types.kms_key_arn.KmsKeyArn",
        config_overrides: Optional[PartnerCentralAnalyticsClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_analytics.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_partnercentral_analytics.types.tag_map.TagMap"] = None,
    ) -> "capo_partnercentral_analytics.types.create_data_subscription_output.CreateDataSubscriptionOutput":
        """Creates a data subscription that delivers a partner analytics dataset to an S3 bucket in the caller's AWS account on a schedule. The delivery destination is validated before the subscription is created: the service performs a test write to the bucket as its delivery principal using the supplied KMS key. Subscriptions are immutable; delete and recreate to change one.

        Args:
            catalog (str): The catalog the subscription belongs to.
            dataset_name (str): The name of the dataset to subscribe to.
            delivery_method (capo_partnercentral_analytics.types.delivery_method.DeliveryMethod): How the dataset is delivered.
            s3_arn (str): The ARN of the S3 bucket in the caller's account that receives deliveries.
            kms_key_arn (str): The ARN of the caller-owned KMS key used to encrypt delivered objects.
            client_token (str, optional): A unique, case-sensitive identifier that ensures the idempotency of the request. Reusing a token within 24 hours with the same parameters returns the original subscription; reusing it with different parameters is rejected.
            tags (dict[str, str], optional): Optional tags to apply to the subscription at creation (tag-on-create). Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected. The backend authorizes the tags (aws:RequestTag / aws:TagKeys) and registers them with Tagris as part of the create.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.conflict_exception.ConflictException: An active data subscription with the same dataset, delivery method, and destination already exists for the caller.
            capo_partnercentral_analytics.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: The supplied clientToken was used on a prior successful request with different parameters.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.kms_key_access_exception.KmsKeyAccessException: The KMS key is not usable by the delivery principal for the destination bucket. Check the key policy.
            capo_partnercentral_analytics.errors.s3_access_exception.S3AccessException: The destination S3 bucket is not accessible to the delivery principal. Check the bucket policy and ownership.
            capo_partnercentral_analytics.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: Creating the data subscription would exceed the per-dataset subscription quota for the caller.
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Creating a data subscription
            The following example creates a subscription that delivers the ACE Opportunity Pipeline dataset to an S3 bucket in the calling account, encrypted with a KMS key the account owns.

            >>> client.create(catalog='AWS', dataset_name='opportunity_pipeline', delivery_method='S3', s3_arn='arn:aws:s3:::example-partner-analytics-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab')
            Creating a data subscription with tags and an idempotency token
            The following example subscribes to the ACE Leads dataset, applies tags at creation, and supplies a client token so the request can be retried safely for 24 hours.

            >>> client.create(catalog='AWS', dataset_name='leads', delivery_method='S3', s3_arn='arn:aws:s3:::example-partner-analytics-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab', client_token='7d3c1f0e-5b2a-4c9d-8e6f-0a1b2c3d4e5f', tags={'team': 'analytics', 'environment': 'production'})
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_analytics.types.create_data_subscription_input.CreateDataSubscriptionInput]",
        ) -> OperationResponse[
            "capo_partnercentral_analytics.types.create_data_subscription_output.CreateDataSubscriptionOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.create_data_subscription

            output, http_response = (
                capo_partnercentral_analytics._operations.partner_central_analytics.create_data_subscription.create_data_subscription(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateDataSubscription")
        )
        input_: capo_partnercentral_analytics.types.create_data_subscription_input.CreateDataSubscriptionInput = {
            "catalog": catalog,
            "dataset_name": dataset_name,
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
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        data_subscription_identifier: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[PartnerCentralAnalyticsClientConfig] = None,
    ) -> "capo_partnercentral_analytics.types.get_data_subscription_output.GetDataSubscriptionOutput":
        """Returns the full details of a data subscription owned by the calling account, including its delivery status and how far delivery has progressed.

        Args:
            catalog (str): The catalog the subscription belongs to.
            data_subscription_identifier (str): The ARN of the data subscription.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.resource_not_found_exception.ResourceNotFoundException: Thrown when the requested resource does not exist
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Getting a data subscription
            The following example returns a data subscription whose delivery is active, including the extract date through which data has been delivered and when the most recent delivery cycle finished.

            >>> client.read(catalog='AWS', data_subscription_identifier='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde')
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_analytics.types.get_data_subscription_input.GetDataSubscriptionInput]",
        ) -> OperationResponse[
            "capo_partnercentral_analytics.types.get_data_subscription_output.GetDataSubscriptionOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.get_data_subscription

            output, http_response = (
                capo_partnercentral_analytics._operations.partner_central_analytics.get_data_subscription.get_data_subscription(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetDataSubscription")
        )
        input_: capo_partnercentral_analytics.types.get_data_subscription_input.GetDataSubscriptionInput = {
            "catalog": catalog,
            "data_subscription_identifier": data_subscription_identifier,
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
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        data_subscription_identifier: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[PartnerCentralAnalyticsClientConfig] = None,
    ) -> "capo_partnercentral_analytics.types.delete_data_subscription_output.DeleteDataSubscriptionOutput":
        """Deletes a data subscription owned by the calling account. Delivery stops immediately; data already delivered stays in the caller's bucket. Deleting an already-deleted subscription succeeds.

        Args:
            catalog (str): The catalog the subscription belongs to.
            data_subscription_identifier (str): The ARN of the data subscription to delete.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.resource_not_found_exception.ResourceNotFoundException: Thrown when the requested resource does not exist
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Deleting a data subscription
            The following example deletes a data subscription. Delivery stops immediately; objects already delivered remain in the bucket.

            >>> client.delete(catalog='AWS', data_subscription_identifier='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde')
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_analytics.types.delete_data_subscription_input.DeleteDataSubscriptionInput]",
        ) -> OperationResponse[
            "capo_partnercentral_analytics.types.delete_data_subscription_output.DeleteDataSubscriptionOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.delete_data_subscription

            output, http_response = (
                capo_partnercentral_analytics._operations.partner_central_analytics.delete_data_subscription.delete_data_subscription(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteDataSubscription")
        )
        input_: capo_partnercentral_analytics.types.delete_data_subscription_input.DeleteDataSubscriptionInput = {
            "catalog": catalog,
            "data_subscription_identifier": data_subscription_identifier,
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
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        config_overrides: Optional[PartnerCentralAnalyticsClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_partnercentral_analytics.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_analytics.types.list_data_subscriptions_output.ListDataSubscriptionsOutput":
        """Lists the data subscriptions owned by the calling account in the given catalog. Deleted subscriptions are not listed; use GetDataSubscription to retrieve a deleted subscription by its ARN.

        Args:
            catalog (str): The catalog whose subscriptions to list.
            max_results (int, optional): The maximum number of subscriptions to return per page.
            next_token (str, optional): Opaque pagination token from a previous response.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Listing data subscriptions
            The following example lists the data subscriptions owned by the calling account in the AWS catalog, up to ten per page. One subscription is active and the other is still receiving its initial delivery. The response carries no nextToken, so there are no further pages.

            >>> client.list(catalog='AWS', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_partnercentral_analytics.types.list_data_subscriptions_input.ListDataSubscriptionsInput]",
        ) -> OperationResponse[
            "capo_partnercentral_analytics.types.list_data_subscriptions_output.ListDataSubscriptionsOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.list_data_subscriptions

            output, http_response = (
                capo_partnercentral_analytics._operations.partner_central_analytics.list_data_subscriptions.list_data_subscriptions(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListDataSubscriptions")
        )
        input_: capo_partnercentral_analytics.types.list_data_subscriptions_input.ListDataSubscriptionsInput = {
            "catalog": catalog
        }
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
    def __init__(self, service: AsyncPartnerCentralAnalyticsClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        dataset_name: "capo_partnercentral_analytics.types.dataset_name.DatasetName",
        delivery_method: "capo_partnercentral_analytics.types.delivery_method.DeliveryMethod",
        s3_arn: "capo_partnercentral_analytics.types.s3_bucket_arn.S3BucketArn",
        kms_key_arn: "capo_partnercentral_analytics.types.kms_key_arn.KmsKeyArn",
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_analytics.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_partnercentral_analytics.types.tag_map.TagMap"] = None,
    ) -> "capo_partnercentral_analytics.types.create_data_subscription_output.CreateDataSubscriptionOutput":
        """Creates a data subscription that delivers a partner analytics dataset to an S3 bucket in the caller's AWS account on a schedule. The delivery destination is validated before the subscription is created: the service performs a test write to the bucket as its delivery principal using the supplied KMS key. Subscriptions are immutable; delete and recreate to change one.

        Args:
            catalog (str): The catalog the subscription belongs to.
            dataset_name (str): The name of the dataset to subscribe to.
            delivery_method (capo_partnercentral_analytics.types.delivery_method.DeliveryMethod): How the dataset is delivered.
            s3_arn (str): The ARN of the S3 bucket in the caller's account that receives deliveries.
            kms_key_arn (str): The ARN of the caller-owned KMS key used to encrypt delivered objects.
            client_token (str, optional): A unique, case-sensitive identifier that ensures the idempotency of the request. Reusing a token within 24 hours with the same parameters returns the original subscription; reusing it with different parameters is rejected.
            tags (dict[str, str], optional): Optional tags to apply to the subscription at creation (tag-on-create). Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected. The backend authorizes the tags (aws:RequestTag / aws:TagKeys) and registers them with Tagris as part of the create.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.conflict_exception.ConflictException: An active data subscription with the same dataset, delivery method, and destination already exists for the caller.
            capo_partnercentral_analytics.errors.idempotent_parameter_mismatch_exception.IdempotentParameterMismatchException: The supplied clientToken was used on a prior successful request with different parameters.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.kms_key_access_exception.KmsKeyAccessException: The KMS key is not usable by the delivery principal for the destination bucket. Check the key policy.
            capo_partnercentral_analytics.errors.s3_access_exception.S3AccessException: The destination S3 bucket is not accessible to the delivery principal. Check the bucket policy and ownership.
            capo_partnercentral_analytics.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: Creating the data subscription would exceed the per-dataset subscription quota for the caller.
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Creating a data subscription
            The following example creates a subscription that delivers the ACE Opportunity Pipeline dataset to an S3 bucket in the calling account, encrypted with a KMS key the account owns.

            >>> await client.create(catalog='AWS', dataset_name='opportunity_pipeline', delivery_method='S3', s3_arn='arn:aws:s3:::example-partner-analytics-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab')
            Creating a data subscription with tags and an idempotency token
            The following example subscribes to the ACE Leads dataset, applies tags at creation, and supplies a client token so the request can be retried safely for 24 hours.

            >>> await client.create(catalog='AWS', dataset_name='leads', delivery_method='S3', s3_arn='arn:aws:s3:::example-partner-analytics-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab', client_token='7d3c1f0e-5b2a-4c9d-8e6f-0a1b2c3d4e5f', tags={'team': 'analytics', 'environment': 'production'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_analytics.types.create_data_subscription_input.CreateDataSubscriptionInput]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_analytics.types.create_data_subscription_output.CreateDataSubscriptionOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.create_data_subscription

            (
                output,
                http_response,
            ) = await capo_partnercentral_analytics._operations.partner_central_analytics.create_data_subscription.async_create_data_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateDataSubscription")
        )
        input_: capo_partnercentral_analytics.types.create_data_subscription_input.CreateDataSubscriptionInput = {
            "catalog": catalog,
            "dataset_name": dataset_name,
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
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        data_subscription_identifier: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
    ) -> "capo_partnercentral_analytics.types.get_data_subscription_output.GetDataSubscriptionOutput":
        """Returns the full details of a data subscription owned by the calling account, including its delivery status and how far delivery has progressed.

        Args:
            catalog (str): The catalog the subscription belongs to.
            data_subscription_identifier (str): The ARN of the data subscription.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.resource_not_found_exception.ResourceNotFoundException: Thrown when the requested resource does not exist
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Getting a data subscription
            The following example returns a data subscription whose delivery is active, including the extract date through which data has been delivered and when the most recent delivery cycle finished.

            >>> await client.read(catalog='AWS', data_subscription_identifier='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_analytics.types.get_data_subscription_input.GetDataSubscriptionInput]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_analytics.types.get_data_subscription_output.GetDataSubscriptionOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.get_data_subscription

            (
                output,
                http_response,
            ) = await capo_partnercentral_analytics._operations.partner_central_analytics.get_data_subscription.async_get_data_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetDataSubscription")
        )
        input_: capo_partnercentral_analytics.types.get_data_subscription_input.GetDataSubscriptionInput = {
            "catalog": catalog,
            "data_subscription_identifier": data_subscription_identifier,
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
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        data_subscription_identifier: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
    ) -> "capo_partnercentral_analytics.types.delete_data_subscription_output.DeleteDataSubscriptionOutput":
        """Deletes a data subscription owned by the calling account. Delivery stops immediately; data already delivered stays in the caller's bucket. Deleting an already-deleted subscription succeeds.

        Args:
            catalog (str): The catalog the subscription belongs to.
            data_subscription_identifier (str): The ARN of the data subscription to delete.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.resource_not_found_exception.ResourceNotFoundException: Thrown when the requested resource does not exist
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Deleting a data subscription
            The following example deletes a data subscription. Delivery stops immediately; objects already delivered remain in the bucket.

            >>> await client.delete(catalog='AWS', data_subscription_identifier='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_analytics.types.delete_data_subscription_input.DeleteDataSubscriptionInput]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_analytics.types.delete_data_subscription_output.DeleteDataSubscriptionOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.delete_data_subscription

            (
                output,
                http_response,
            ) = await capo_partnercentral_analytics._operations.partner_central_analytics.delete_data_subscription.async_delete_data_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteDataSubscription")
        )
        input_: capo_partnercentral_analytics.types.delete_data_subscription_input.DeleteDataSubscriptionInput = {
            "catalog": catalog,
            "data_subscription_identifier": data_subscription_identifier,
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
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_partnercentral_analytics.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_analytics.types.list_data_subscriptions_output.ListDataSubscriptionsOutput":
        """Lists the data subscriptions owned by the calling account in the given catalog. Deleted subscriptions are not listed; use GetDataSubscription to retrieve a deleted subscription by its ARN.

        Args:
            catalog (str): The catalog whose subscriptions to list.
            max_results (int, optional): The maximum number of subscriptions to return per page.
            next_token (str, optional): Opaque pagination token from a previous response.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Listing data subscriptions
            The following example lists the data subscriptions owned by the calling account in the AWS catalog, up to ten per page. One subscription is active and the other is still receiving its initial delivery. The response carries no nextToken, so there are no further pages.

            >>> await client.list(catalog='AWS', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_analytics.types.list_data_subscriptions_input.ListDataSubscriptionsInput]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_analytics.types.list_data_subscriptions_output.ListDataSubscriptionsOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.list_data_subscriptions

            (
                output,
                http_response,
            ) = await capo_partnercentral_analytics._operations.partner_central_analytics.list_data_subscriptions.async_list_data_subscriptions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListDataSubscriptions")
        )
        input_: capo_partnercentral_analytics.types.list_data_subscriptions_input.ListDataSubscriptionsInput = {
            "catalog": catalog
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
