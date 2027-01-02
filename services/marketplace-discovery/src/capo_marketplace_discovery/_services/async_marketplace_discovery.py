"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#AWSMarketplaceDiscovery``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_marketplace_discovery._auth._signers
import capo_marketplace_discovery._auth._sigv4
from capo_marketplace_discovery._auth._identity import Credentials
from capo_marketplace_discovery._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_marketplace_discovery._auth._zapros_handler import AuthMiddleware
from capo_marketplace_discovery._pagination import resolve_path as _resolve_path
from capo_marketplace_discovery._services._aws_config import aaws_config
from capo_marketplace_discovery._services._pipeline import (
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
    import capo_marketplace_discovery.types.batch_get_offer_input
    import capo_marketplace_discovery.types.batch_get_offer_output
    import capo_marketplace_discovery.types.batch_get_offer_request_entry_list
    import capo_marketplace_discovery.types.batch_get_product_input
    import capo_marketplace_discovery.types.batch_get_product_output
    import capo_marketplace_discovery.types.batch_get_product_request_entry_list
    import capo_marketplace_discovery.types.facet_type_list
    import capo_marketplace_discovery.types.fulfillment_option
    import capo_marketplace_discovery.types.get_listing_input
    import capo_marketplace_discovery.types.get_listing_output
    import capo_marketplace_discovery.types.get_offer_input
    import capo_marketplace_discovery.types.get_offer_output
    import capo_marketplace_discovery.types.get_offer_set_input
    import capo_marketplace_discovery.types.get_offer_set_output
    import capo_marketplace_discovery.types.get_offer_terms_input
    import capo_marketplace_discovery.types.get_offer_terms_output
    import capo_marketplace_discovery.types.get_principal_offer_input
    import capo_marketplace_discovery.types.get_principal_offer_output
    import capo_marketplace_discovery.types.get_principal_offer_terms_input
    import capo_marketplace_discovery.types.get_principal_offer_terms_output
    import capo_marketplace_discovery.types.get_product_input
    import capo_marketplace_discovery.types.get_product_output
    import capo_marketplace_discovery.types.list_fulfillment_options_input
    import capo_marketplace_discovery.types.list_fulfillment_options_output
    import capo_marketplace_discovery.types.list_listing_attributes_input
    import capo_marketplace_discovery.types.list_listing_attributes_output
    import capo_marketplace_discovery.types.list_purchase_options_input
    import capo_marketplace_discovery.types.list_purchase_options_output
    import capo_marketplace_discovery.types.listing_attribute_results
    import capo_marketplace_discovery.types.listing_attribute_type_list
    import capo_marketplace_discovery.types.listing_facet_list
    import capo_marketplace_discovery.types.listing_id
    import capo_marketplace_discovery.types.listing_summary
    import capo_marketplace_discovery.types.locale
    import capo_marketplace_discovery.types.max_results
    import capo_marketplace_discovery.types.next_token
    import capo_marketplace_discovery.types.offer_id
    import capo_marketplace_discovery.types.offer_set_id
    import capo_marketplace_discovery.types.offer_term
    import capo_marketplace_discovery.types.principal_offer_id
    import capo_marketplace_discovery.types.principal_offer_term
    import capo_marketplace_discovery.types.product_id
    import capo_marketplace_discovery.types.purchase_option_filter_list
    import capo_marketplace_discovery.types.purchase_option_summary
    import capo_marketplace_discovery.types.search_facet_type
    import capo_marketplace_discovery.types.search_facets_input
    import capo_marketplace_discovery.types.search_facets_output
    import capo_marketplace_discovery.types.search_filter_list
    import capo_marketplace_discovery.types.search_listings_input
    import capo_marketplace_discovery.types.search_listings_output
    import capo_marketplace_discovery.types.search_listings_sort_by
    import capo_marketplace_discovery.types.search_listings_sort_order
    import capo_marketplace_discovery.types.search_text


class AsyncMarketplaceDiscoveryClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncMarketplaceDiscoveryClient:
    """A client for the ``MarketplaceDiscovery`` service.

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
        self._config = AsyncMarketplaceDiscoveryClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncMarketplaceDiscoveryClientConfig = config_overrides or {}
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

    async def batch_get_offer(
        self,
        *,
        requests: "capo_marketplace_discovery.types.batch_get_offer_request_entry_list.BatchGetOfferRequestEntryList",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
    ) -> "capo_marketplace_discovery.types.batch_get_offer_output.BatchGetOfferOutput":
        """<p>Retrieves multiple offers in one call. The operation returns partial results: the offers that were found are in <code>offers</code>, and failures for individual offer IDs are in <code>errors</code>. An empty <code>errors</code> list means that every requested offer was returned.</p>

        Args:
            requests (list[capo_marketplace_discovery.types.batch_get_offer_request_entry.BatchGetOfferRequestEntry]): <p>The offers to retrieve. Each entry contains an offer ID and its own locale. Offer IDs must be unique within a request.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve multiple offers with partial success (one id not found)

            >>> await client.batch_get_offer(requests=[{'locale': 'en-US', 'offerId': 'offer-sampleContractId'}, {'locale': 'en-US', 'offerId': 'offer-doesNotExist'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.batch_get_offer_input.BatchGetOfferInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.batch_get_offer_output.BatchGetOfferOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.batch_get_offer

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.batch_get_offer.async_batch_get_offer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetOffer")
        )
        input_: capo_marketplace_discovery.types.batch_get_offer_input.BatchGetOfferInput = {
            "requests": requests
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_product(
        self,
        *,
        requests: "capo_marketplace_discovery.types.batch_get_product_request_entry_list.BatchGetProductRequestEntryList",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
    ) -> "capo_marketplace_discovery.types.batch_get_product_output.BatchGetProductOutput":
        """<p>Retrieves multiple products in one call. The operation returns partial results: the products that were found are in <code>products</code>, and failures for individual product IDs are in <code>errors</code>. An empty <code>errors</code> list means that every requested product was returned.</p>

        Args:
            requests (list[capo_marketplace_discovery.types.batch_get_product_request_entry.BatchGetProductRequestEntry]): <p>The products to retrieve. Each entry contains a product ID and its own locale. Product IDs must be unique within a request.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve multiple products with partial success (one id not found)

            >>> await client.batch_get_product(requests=[{'locale': 'en-US', 'productId': 'prod-sampleSaasId'}, {'locale': 'en-US', 'productId': 'prod-doesNotExist'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.batch_get_product_input.BatchGetProductInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.batch_get_product_output.BatchGetProductOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.batch_get_product

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.batch_get_product.async_batch_get_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetProduct")
        )
        input_: capo_marketplace_discovery.types.batch_get_product_input.BatchGetProductInput = {
            "requests": requests
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_listing(
        self,
        *,
        listing_id: "capo_marketplace_discovery.types.listing_id.ListingId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
    ) -> "capo_marketplace_discovery.types.get_listing_output.GetListingOutput":
        """<p>Provides details about a listing, such as descriptions, badges, categories, pricing model summaries, reviews, and associated products and offers.</p>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            listing_id (str): <p>The unique identifier of the listing to retrieve.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            GetListing for SaaS listing

            >>> await client.get_listing(locale='en-US', listing_id='prodview-sampleSaasId')
            GetListing for AMI listing with video

            >>> await client.get_listing(locale='en-US', listing_id='prodview-sampleAmiId')
            GetListing for multi-product listing

            >>> await client.get_listing(locale='en-US', listing_id='prodview-sampleMultiProductId')
            GetListing for listing available without a subscription

            >>> await client.get_listing(locale='en-US', listing_id='prodview-sampleNoSubscriptionId')
            GetListing for listing not available for new subscriptions

            >>> await client.get_listing(locale='en-US', listing_id='prodview-sampleUnavailableId')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.get_listing_input.GetListingInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.get_listing_output.GetListingOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.get_listing

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.get_listing.async_get_listing(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetListing")
        )
        input_: capo_marketplace_discovery.types.get_listing_input.GetListingInput = {
            "listing_id": listing_id
        }
        if locale is not None:
            input_["locale"] = locale

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_offer(
        self,
        *,
        offer_id: "capo_marketplace_discovery.types.offer_id.OfferId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
    ) -> "capo_marketplace_discovery.types.get_offer_output.GetOfferOutput":
        """<p>Provides details about an offer, such as the pricing model, seller of record, availability dates, badges, and associated products.</p>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            offer_id (str): <p>The unique identifier of the offer to retrieve.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetOffer for Contract Pricing offer

            >>> await client.get_offer(locale='en-US', offer_id='offer-sampleContractId')
            Invoke GetOffer for an amendment offer

            >>> await client.get_offer(locale='en-US', offer_id='offer-sampleContractId')
            Invoke GetOffer for Usage Pricing offer

            >>> await client.get_offer(locale='en-US', offer_id='offer-sampleUsageId')
            Invoke GetOffer for BYOL Pricing offer

            >>> await client.get_offer(locale='en-US', offer_id='offer-sampleByolId')
            Invoke GetOffer for FREE Pricing offer

            >>> await client.get_offer(locale='en-US', offer_id='offer-sampleFreeId')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.get_offer_input.GetOfferInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.get_offer_output.GetOfferOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.get_offer

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.get_offer.async_get_offer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOffer")
        )
        input_: capo_marketplace_discovery.types.get_offer_input.GetOfferInput = {
            "offer_id": offer_id
        }
        if locale is not None:
            input_["locale"] = locale

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_offer_set(
        self,
        *,
        offer_set_id: "capo_marketplace_discovery.types.offer_set_id.OfferSetId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
    ) -> "capo_marketplace_discovery.types.get_offer_set_output.GetOfferSetOutput":
        """<p>Provides details about an offer set, which is a bundle of offers across multiple products. Includes the seller, availability dates, buyer notes, and associated product-offer pairs.</p>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            offer_set_id (str): <p>The unique identifier of the offer set to retrieve.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get offer set with multiple products

            >>> await client.get_offer_set(locale='en-US', offer_set_id='offerset-sampleId')
            Get offer set with only required fields

            >>> await client.get_offer_set(offer_set_id='offerset-sampleMinimalId')
            Get offer set that never expires from a first-party seller

            >>> await client.get_offer_set(locale='en-US', offer_set_id='offerset-samplePerpetualId')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.get_offer_set_input.GetOfferSetInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.get_offer_set_output.GetOfferSetOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.get_offer_set

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.get_offer_set.async_get_offer_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOfferSet")
        )
        input_: capo_marketplace_discovery.types.get_offer_set_input.GetOfferSetInput = {
            "offer_set_id": offer_set_id
        }
        if locale is not None:
            input_["locale"] = locale

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_offer_terms(
        self,
        *,
        offer_id: "capo_marketplace_discovery.types.offer_id.OfferId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_discovery.types.get_offer_terms_output.GetOfferTermsOutput":
        """<p>Retrieves the terms attached to an offer, such as pricing terms (usage-based, contract, Bring Your Own License (BYOL), free trial), legal terms, payment schedules, validity terms, support terms, and renewal terms. The operation returns results in pages. Use <code>nextToken</code> to retrieve the next page.</p>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            offer_id (str): <p>The unique identifier of the offer whose terms to retrieve.</p>
            max_results (int, optional): <p>The maximum number of terms to return in each call. If you omit this field, the default is 10. Use <code>nextToken</code> to retrieve the next page.</p>
            next_token (str, optional): <p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            GetOfferTerms for Usage-based ML Model offer

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleUsageBasedId')
            GetOfferTerms for Usage-based offer with regional pricing

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleRegionalPricingId')
            GetOfferTerms for BYOL offer

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleByolId')
            GetOfferTerms for configurable upfront pricing

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleConfigUpfrontId')
            GetOfferTerms for free trial offer

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleFreeTrialId')
            GetOfferTerms for recurring payment

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleRecurringId')
            GetOfferTerms for variable payment

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleVariableId')
            GetOfferTerms for variable payment with payment requests approved on creation

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleVariableAutoApproveId')
            GetOfferTerms for renewal term

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleRenewalId')
            GetOfferTerms for renewal term with fixed percentage

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleRenewalFixedId')
            GetOfferTerms for renewal term with identical pricing (no price increase)

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleRenewalNoPriceIncreaseId')
            GetOfferTerms for support term

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleSupportId')
            GetOfferTerms for validity term with dates

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleValidityId')
            GetOfferTerms for net payment term

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleNetPaymentId')
            GetOfferTerms for commitment term with usage-based and configurable upfront pricing

            >>> await client.get_offer_terms(locale='en-US', offer_id='offer-sampleCommitmentId')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.get_offer_terms_input.GetOfferTermsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.get_offer_terms_output.GetOfferTermsOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.get_offer_terms

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.get_offer_terms.async_get_offer_terms(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOfferTerms")
        )
        input_: capo_marketplace_discovery.types.get_offer_terms_input.GetOfferTermsInput = {
            "offer_id": offer_id
        }
        if locale is not None:
            input_["locale"] = locale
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

    async def iter_get_offer_terms(
        self,
        *,
        offer_id: "capo_marketplace_discovery.types.offer_id.OfferId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_discovery.types.offer_term.OfferTerm]":
        _token = next_token
        while True:
            _response = await self.get_offer_terms(
                config_overrides=config_overrides,
                locale=locale,
                offer_id=offer_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("offer_terms",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_principal_offer(
        self,
        *,
        principal_offer_id: "capo_marketplace_discovery.types.principal_offer_id.PrincipalOfferId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
    ) -> "capo_marketplace_discovery.types.get_principal_offer_output.GetPrincipalOfferOutput":
        """<p>Provides details about a principal offer, such as the seller of record, availability dates, and badges.</p>

        Args:
            principal_offer_id (str): <p>The unique identifier of the principal offer to retrieve.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetPrincipalOffer for a principal offer

            >>> await client.get_principal_offer(locale='en-US', principal_offer_id='po-samplePrincipalOfferId')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.get_principal_offer_input.GetPrincipalOfferInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.get_principal_offer_output.GetPrincipalOfferOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.get_principal_offer

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.get_principal_offer.async_get_principal_offer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPrincipalOffer")
        )
        input_: capo_marketplace_discovery.types.get_principal_offer_input.GetPrincipalOfferInput = {
            "principal_offer_id": principal_offer_id
        }
        if locale is not None:
            input_["locale"] = locale

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_principal_offer_terms(
        self,
        *,
        principal_offer_id: "capo_marketplace_discovery.types.principal_offer_id.PrincipalOfferId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_discovery.types.get_principal_offer_terms_output.GetPrincipalOfferTermsOutput":
        """<p>Retrieves the terms attached to a principal offer, such as discount pricing terms, validity terms, and legal terms. The operation returns results in pages. Use <code>nextToken</code> to retrieve the next page.</p>

        Args:
            principal_offer_id (str): <p>The unique identifier of the principal offer whose terms to retrieve.</p>
            max_results (int, optional): <p>The maximum number of terms to return in each call. If you omit this field, the default is 10. Use <code>nextToken</code> to retrieve the next page.</p>
            next_token (str, optional): <p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            GetPrincipalOfferTerms for a principal offer with discount, validity, and legal terms

            >>> await client.get_principal_offer_terms(locale='en-US', principal_offer_id='po-samplePrincipalOfferId')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.get_principal_offer_terms_input.GetPrincipalOfferTermsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.get_principal_offer_terms_output.GetPrincipalOfferTermsOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.get_principal_offer_terms

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.get_principal_offer_terms.async_get_principal_offer_terms(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPrincipalOfferTerms")
        )
        input_: capo_marketplace_discovery.types.get_principal_offer_terms_input.GetPrincipalOfferTermsInput = {
            "principal_offer_id": principal_offer_id
        }
        if locale is not None:
            input_["locale"] = locale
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

    async def iter_get_principal_offer_terms(
        self,
        *,
        principal_offer_id: "capo_marketplace_discovery.types.principal_offer_id.PrincipalOfferId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_discovery.types.principal_offer_term.PrincipalOfferTerm]":
        _token = next_token
        while True:
            _response = await self.get_principal_offer_terms(
                config_overrides=config_overrides,
                locale=locale,
                principal_offer_id=principal_offer_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("terms",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_product(
        self,
        *,
        product_id: "capo_marketplace_discovery.types.product_id.ProductId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
    ) -> "capo_marketplace_discovery.types.get_product_output.GetProductOutput":
        """<p>Provides details about a product, such as descriptions, highlights, categories, fulfillment option summaries, promotional media, and seller engagement options.</p>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            product_id (str): <p>The unique identifier of the product to retrieve.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            GetProduct for SaaS product with DEPLOYED status

            >>> await client.get_product(locale='en-US', product_id='prod-sampleSaasId')
            GetProduct for AMI product with NOT_DEPLOYED status

            >>> await client.get_product(locale='en-US', product_id='prod-sampleAmiId')
            GetProduct for professional services with NOT_APPLICABLE status

            >>> await client.get_product(locale='en-US', product_id='prod-sampleProServId')
            GetProduct for product available without a subscription

            >>> await client.get_product(locale='en-US', product_id='prod-sampleNoSubscriptionId')
            GetProduct for product not available for new subscriptions

            >>> await client.get_product(locale='en-US', product_id='prod-sampleUnavailableId')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.get_product_input.GetProductInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.get_product_output.GetProductOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.get_product

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.get_product.async_get_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProduct")
        )
        input_: capo_marketplace_discovery.types.get_product_input.GetProductInput = {
            "product_id": product_id
        }
        if locale is not None:
            input_["locale"] = locale

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_fulfillment_options(
        self,
        *,
        product_id: "capo_marketplace_discovery.types.product_id.ProductId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_discovery.types.list_fulfillment_options_output.ListFulfillmentOptionsOutput":
        """<p>Retrieves the fulfillment options available for a product, including deployment details such as version information, operating systems, usage instructions, and release notes. The operation returns results in pages. Use <code>nextToken</code> to retrieve the next page.</p>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            product_id (str): <p>The unique identifier of the product for which to list fulfillment options.</p>
            max_results (int, optional): <p>The maximum number of fulfillment options to return in each call. If you omit this field, the default is 25. Use <code>nextToken</code> to retrieve the next page.</p>
            next_token (str, optional): <p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List AMI Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleAmiId')
            List API Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleApiId')
            List API Fulfillment Options with Agentic Commerce

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleApiAgenticCommerceId')
            List API Fulfillment Options with Agentic Commerce using an AWS KMS key

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleApiAgenticCommerceKmsId')
            List CloudFormation Template Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleCftId')
            List Container Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleContainerId')
            List Helm Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleHelmId')
            List EKS Add-On Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleEksId')
            List EC2 Image Builder Component Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleImageBuilderId')
            List Data Exchange Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleDataExchangeId')
            List Professional Services Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleProServId')
            List SaaS Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleSaasId')
            List SageMaker Algorithm Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleSmAlgoId')
            List SageMaker Model Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleSmModelId')
            List ECR Public Fulfillment Options

            >>> await client.list_fulfillment_options(locale='en-US', product_id='prod-sampleEcrPublicId')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.list_fulfillment_options_input.ListFulfillmentOptionsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.list_fulfillment_options_output.ListFulfillmentOptionsOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.list_fulfillment_options

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.list_fulfillment_options.async_list_fulfillment_options(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFulfillmentOptions")
        )
        input_: capo_marketplace_discovery.types.list_fulfillment_options_input.ListFulfillmentOptionsInput = {
            "product_id": product_id
        }
        if locale is not None:
            input_["locale"] = locale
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

    async def iter_list_fulfillment_options(
        self,
        *,
        product_id: "capo_marketplace_discovery.types.product_id.ProductId",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_discovery.types.fulfillment_option.FulfillmentOption]":
        _token = next_token
        while True:
            _response = await self.list_fulfillment_options(
                config_overrides=config_overrides,
                locale=locale,
                product_id=product_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("fulfillment_options",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_listing_attributes(
        self,
        *,
        listing_id: "capo_marketplace_discovery.types.listing_id.ListingId",
        attribute_types: "capo_marketplace_discovery.types.listing_attribute_type_list.ListingAttributeTypeList",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        max_results: Optional[
            "capo_marketplace_discovery.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_discovery.types.list_listing_attributes_output.ListListingAttributesOutput":
        """<p>Retrieves the requested attributes for a listing, including case studies and trust center information. The operation returns results in pages. Use <code>nextToken</code> to retrieve the next page.</p> <important> <p> <b>Do not depend on the order of attribute types in the response.</b> The order does not follow the order of the values in <code>attributeTypes</code>. The service does not guarantee any order between attribute types, and the order can change without notice. You should identify each entry by the attribute type it contains instead of relying on its position in the list.</p> </important>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            listing_id (str): <p>The unique identifier of the listing whose attributes are requested.</p>
            attribute_types (list[capo_marketplace_discovery.types.listing_attribute_type.ListingAttributeType]): <p>The attribute types to retrieve. Specify one or more of the following values:</p> <dl> <dt>CASE_STUDY</dt> <dd> <p>Case studies associated with the listing.</p> </dd> <dt>SPECIALIZATION_DETAIL</dt> <dd> <p>Specializations earned for the listing.</p> </dd> <dt>TRUST_CENTER_CERTIFICATION</dt> <dd> <p>Trust center certifications associated with the listing.</p> </dd> <dt>TRUST_CENTER_CONTROL</dt> <dd> <p>Trust center controls associated with the listing.</p> </dd> <dt>TRUST_CENTER_DOCUMENT</dt> <dd> <p>Trust center documents associated with the listing.</p> </dd> <dt>TRUST_CENTER_FAQ</dt> <dd> <p>The trust center FAQ associated with the listing.</p> </dd> <dt>TRUST_CENTER_SOURCE</dt> <dd> <p>Trust center sources associated with the listing.</p> </dd> <dt>TRUST_CENTER_UPDATE</dt> <dd> <p>Trust center updates associated with the listing.</p> </dd> </dl> <p>The order of these values does not control the order of attribute types in the response.</p>
            max_results (int, optional): <p>The maximum number of attributes to return in each call. If you omit this field, the default is 25. Use <code>nextToken</code> to retrieve the next page.</p>
            next_token (str, optional): <p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource doesn't exist. Verify that the identifier is correct.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List case studies for a listing

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['CASE_STUDY'])
            List case studies with pagination

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['CASE_STUDY'], max_results=1)
            List specializations for a listing

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['SPECIALIZATION_DETAIL'])
            Request multiple Trust Center attribute types

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['TRUST_CENTER_SOURCE', 'TRUST_CENTER_CERTIFICATION', 'TRUST_CENTER_DOCUMENT'], max_results=25)
            List a Trust Center certification

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['TRUST_CENTER_CERTIFICATION'])
            List a Trust Center document that requires access

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['TRUST_CENTER_DOCUMENT'])
            List a view-only Trust Center document

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['TRUST_CENTER_DOCUMENT'])
            List a downloadable Trust Center document

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['TRUST_CENTER_DOCUMENT'])
            List Trust Center controls

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['TRUST_CENTER_CONTROL'])
            List a Trust Center frequently asked question

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['TRUST_CENTER_FAQ'])
            List Trust Center updates

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleListingId', attribute_types=['TRUST_CENTER_UPDATE'])
            Valid attribute types that do not apply to the listing

            >>> await client.list_listing_attributes(locale='en-US', listing_id='prodview-sampleNonApplicableId', attribute_types=['TRUST_CENTER_CERTIFICATION'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.list_listing_attributes_input.ListListingAttributesInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.list_listing_attributes_output.ListListingAttributesOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.list_listing_attributes

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.list_listing_attributes.async_list_listing_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListListingAttributes")
        )
        input_: capo_marketplace_discovery.types.list_listing_attributes_input.ListListingAttributesInput = {
            "listing_id": listing_id,
            "attribute_types": attribute_types,
        }
        if locale is not None:
            input_["locale"] = locale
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

    async def iter_list_listing_attributes(
        self,
        *,
        listing_id: "capo_marketplace_discovery.types.listing_id.ListingId",
        attribute_types: "capo_marketplace_discovery.types.listing_attribute_type_list.ListingAttributeTypeList",
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        max_results: Optional[
            "capo_marketplace_discovery.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_discovery.types.listing_attribute_results.ListingAttributeResults]":
        _token = next_token
        while True:
            _response = await self.list_listing_attributes(
                config_overrides=config_overrides,
                locale=locale,
                listing_id=listing_id,
                attribute_types=attribute_types,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("listing_attributes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_purchase_options(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        filters: Optional[
            "capo_marketplace_discovery.types.purchase_option_filter_list.PurchaseOptionFilterList"
        ] = None,
        max_results: Optional[
            "capo_marketplace_discovery.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_discovery.types.list_purchase_options_output.ListPurchaseOptionsOutput":
        """<p>Retrieves the purchase options (offers, offer sets, and principal offers) available to you. You can filter results by product, seller, purchase option type, visibility scope, and availability status. The operation returns results in pages. Use <code>nextToken</code> to retrieve the next page.</p> <note> <p>You must include at least one of the following filters in the request: a <code>PRODUCT_ID</code> filter to specify the product for which to retrieve purchase options, or a <code>VISIBILITY_SCOPE</code> filter to retrieve purchase options by visibility.</p> </note>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            filters (list[capo_marketplace_discovery.types.purchase_option_filter.PurchaseOptionFilter], optional): <p>Filters to narrow the results. A result must match every filter. Within one filter, a result matches if it has any of the values.</p>
            max_results (int, optional): <p>The maximum number of purchase options to return in each call. If you omit this field, the default is 25. Use <code>nextToken</code> to retrieve the next page.</p>
            next_token (str, optional): <p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Filter by Product ID

            >>> await client.list_purchase_options(locale='en-US', filters=[{'filterType': 'PRODUCT_ID', 'filterValues': ['prod-sampleOfferId']}])
            Filter by Seller with Private Offerset

            >>> await client.list_purchase_options(locale='en-US', filters=[{'filterType': 'SELLER_OF_RECORD_PROFILE_ID', 'filterValues': ['seller-sampleResellerId']}, {'filterType': 'PURCHASE_OPTION_TYPE', 'filterValues': ['OFFERSET']}, {'filterType': 'VISIBILITY_SCOPE', 'filterValues': ['PRIVATE']}])
            Filter by Seller with Principal Offer

            >>> await client.list_purchase_options(locale='en-US', filters=[{'filterType': 'SELLER_OF_RECORD_PROFILE_ID', 'filterValues': ['seller-sampleSellerId']}, {'filterType': 'PURCHASE_OPTION_TYPE', 'filterValues': ['PRINCIPAL_OFFER']}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.list_purchase_options_input.ListPurchaseOptionsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.list_purchase_options_output.ListPurchaseOptionsOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.list_purchase_options

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.list_purchase_options.async_list_purchase_options(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPurchaseOptions")
        )
        input_: capo_marketplace_discovery.types.list_purchase_options_input.ListPurchaseOptionsInput = {}
        if locale is not None:
            input_["locale"] = locale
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

    async def iter_list_purchase_options(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        filters: Optional[
            "capo_marketplace_discovery.types.purchase_option_filter_list.PurchaseOptionFilterList"
        ] = None,
        max_results: Optional[
            "capo_marketplace_discovery.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_discovery.types.purchase_option_summary.PurchaseOptionSummary]":
        _token = next_token
        while True:
            _response = await self.list_purchase_options(
                config_overrides=config_overrides,
                locale=locale,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("purchase_options",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def search_facets(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        search_text: Optional[
            "capo_marketplace_discovery.types.search_text.SearchText"
        ] = None,
        filters: Optional[
            "capo_marketplace_discovery.types.search_filter_list.SearchFilterList"
        ] = None,
        facet_types: Optional[
            "capo_marketplace_discovery.types.facet_type_list.FacetTypeList"
        ] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_discovery.types.search_facets_output.SearchFacetsOutput":
        """<p>Retrieves the available facet values for filtering listings, such as categories, pricing models, fulfillment option types, publishers, and customer ratings. Each facet value includes a count of matching listings.</p>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            search_text (str, optional): <p>The search query text to filter listings before retrieving facets.</p>
            filters (list[capo_marketplace_discovery.types.search_filter.SearchFilter], optional): <p>Filters to apply before retrieving facets. A result must match every filter. Within one filter, a result matches if it has any of the values.</p>
            facet_types (list[capo_marketplace_discovery.types.search_facet_type.SearchFacetType], optional): <p>The facet types to retrieve. If you omit this field or leave it empty, the service returns all available facets. The values for each facet type are as follows:</p> <dl> <dt>AVERAGE_CUSTOMER_RATING</dt> <dd> <p>Average customer ratings. To filter by rating, use <code>MIN_AVERAGE_CUSTOMER_RATING</code> and <code>MAX_AVERAGE_CUSTOMER_RATING</code>.</p> </dd> <dt>CATEGORY</dt> <dd> <p>Category identifiers.</p> </dd> <dt>CERTIFICATES</dt> <dd> <p>Certification identifiers, such as <code>ISO_27001</code> or <code>SOC2_TYPE_2</code>.</p> </dd> <dt>DEPLOYED_ON_AWS</dt> <dd> <p>The single value <code>DEPLOYED_ON_AWS</code>, for listings whose products are deployed on AWS infrastructure.</p> </dd> <dt>FULFILLMENT_OPTION_TYPE</dt> <dd> <p>Fulfillment option types, such as <code>SAAS</code>, <code>AMAZON_MACHINE_IMAGE</code>, or <code>CONTAINER</code>.</p> </dd> <dt>NUMBER_OF_PRODUCTS</dt> <dd> <p> <code>SINGLE_PRODUCT</code> for single-product listings and <code>MULTI_PRODUCT</code> for multi-product solutions.</p> </dd> <dt>PAYMENT_PROTOCOL</dt> <dd> <p> <code>PaymentProtocolType</code> values, such as <code>X402</code>.</p> </dd> <dt>PRICING_MODEL</dt> <dd> <p>Pricing models, such as <code>BYOL</code> or <code>USAGE</code>.</p> </dd> <dt>PRICING_UNIT</dt> <dd> <p>Pricing units, such as <code>USERS</code>, <code>HOSTS</code>, or <code>REQUESTS</code>.</p> </dd> <dt>PUBLISHER</dt> <dd> <p>Publisher identifiers.</p> </dd> <dt>SELLER_ENGAGEMENT</dt> <dd> <p> <code>SellerEngagementType</code> values, such as <code>BUY_NOW</code> or <code>REQUEST_FOR_DEMO</code>.</p> </dd> <dt>SPECIALIZATION</dt> <dd> <p>Specialization identifiers.</p> </dd> <dt>SPECIALIZATION_CATEGORY</dt> <dd> <p>Specialization category identifiers.</p> </dd> <dt>TRUST_CENTER</dt> <dd> <p>The single value <code>HAS_TRUST_CENTER</code>, for listings that have a trust center.</p> </dd> </dl>
            next_token (str, optional): <p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get facets for machine learning category
            Retrieve available facet values for listings in the machine learning category

            >>> await client.search_facets(locale='en-US', search_text='analytics', filters=[{'filterType': 'CATEGORY', 'filterValues': ['machine-learning']}], facet_types=['FULFILLMENT_OPTION_TYPE', 'PRICING_MODEL'])
            Get facets with term and rating range filters
            Retrieve facets for security listings with ratings between 3.0 and 5.0 stars

            >>> await client.search_facets(locale='en-US', filters=[{'filterType': 'CATEGORY', 'filterValues': ['security']}, {'filterType': 'MIN_AVERAGE_CUSTOMER_RATING', 'filterValues': ['3.0']}, {'filterType': 'MAX_AVERAGE_CUSTOMER_RATING', 'filterValues': ['5.0']}], facet_types=['PRICING_MODEL', 'AVERAGE_CUSTOMER_RATING'])
            Get specialization facets
            Retrieve specialization and specialization category facets for listings that earned the Travel and Hospitality Services Competency

            >>> await client.search_facets(locale='en-US', filters=[{'filterType': 'SPECIALIZATION', 'filterValues': ['spec-0ae8wm2xxde76e']}], facet_types=['SPECIALIZATION', 'SPECIALIZATION_CATEGORY'])
            Get certification facets
            Retrieve certification values available for filtering

            >>> await client.search_facets(locale='en-US', facet_types=['CERTIFICATES'])
            Get Trust Center availability facets
            Retrieve Trust Center availability for filtering

            >>> await client.search_facets(locale='en-US', facet_types=['TRUST_CENTER'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.search_facets_input.SearchFacetsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.search_facets_output.SearchFacetsOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.search_facets

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.search_facets.async_search_facets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchFacets")
        )
        input_: capo_marketplace_discovery.types.search_facets_input.SearchFacetsInput = {}
        if locale is not None:
            input_["locale"] = locale
        if search_text is not None:
            input_["search_text"] = search_text
        if filters is not None:
            input_["filters"] = filters
        if facet_types is not None:
            input_["facet_types"] = facet_types
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_facets(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        search_text: Optional[
            "capo_marketplace_discovery.types.search_text.SearchText"
        ] = None,
        filters: Optional[
            "capo_marketplace_discovery.types.search_filter_list.SearchFilterList"
        ] = None,
        facet_types: Optional[
            "capo_marketplace_discovery.types.facet_type_list.FacetTypeList"
        ] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[tuple[capo_marketplace_discovery.types.search_facet_type.SearchFacetType, capo_marketplace_discovery.types.listing_facet_list.ListingFacetList]]":
        _token = next_token
        while True:
            _response = await self.search_facets(
                config_overrides=config_overrides,
                locale=locale,
                search_text=search_text,
                filters=filters,
                facet_types=facet_types,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("listing_facets",))
            for _k, _v in (_page or {}).items():
                yield (_k, _v)
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def search_listings(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        search_text: Optional[
            "capo_marketplace_discovery.types.search_text.SearchText"
        ] = None,
        filters: Optional[
            "capo_marketplace_discovery.types.search_filter_list.SearchFilterList"
        ] = None,
        max_results: Optional[
            "capo_marketplace_discovery.types.max_results.MaxResults"
        ] = None,
        sort_by: Optional[
            "capo_marketplace_discovery.types.search_listings_sort_by.SearchListingsSortBy"
        ] = None,
        sort_order: Optional[
            "capo_marketplace_discovery.types.search_listings_sort_order.SearchListingsSortOrder"
        ] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_discovery.types.search_listings_output.SearchListingsOutput":
        """<p>Searches for listings that match your search criteria and filters. You can search by keyword, filter by category, pricing model, fulfillment type, and other attributes, and sort results by relevance or customer rating. The operation returns results in pages. Use <code>nextToken</code> to retrieve the next page.</p>

        Args:
            locale (str, optional): <p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>
            search_text (str, optional): <p>The search query text to find relevant listings.</p>
            filters (list[capo_marketplace_discovery.types.search_filter.SearchFilter], optional): <p>Filters to narrow search results. A result must match every filter. Within one filter, a result matches if it has any of the values.</p>
            max_results (int, optional): <p>The maximum number of listings to return in each call. If you omit this field, the default is 25. Use <code>nextToken</code> to retrieve the next page.</p>
            sort_by (capo_marketplace_discovery.types.search_listings_sort_by.SearchListingsSortBy, optional): <p>The field to sort results by. If you do not specify a value, the service sorts by <code>RELEVANCE</code>. This field has one of the following values:</p> <dl> <dt>AVERAGE_CUSTOMER_RATING</dt> <dd> <p>Sorts by average customer rating.</p> </dd> <dt>RELEVANCE</dt> <dd> <p>Sorts by relevance to the search query.</p> </dd> </dl>
            sort_order (capo_marketplace_discovery.types.search_listings_sort_order.SearchListingsSortOrder, optional): <p>The sort direction. If you do not specify a value, the service sorts in <code>DESCENDING</code> order. This field has one of the following values:</p> <dl> <dt>ASCENDING</dt> <dd> <p>Sorts from lowest to highest.</p> </dd> <dt>DESCENDING</dt> <dd> <p>Sorts from highest to lowest.</p> </dd> </dl>
            next_token (str, optional): <p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>

        Raises:
            capo_marketplace_discovery.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. For the permissions that each operation requires, see <a href="https://docs.aws.amazon.com/marketplace/latest/developerguide/discovery-api-access-control.html">Access control for the AWS Marketplace Discovery API</a> in the <i>AWS Marketplace Developer Guide</i>.</p>
            capo_marketplace_discovery.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of the request.</p>
            capo_marketplace_discovery.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and retry.</p>
            capo_marketplace_discovery.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check the <code>reason</code> field for the constraint that failed.</p>
            capo_marketplace_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Search for machine learning listings
            Search for ISO 27001 certified SaaS listings in the machine learning category, sorted by relevance

            >>> await client.search_listings(locale='en-US', search_text='computer vision', filters=[{'filterType': 'CATEGORY', 'filterValues': ['machine-learning']}, {'filterType': 'FULFILLMENT_OPTION_TYPE', 'filterValues': ['SAAS']}, {'filterType': 'CERTIFICATES', 'filterValues': ['ISO_27001']}], max_results=25, sort_by='RELEVANCE', sort_order='DESCENDING')
            Search listings with a Trust Center source and no certifications
            Return Trust Center source information when no certifications are available

            >>> await client.search_listings(locale='en-US', search_text='security', filters=[{'filterType': 'TRUST_CENTER', 'filterValues': ['HAS_TRUST_CENTER']}], max_results=1)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_discovery.types.search_listings_input.SearchListingsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_discovery.types.search_listings_output.SearchListingsOutput"
        ]:
            import capo_marketplace_discovery._operations.aws_marketplace_discovery.search_listings

            (
                output,
                http_response,
            ) = await capo_marketplace_discovery._operations.aws_marketplace_discovery.search_listings.async_search_listings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchListings")
        )
        input_: capo_marketplace_discovery.types.search_listings_input.SearchListingsInput = {}
        if locale is not None:
            input_["locale"] = locale
        if search_text is not None:
            input_["search_text"] = search_text
        if filters is not None:
            input_["filters"] = filters
        if max_results is not None:
            input_["max_results"] = max_results
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_listings(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceDiscoveryClientConfig] = None,
        locale: Optional["capo_marketplace_discovery.types.locale.Locale"] = None,
        search_text: Optional[
            "capo_marketplace_discovery.types.search_text.SearchText"
        ] = None,
        filters: Optional[
            "capo_marketplace_discovery.types.search_filter_list.SearchFilterList"
        ] = None,
        max_results: Optional[
            "capo_marketplace_discovery.types.max_results.MaxResults"
        ] = None,
        sort_by: Optional[
            "capo_marketplace_discovery.types.search_listings_sort_by.SearchListingsSortBy"
        ] = None,
        sort_order: Optional[
            "capo_marketplace_discovery.types.search_listings_sort_order.SearchListingsSortOrder"
        ] = None,
        next_token: Optional[
            "capo_marketplace_discovery.types.next_token.NextToken"
        ] = None,
    ) -> (
        "AsyncIterator[capo_marketplace_discovery.types.listing_summary.ListingSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.search_listings(
                config_overrides=config_overrides,
                locale=locale,
                search_text=search_text,
                filters=filters,
                max_results=max_results,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("listing_summaries",))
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
