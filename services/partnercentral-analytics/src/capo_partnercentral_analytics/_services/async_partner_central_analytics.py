"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#PartnerCentralAnalytics``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_partnercentral_analytics._auth._signers
import capo_partnercentral_analytics._auth._sigv4
from capo_partnercentral_analytics._auth._identity import Credentials
from capo_partnercentral_analytics._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_partnercentral_analytics._auth._zapros_handler import AuthMiddleware
from capo_partnercentral_analytics._pagination import resolve_path as _resolve_path
from capo_partnercentral_analytics._resources.partner_central_analytics.data_subscription import (
    AsyncDataSubscription,
)
from capo_partnercentral_analytics._services._aws_config import aaws_config
from capo_partnercentral_analytics._services._pipeline import (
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
    import capo_partnercentral_analytics.types.list_tags_for_resource_input
    import capo_partnercentral_analytics.types.list_tags_for_resource_output
    import capo_partnercentral_analytics.types.next_token
    import capo_partnercentral_analytics.types.s3_bucket_arn
    import capo_partnercentral_analytics.types.tag_key_list
    import capo_partnercentral_analytics.types.tag_map
    import capo_partnercentral_analytics.types.tag_resource_input
    import capo_partnercentral_analytics.types.tag_resource_output
    import capo_partnercentral_analytics.types.untag_resource_input
    import capo_partnercentral_analytics.types.untag_resource_output


class AsyncPartnerCentralAnalyticsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncPartnerCentralAnalyticsClient:
    """A client for the ``PartnerCentralAnalytics`` service.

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
        self._config = AsyncPartnerCentralAnalyticsClientConfig(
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
        self.data_subscription = AsyncDataSubscription(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncPartnerCentralAnalyticsClientConfig = config_overrides or {}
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier",
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
    ) -> "capo_partnercentral_analytics.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """Lists the tags on a data subscription owned by the calling account.

        Args:
            resource_arn (str): The ARN of the data subscription.
            catalog (str): The catalog the subscription belongs to.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.resource_not_found_exception.ResourceNotFoundException: Thrown when the requested resource does not exist
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Listing the tags on a data subscription
            The following example lists the tags on a data subscription.

            >>> await client.list_tags_for_resource(catalog='AWS', resource_arn='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_analytics.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_analytics.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_partnercentral_analytics._operations.partner_central_analytics.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_partnercentral_analytics.types.list_tags_for_resource_input.ListTagsForResourceInput = {
            "resource_arn": resource_arn,
            "catalog": catalog,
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
        resource_arn: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier",
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        tags: "capo_partnercentral_analytics.types.tag_map.TagMap",
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
    ) -> "capo_partnercentral_analytics.types.tag_resource_output.TagResourceOutput":
        """Adds or overwrites tags on a data subscription owned by the calling account.

        Args:
            resource_arn (str): The ARN of the data subscription to tag.
            catalog (str): The catalog the subscription belongs to.
            tags (dict[str, str]): The tags to add or overwrite. Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.resource_not_found_exception.ResourceNotFoundException: Thrown when the requested resource does not exist
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Adding tags to a data subscription
            The following example adds two tags to a data subscription.

            >>> await client.tag_resource(catalog='AWS', resource_arn='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde', tags={'team': 'analytics', 'environment': 'production'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_analytics.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_analytics.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.tag_resource

            (
                output,
                http_response,
            ) = await capo_partnercentral_analytics._operations.partner_central_analytics.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_partnercentral_analytics.types.tag_resource_input.TagResourceInput = {
            "resource_arn": resource_arn,
            "catalog": catalog,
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
        resource_arn: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier",
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        tag_keys: "capo_partnercentral_analytics.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
    ) -> (
        "capo_partnercentral_analytics.types.untag_resource_output.UntagResourceOutput"
    ):
        """Removes the named tag keys from a data subscription owned by the calling account.

        Args:
            resource_arn (str): The ARN of the data subscription to untag.
            catalog (str): The catalog the subscription belongs to.
            tag_keys (list[str]): The tag keys to remove.

        Raises:
            capo_partnercentral_analytics.errors.access_denied_exception.AccessDeniedException: This exception is thrown when the client is not authorized to perform an action
            capo_partnercentral_analytics.errors.bad_request_exception.BadRequestException: This exception is thrown when the request is not formatted correctly.
            capo_partnercentral_analytics.errors.internal_server_exception.InternalServerException: Thrown when an unexpected error occurs while processing the request
            capo_partnercentral_analytics.errors.resource_not_found_exception.ResourceNotFoundException: Thrown when the requested resource does not exist
            capo_partnercentral_analytics.errors.too_many_requests_exception.TooManyRequestsException: The request was denied due to request throttling. Reduce your request rate and retry with exponential backoff.
            capo_partnercentral_analytics.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Removing tags from a data subscription
            The following example removes the environment tag from a data subscription.

            >>> await client.untag_resource(catalog='AWS', resource_arn='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde', tag_keys=['environment'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_analytics.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_analytics.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_partnercentral_analytics._operations.partner_central_analytics.untag_resource

            (
                output,
                http_response,
            ) = await capo_partnercentral_analytics._operations.partner_central_analytics.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_partnercentral_analytics.types.untag_resource_input.UntagResourceInput = {
            "resource_arn": resource_arn,
            "catalog": catalog,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_data_subscription(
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

            >>> await client.create_data_subscription(catalog='AWS', dataset_name='opportunity_pipeline', delivery_method='S3', s3_arn='arn:aws:s3:::example-partner-analytics-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab')
            Creating a data subscription with tags and an idempotency token
            The following example subscribes to the ACE Leads dataset, applies tags at creation, and supplies a client token so the request can be retried safely for 24 hours.

            >>> await client.create_data_subscription(catalog='AWS', dataset_name='leads', delivery_method='S3', s3_arn='arn:aws:s3:::example-partner-analytics-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab', client_token='7d3c1f0e-5b2a-4c9d-8e6f-0a1b2c3d4e5f', tags={'team': 'analytics', 'environment': 'production'})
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

        interceptors_, options_ = self._operation_options(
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

    async def get_data_subscription(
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

            >>> await client.get_data_subscription(catalog='AWS', data_subscription_identifier='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde')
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

        interceptors_, options_ = self._operation_options(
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

    async def delete_data_subscription(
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

            >>> await client.delete_data_subscription(catalog='AWS', data_subscription_identifier='arn:aws:partnercentral::123456789012:catalog/AWS/ReportingData/Opportunity_V1/DataSubscription/ds-0123456789abcde')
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

        interceptors_, options_ = self._operation_options(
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

    async def list_data_subscriptions(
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

            >>> await client.list_data_subscriptions(catalog='AWS', max_results=10)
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

        interceptors_, options_ = self._operation_options(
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

    async def iter_list_data_subscriptions(
        self,
        *,
        catalog: "capo_partnercentral_analytics.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAnalyticsClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_partnercentral_analytics.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_analytics.types.data_subscription_summary.DataSubscriptionSummary]":
        _token = next_token
        while True:
            _response = await self.list_data_subscriptions(
                config_overrides=config_overrides,
                catalog=catalog,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("data_subscriptions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
