"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#AWSMarketplaceReporting``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_marketplace_reporting._auth._signers
import capo_marketplace_reporting._auth._sigv4
from capo_marketplace_reporting._auth._identity import Credentials
from capo_marketplace_reporting._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_marketplace_reporting._auth._zapros_handler import AuthMiddleware
from capo_marketplace_reporting._pagination import resolve_path as _resolve_path
from capo_marketplace_reporting._resources.aws_marketplace_reporting.dashboard import (
    AsyncDashboard,
)
from capo_marketplace_reporting._resources.aws_marketplace_reporting.data_subscription import (
    AsyncDataSubscription,
)
from capo_marketplace_reporting._resources.aws_marketplace_reporting.seller_dataset import (
    AsyncSellerDataset,
)
from capo_marketplace_reporting._services._aws_config import aaws_config
from capo_marketplace_reporting._services._pipeline import (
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
    import capo_marketplace_reporting.types.client_token
    import capo_marketplace_reporting.types.create_data_subscription_input
    import capo_marketplace_reporting.types.create_data_subscription_output
    import capo_marketplace_reporting.types.dashboard_identifier
    import capo_marketplace_reporting.types.data_subscription_identifier
    import capo_marketplace_reporting.types.data_subscription_summary
    import capo_marketplace_reporting.types.delete_data_subscription_input
    import capo_marketplace_reporting.types.delete_data_subscription_output
    import capo_marketplace_reporting.types.delivery_method
    import capo_marketplace_reporting.types.embedding_domains
    import capo_marketplace_reporting.types.get_buyer_dashboard_input
    import capo_marketplace_reporting.types.get_buyer_dashboard_output
    import capo_marketplace_reporting.types.get_data_subscription_input
    import capo_marketplace_reporting.types.get_data_subscription_output
    import capo_marketplace_reporting.types.kms_key_arn
    import capo_marketplace_reporting.types.list_data_subscriptions_input
    import capo_marketplace_reporting.types.list_data_subscriptions_output
    import capo_marketplace_reporting.types.list_tags_for_resource_input
    import capo_marketplace_reporting.types.list_tags_for_resource_output
    import capo_marketplace_reporting.types.next_token
    import capo_marketplace_reporting.types.s3_bucket_arn
    import capo_marketplace_reporting.types.seller_dataset_identifier
    import capo_marketplace_reporting.types.tag_key_list
    import capo_marketplace_reporting.types.tag_map
    import capo_marketplace_reporting.types.tag_resource_input
    import capo_marketplace_reporting.types.tag_resource_output
    import capo_marketplace_reporting.types.untag_resource_input
    import capo_marketplace_reporting.types.untag_resource_output


class AsyncMarketplaceReportingClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncMarketplaceReportingClient:
    """A client for the ``MarketplaceReporting`` service.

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
        self._config = AsyncMarketplaceReportingClientConfig(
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

        # resources
        self.dashboard = AsyncDashboard(self)
        self.data_subscription = AsyncDataSubscription(self)
        self.seller_dataset = AsyncSellerDataset(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncMarketplaceReportingClientConfig = config_overrides or {}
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier",
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
    ) -> "capo_marketplace_reporting.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """Lists the tags on a data subscription owned by the calling account.

        Args:
            resource_arn (str): The ARN of the data subscription.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.resource_not_found_exception.ResourceNotFoundException: The requested data subscription does not exist or is not owned by the calling account.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Listing the tags on a data subscription
            The following example lists the tags on a data subscription.

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_reporting.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_reporting.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_marketplace_reporting._operations.aws_marketplace_reporting.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_marketplace_reporting.types.list_tags_for_resource_input.ListTagsForResourceInput = {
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
        resource_arn: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier",
        tags: "capo_marketplace_reporting.types.tag_map.TagMap",
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
    ) -> "capo_marketplace_reporting.types.tag_resource_output.TagResourceOutput":
        """Adds or overwrites tags on a data subscription owned by the calling account.

        Args:
            resource_arn (str): The ARN of the data subscription to tag.
            tags (dict[str, str]): The tags to add or overwrite. Up to 50 tags; key length 1-128, value length 0-256; keys beginning with the reserved `aws:` prefix are rejected.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.resource_not_found_exception.ResourceNotFoundException: The requested data subscription does not exist or is not owned by the calling account.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Adding tags to a data subscription
            The following example adds two tags to a data subscription.

            >>> await client.tag_resource(resource_arn='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde', tags={'team': 'finance', 'environment': 'production'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_reporting.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_reporting.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.tag_resource

            (
                output,
                http_response,
            ) = await capo_marketplace_reporting._operations.aws_marketplace_reporting.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_marketplace_reporting.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier",
        tag_keys: "capo_marketplace_reporting.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
    ) -> "capo_marketplace_reporting.types.untag_resource_output.UntagResourceOutput":
        """Removes the named tag keys from a data subscription owned by the calling account.

        Args:
            resource_arn (str): The ARN of the data subscription to untag.
            tag_keys (list[str]): The tag keys to remove.

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.resource_not_found_exception.ResourceNotFoundException: The requested data subscription does not exist or is not owned by the calling account.
            capo_marketplace_reporting.errors.throttling_exception.ThrottlingException: The request was throttled. Retry with exponential backoff.
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Removing tags from a data subscription
            The following example removes the environment tag from a data subscription.

            >>> await client.untag_resource(resource_arn='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde', tag_keys=['environment'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_reporting.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_reporting.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.untag_resource

            (
                output,
                http_response,
            ) = await capo_marketplace_reporting._operations.aws_marketplace_reporting.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_marketplace_reporting.types.untag_resource_input.UntagResourceInput = {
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

    async def get_buyer_dashboard(
        self,
        *,
        dashboard_identifier: "capo_marketplace_reporting.types.dashboard_identifier.DashboardIdentifier",
        embedding_domains: "capo_marketplace_reporting.types.embedding_domains.EmbeddingDomains",
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
    ) -> "capo_marketplace_reporting.types.get_buyer_dashboard_output.GetBuyerDashboardOutput":
        """<p>Generates an embedding URL for an Amazon QuickSight dashboard for an anonymous user.</p> <note> <p>This API is available only to Amazon Web Services Organization management accounts or delegated administrators registered for the procurement insights (<code>procurement-insights.marketplace.amazonaws.com</code>) feature.</p> </note> <p>The following rules apply to a generated URL:</p> <ul> <li> <p>It contains a temporary bearer token, valid for 5 minutes after it is generated. Once redeemed within that period, it cannot be re-used again.</p> </li> <li> <p>It has a session lifetime of one hour. The 5-minute validity period runs separately from the session lifetime.</p> </li> </ul>

        Args:
            dashboard_identifier (str): <p>The ARN of the requested dashboard.</p>
            embedding_domains (list[str]): <p>Fully qualified domains that you add to the allow list for access to the generated URL that is then embedded. You can list up to two domains or subdomains in each API call. To include all subdomains under a specific domain, use <code>*</code>. For example, <code>https://*.amazon.com</code> includes all subdomains under <code>https://aws.amazon.com</code>.</p>

        Raises:
            capo_marketplace_reporting.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_marketplace_reporting.errors.bad_request_exception.BadRequestException: <p>The request is malformed, or it contains an error such as an invalid parameter. Ensure the request has all required parameters.</p>
            capo_marketplace_reporting.errors.internal_server_exception.InternalServerException: <p>The operation failed due to a server error.</p>
            capo_marketplace_reporting.errors.unauthorized_exception.UnauthorizedException: <p>You do not have permission to perform this action.</p>
            capo_marketplace_reporting.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Getting an agreements dashboard
            The following example shows how to obtain a dashboard for active agreements

            >>> await client.get_buyer_dashboard(dashboard_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/Agreement_V1/Dashboard/AgreementSummary_V1', embedding_domains=['https://*.amazon.com'])
            Getting a cost-analysis dashboard
            The following example shows how to obtain a dashboard for cost analysis

            >>> await client.get_buyer_dashboard(dashboard_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/Dashboard/CostAnalysis_V1', embedding_domains=['https://*.amazon.com'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_reporting.types.get_buyer_dashboard_input.GetBuyerDashboardInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_reporting.types.get_buyer_dashboard_output.GetBuyerDashboardOutput"
        ]:
            import capo_marketplace_reporting._operations.aws_marketplace_reporting.get_buyer_dashboard

            (
                output,
                http_response,
            ) = await capo_marketplace_reporting._operations.aws_marketplace_reporting.get_buyer_dashboard.async_get_buyer_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBuyerDashboard")
        )
        input_: capo_marketplace_reporting.types.get_buyer_dashboard_input.GetBuyerDashboardInput = {
            "dashboard_identifier": dashboard_identifier,
            "embedding_domains": embedding_domains,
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

            >>> await client.create_data_subscription(dataset_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/Dataset/BilledRevenue_V1', delivery_method='S3', s3_arn='arn:aws:s3:::example-seller-reporting-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab')
            Creating a data subscription with tags and an idempotency token
            The following example creates a subscription to the collections and disbursements dataset, applies tags at creation, and supplies a client token so the request can be retried safely for 24 hours.

            >>> await client.create_data_subscription(dataset_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/Dataset/CollectionsAndDisbursements_V1', delivery_method='S3', s3_arn='arn:aws:s3:::example-seller-reporting-bucket', kms_key_arn='arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab', client_token='7d3c1f0e-5b2a-4c9d-8e6f-0a1b2c3d4e5f', tags={'team': 'finance', 'environment': 'production'})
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

        interceptors_, options_ = self._operation_options(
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

    async def get_data_subscription(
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

            >>> await client.get_data_subscription(data_subscription_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde')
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

        interceptors_, options_ = self._operation_options(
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

    async def delete_data_subscription(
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

            >>> await client.delete_data_subscription(data_subscription_identifier='arn:aws:aws-marketplace::123456789012:AWSMarketplace/ReportingData/BillingEvent_V1/DataSubscription/ds-0123456789abcde')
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

        interceptors_, options_ = self._operation_options(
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

    async def list_data_subscriptions(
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

            >>> await client.list_data_subscriptions(max_results=10)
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

        interceptors_, options_ = self._operation_options(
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

    async def iter_list_data_subscriptions(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceReportingClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_reporting.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_reporting.types.data_subscription_summary.DataSubscriptionSummary]":
        _token = next_token
        while True:
            _response = await self.list_data_subscriptions(
                config_overrides=config_overrides,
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
