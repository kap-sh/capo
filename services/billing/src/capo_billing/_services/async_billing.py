"""Generated from Smithy shape ``com.amazonaws.billing#AWSBilling``."""

import datetime
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_billing._auth._signers
import capo_billing._auth._sigv4
from capo_billing._auth._identity import Credentials
from capo_billing._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_billing._auth._zapros_handler import AuthMiddleware
from capo_billing._pagination import resolve_path as _resolve_path
from capo_billing._services._aws_config import aaws_config
from capo_billing._services._pipeline import (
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
    import capo_billing.types.account_id
    import capo_billing.types.active_time_range
    import capo_billing.types.additional_recipients
    import capo_billing.types.approver_details
    import capo_billing.types.arn_string
    import capo_billing.types.associate_contract_request
    import capo_billing.types.associate_contract_response
    import capo_billing.types.associate_source_views_request
    import capo_billing.types.associate_source_views_response
    import capo_billing.types.attestation_client_token
    import capo_billing.types.attestation_details
    import capo_billing.types.billing_feature
    import capo_billing.types.billing_feature_filters
    import capo_billing.types.billing_features
    import capo_billing.types.billing_preferences_per_key
    import capo_billing.types.billing_view_arn
    import capo_billing.types.billing_view_arn_list
    import capo_billing.types.billing_view_description
    import capo_billing.types.billing_view_list_element
    import capo_billing.types.billing_view_name
    import capo_billing.types.billing_view_segment_time_range
    import capo_billing.types.billing_view_segments_list_element
    import capo_billing.types.billing_view_source_views_list
    import capo_billing.types.billing_view_type_list
    import capo_billing.types.billing_views_max_results
    import capo_billing.types.business_support_account_charge
    import capo_billing.types.business_support_billing_month
    import capo_billing.types.business_support_subscription_contract
    import capo_billing.types.cancel_contractual_investment_attestation_request
    import capo_billing.types.cancel_contractual_investment_attestation_response
    import capo_billing.types.cancellation_reason
    import capo_billing.types.client_token
    import capo_billing.types.contract_document_id
    import capo_billing.types.contract_summary
    import capo_billing.types.create_billing_view_request
    import capo_billing.types.create_billing_view_response
    import capo_billing.types.create_contractual_investment_attestation_request
    import capo_billing.types.create_contractual_investment_attestation_response
    import capo_billing.types.credit_allocation_history_entry
    import capo_billing.types.credit_id
    import capo_billing.types.delete_billing_view_request
    import capo_billing.types.delete_billing_view_response
    import capo_billing.types.disassociate_contract_request
    import capo_billing.types.disassociate_contract_response
    import capo_billing.types.disassociate_source_views_request
    import capo_billing.types.disassociate_source_views_response
    import capo_billing.types.enterprise_support_billing_month
    import capo_billing.types.expression
    import capo_billing.types.get_billing_preferences_request
    import capo_billing.types.get_billing_preferences_response
    import capo_billing.types.get_billing_view_request
    import capo_billing.types.get_billing_view_response
    import capo_billing.types.get_contract_information_request
    import capo_billing.types.get_contract_information_response
    import capo_billing.types.get_credit_allocation_history_request
    import capo_billing.types.get_credit_allocation_history_response
    import capo_billing.types.get_credits_request
    import capo_billing.types.get_credits_response
    import capo_billing.types.get_enterprise_support_charge_summary_request
    import capo_billing.types.get_enterprise_support_charge_summary_response
    import capo_billing.types.get_enterprise_support_contract_details_request
    import capo_billing.types.get_enterprise_support_contract_details_response
    import capo_billing.types.get_resource_policy_request
    import capo_billing.types.get_resource_policy_response
    import capo_billing.types.identifier_string
    import capo_billing.types.investment
    import capo_billing.types.investment_attestation
    import capo_billing.types.investment_summary
    import capo_billing.types.linked_account_charge
    import capo_billing.types.list_billing_view_segments_request
    import capo_billing.types.list_billing_view_segments_response
    import capo_billing.types.list_billing_views_request
    import capo_billing.types.list_billing_views_response
    import capo_billing.types.list_business_support_account_charges_request
    import capo_billing.types.list_business_support_account_charges_response
    import capo_billing.types.list_business_support_subscription_history_request
    import capo_billing.types.list_business_support_subscription_history_response
    import capo_billing.types.list_contracts_request
    import capo_billing.types.list_contracts_response
    import capo_billing.types.list_contractual_investment_attestations_request
    import capo_billing.types.list_contractual_investment_attestations_response
    import capo_billing.types.list_contractual_investment_summaries_request
    import capo_billing.types.list_contractual_investment_summaries_response
    import capo_billing.types.list_contractual_investments_request
    import capo_billing.types.list_contractual_investments_response
    import capo_billing.types.list_enterprise_support_linked_account_charges_request
    import capo_billing.types.list_enterprise_support_linked_account_charges_response
    import capo_billing.types.list_source_views_for_billing_view_request
    import capo_billing.types.list_source_views_for_billing_view_response
    import capo_billing.types.list_tags_for_resource_request
    import capo_billing.types.list_tags_for_resource_response
    import capo_billing.types.page_token
    import capo_billing.types.promo_code
    import capo_billing.types.redeem_credits_request
    import capo_billing.types.redeem_credits_response
    import capo_billing.types.resource_arn
    import capo_billing.types.resource_tag_key_list
    import capo_billing.types.resource_tag_list
    import capo_billing.types.split_credit_request
    import capo_billing.types.split_credit_response
    import capo_billing.types.split_portions
    import capo_billing.types.string_searches
    import capo_billing.types.tag_resource_request
    import capo_billing.types.tag_resource_response
    import capo_billing.types.transfer_credit_request
    import capo_billing.types.transfer_credit_response
    import capo_billing.types.untag_resource_request
    import capo_billing.types.untag_resource_response
    import capo_billing.types.update_billing_preferences_request
    import capo_billing.types.update_billing_preferences_response
    import capo_billing.types.update_billing_view_request
    import capo_billing.types.update_billing_view_response


class AsyncBillingClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncBillingClient:
    """A client for the ``Billing`` service.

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
        self._config = AsyncBillingClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncBillingClientConfig = config_overrides or {}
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

    async def associate_contract(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        contract_document_id: "capo_billing.types.contract_document_id.ContractDocumentId",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.associate_contract_response.AssociateContractResponse":
        """<p>Private Pricing contracts let eligible payer accounts manage private pricing agreements with Amazon Web Services. This operation associates a private pricing contract with the caller's Amazon Web Services account. The caller must be a payer (management) account listed on the contract. This operation is idempotent, so retrying a request that already succeeded is safe.</p>

        Args:
            contract_arn (str): <p>The Amazon Resource Name (ARN) of the contract to associate with your account.</p>
            contract_document_id (str): <p>The contract ID from the contract document. It can be found in the top right corner of your contract's pages. This value confirms that you have access to the contract you are associating.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke AssociateContract

            >>> await client.associate_contract(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333', contract_document_id='CC OTH XXXXXXXX XXXX TR')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.associate_contract_request.AssociateContractRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.associate_contract_response.AssociateContractResponse"
        ]:
            import capo_billing._operations.aws_billing.associate_contract

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.associate_contract.async_associate_contract(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_billing.types.associate_contract_request.AssociateContractRequest",
        ) -> dict[str, Any]:
            import capo_billing.types.associate_contract_request

            return capo_billing.types.associate_contract_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("AssociateContract", redact_input=_redact_input),
        )
        input_: capo_billing.types.associate_contract_request.AssociateContractRequest = {
            "contract_arn": contract_arn,
            "contract_document_id": contract_document_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_source_views(
        self,
        *,
        arn: "capo_billing.types.billing_view_arn.BillingViewArn",
        source_views: "capo_billing.types.billing_view_source_views_list.BillingViewSourceViewsList",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.associate_source_views_response.AssociateSourceViewsResponse":
        """<p> Associates one or more source billing views with an existing billing view. This allows creating aggregate billing views that combine data from multiple sources. </p>

        Args:
            arn (str): <p> The Amazon Resource Name (ARN) of the billing view to associate source views with. </p>
            source_views (list[str]): <p>A list of ARNs of the source billing views to associate. Source views can be of the following types:</p> <ul> <li> <p> <code>PRIMARY</code> - The billing view that contains all cost management data associated with an account.</p> </li> <li> <p> <code>CUSTOM</code> - A billing view that a customer creates from one or more source views.</p> </li> <li> <p> <code>BILLING_GROUP</code> - The billing view for an Billing Conductor billing group.</p> </li> <li> <p> <code>BILLING_TRANSFER</code> - The billing view for the billing data that a bill transfer account is financially responsible for.</p> </li> <li> <p> <code>BILLING_TRANSFER_SHOWBACK</code> - The billing view for billing data configured for showback or chargeback purposes.</p> </li> </ul>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> Exception thrown when a billing view's health status prevents an operation from being performed. This may occur if the billing view is in a state other than <code>HEALTHY</code>.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit of resources you can create, or exceeded the size of an individual resource. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke AssociateSourceViews

            >>> await client.associate_source_views(arn='arn:aws:billing::123456789012:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899', source_views=['arn:aws:billing::123456789012:billingview/primary', 'arn:aws:billing::123456789012:billingview/custom-d3f9c7e4-8b2f-4a6e-9d3b-2f7c8a1e5f6d'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.associate_source_views_request.AssociateSourceViewsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.associate_source_views_response.AssociateSourceViewsResponse"
        ]:
            import capo_billing._operations.aws_billing.associate_source_views

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.associate_source_views.async_associate_source_views(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateSourceViews")
        )
        input_: capo_billing.types.associate_source_views_request.AssociateSourceViewsRequest = {
            "arn": arn,
            "source_views": source_views,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_contractual_investment_attestation(
        self,
        *,
        attestation_id: "capo_billing.types.identifier_string.IdentifierString",
        contract_arn: "capo_billing.types.arn_string.ArnString",
        reason: "capo_billing.types.cancellation_reason.CancellationReason",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.cancel_contractual_investment_attestation_response.CancelContractualInvestmentAttestationResponse":
        """<p>Cancels a contractual investment attestation. This operation is idempotent, so retrying is safe. You can cancel an attestation only while it is still pending (its <code>isCancellable</code> value is <code>true</code>).</p>

        Args:
            attestation_id (str): <p>The identifier of the investment attestation to cancel.</p>
            contract_arn (str): <p>The Amazon Resource Name (ARN) of the contract that contains the attested investment.</p>
            reason (str): <p>The reason for the cancellation. This value can be 1 to 80 characters.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CancelContractualInvestmentAttestation

            >>> await client.cancel_contractual_investment_attestation(attestation_id='a1b2c3d4-5678-90ab-cdef-111122223333', contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333', reason='Example cancellation reason')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.cancel_contractual_investment_attestation_request.CancelContractualInvestmentAttestationRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.cancel_contractual_investment_attestation_response.CancelContractualInvestmentAttestationResponse"
        ]:
            import capo_billing._operations.aws_billing.cancel_contractual_investment_attestation

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.cancel_contractual_investment_attestation.async_cancel_contractual_investment_attestation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelContractualInvestmentAttestation")
        )
        input_: capo_billing.types.cancel_contractual_investment_attestation_request.CancelContractualInvestmentAttestationRequest = {
            "attestation_id": attestation_id,
            "contract_arn": contract_arn,
            "reason": reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_billing_view(
        self,
        *,
        name: "capo_billing.types.billing_view_name.BillingViewName",
        source_views: "capo_billing.types.billing_view_source_views_list.BillingViewSourceViewsList",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        description: Optional[
            "capo_billing.types.billing_view_description.BillingViewDescription"
        ] = None,
        data_filter_expression: Optional[
            "capo_billing.types.expression.Expression"
        ] = None,
        client_token: Optional["capo_billing.types.client_token.ClientToken"] = None,
        resource_tags: Optional[
            "capo_billing.types.resource_tag_list.ResourceTagList"
        ] = None,
    ) -> "capo_billing.types.create_billing_view_response.CreateBillingViewResponse":
        """<p> Creates a billing view with the specified billing view attributes. </p>

        Args:
            name (str): <p> The name of the billing view. </p>
            description (str, optional): <p> The description of the billing view. </p>
            source_views (list[str]): <p>A list of billing views used as the data source for the custom billing view. Source views can be of the following types:</p> <ul> <li> <p> <code>PRIMARY</code> - The billing view that contains all cost management data associated with an account.</p> </li> <li> <p> <code>CUSTOM</code> - A billing view that a customer creates from one or more source views.</p> </li> <li> <p> <code>BILLING_GROUP</code> - The billing view for an Billing Conductor billing group.</p> </li> <li> <p> <code>BILLING_TRANSFER</code> - The billing view for the billing data that a bill transfer account is financially responsible for.</p> </li> <li> <p> <code>BILLING_TRANSFER_SHOWBACK</code> - The billing view for billing data configured for showback or chargeback purposes.</p> </li> </ul>
            data_filter_expression (capo_billing.types.expression.Expression, optional): <p> See <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_billing_Expression.html">Expression</a>. Billing view only supports <code>LINKED_ACCOUNT</code>, <code>Tags</code>, and <code>CostCategories</code>. </p>
            client_token (str, optional): <p>A unique, case-sensitive identifier you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. If the original request completes successfully, any subsequent retries complete successfully without performing any further actions with an idempotent request. </p>
            resource_tags (list[capo_billing.types.resource_tag.ResourceTag], optional): <p>A list of key value map specifying tags associated to the billing view being created. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> Exception thrown when a billing view's health status prevents an operation from being performed. This may occur if the billing view is in a state other than <code>HEALTHY</code>.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit of resources you can create, or exceeded the size of an individual resource. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CreateBillingView

            >>> await client.create_billing_view(name='Example Custom Billing View', source_views=['arn:aws:billing::123456789101:billingview/primary'], description='Custom Billing View Example', data_filter_expression={'dimensions': {'key': 'LINKED_ACCOUNT', 'values': ['000000000000']}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.create_billing_view_request.CreateBillingViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.create_billing_view_response.CreateBillingViewResponse"
        ]:
            import capo_billing._operations.aws_billing.create_billing_view

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.create_billing_view.async_create_billing_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_billing.types.create_billing_view_request.CreateBillingViewRequest",
        ) -> dict[str, Any]:
            import capo_billing.types.create_billing_view_request

            return capo_billing.types.create_billing_view_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateBillingView", redact_input=_redact_input),
        )
        input_: capo_billing.types.create_billing_view_request.CreateBillingViewRequest = {
            "name": name,
            "source_views": source_views,
        }
        if description is not None:
            input_["description"] = description
        if data_filter_expression is not None:
            input_["data_filter_expression"] = data_filter_expression
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_contractual_investment_attestation(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        investment_summary_id: "capo_billing.types.identifier_string.IdentifierString",
        investment_id: "capo_billing.types.identifier_string.IdentifierString",
        contract_document_id: "capo_billing.types.contract_document_id.ContractDocumentId",
        approver_details: "capo_billing.types.approver_details.ApproverDetails",
        attestation_details: "capo_billing.types.attestation_details.AttestationDetails",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        investment_disbursed_at: Optional[datetime.datetime] = None,
        additional_recipients: Optional[
            "capo_billing.types.additional_recipients.AdditionalRecipients"
        ] = None,
        client_token: Optional[
            "capo_billing.types.attestation_client_token.AttestationClientToken"
        ] = None,
    ) -> "capo_billing.types.create_contractual_investment_attestation_response.CreateContractualInvestmentAttestationResponse":
        """<p>Creates an attestation that claims an investment award for a completed milestone or outcome within a private pricing contract. Supply a <code>clientToken</code> to make the request idempotent so a safe retry does not create a duplicate attestation. This operation starts an asynchronous review and returns an <code>attestationId</code> while the attestation is pending.</p>

        Args:
            contract_arn (str): <p>The Amazon Resource Name (ARN) of the contract that contains the investment being attested.</p>
            investment_summary_id (str): <p>The identifier of the investment summary being attested. This is the parent to the investmentId.</p>
            investment_id (str): <p>The identifier of the investment (outcome) being attested.</p>
            contract_document_id (str): <p>The contract ID from the contract document, located in the top-right corner of the private pricing contract pages. This value confirms that you have access to the contract.</p>
            approver_details (capo_billing.types.approver_details.ApproverDetails): <p>The details of the executive who authorized the attestation, under the terms of the private pricing contract. The executive receives a click-to-accept email to confirm the attestation.</p>
            investment_disbursed_at (datetime.datetime, optional): <p>The date on which the investment is disbursed to the investment accounts. The disbursement date is subject to review timelines.</p>
            attestation_details (capo_billing.types.attestation_details.AttestationDetails): <p>The details of the attestation, including the value being claimed and how the resulting investment is distributed across investment accounts.</p>
            additional_recipients (list[capo_billing.types.additional_recipient.AdditionalRecipient], optional): <p>The email addresses to copy as viewers on the executive approval request.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry completes without performing any further actions.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CreateContractualInvestmentAttestation with a direct amount

            >>> await client.create_contractual_investment_attestation(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333', investment_summary_id='Example-Investment-Summary-Id', investment_id='Investment-Id', contract_document_id='CC OTH XXXXXXXX XXXX TR', approver_details={'name': 'First-Name Last-Name', 'title': 'Title', 'email': 'first-name.last-name@example.com'}, attestation_details={'attestationValue': {'attestationAmount': {'currencyCode': 'USD', 'currencyAmount': '1.00'}}, 'investmentDistributions': [{'accountId': '123456789012', 'investmentAmount': {'currencyCode': 'USD', 'currencyAmount': '1.00'}}]}, investment_disbursed_at=1199923200, additional_recipients=[{'email': 'recipient@example.com'}], client_token='c0ffee00-1234-4abc-9def-0123456789ab')
            Invoke CreateContractualInvestmentAttestation with a flat rate multiplier

            >>> await client.create_contractual_investment_attestation(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333', investment_summary_id='Example-Investment-Summary-Id', investment_id='Investment-Id', contract_document_id='CC OTH XXXXXXXX XXXX TR', approver_details={'name': 'First-Name Last-Name', 'title': 'Title', 'email': 'first-name.last-name@example.com'}, attestation_details={'attestationValue': {'attestationQuantities': [{'attestationVolume': '3', 'attestationUnit': 'Example attestation unit'}]}, 'investmentDistributions': [{'accountId': '123456789012', 'investmentAmount': {'currencyCode': 'USD', 'currencyAmount': '1500.00'}}]}, investment_disbursed_at=1199923200, client_token='c0ffee00-1234-4abc-9def-0123456789ac')
            Invoke CreateContractualInvestmentAttestation with a percentage multiplier

            >>> await client.create_contractual_investment_attestation(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333', investment_summary_id='Example-Investment-Summary-Id', investment_id='Investment-Id', contract_document_id='CC OTH XXXXXXXX XXXX TR', approver_details={'name': 'First-Name Last-Name', 'title': 'Title', 'email': 'first-name.last-name@example.com'}, attestation_details={'attestationValue': {'attestationQuantities': [{'attestationVolume': '1000', 'attestationUnit': 'Example attestation unit'}]}, 'investmentDistributions': [{'accountId': '123456789012', 'investmentAmount': {'currencyCode': 'USD', 'currencyAmount': '150.00'}}]}, investment_disbursed_at=1199923200, client_token='c0ffee00-1234-4abc-9def-0123456789ad')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.create_contractual_investment_attestation_request.CreateContractualInvestmentAttestationRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.create_contractual_investment_attestation_response.CreateContractualInvestmentAttestationResponse"
        ]:
            import capo_billing._operations.aws_billing.create_contractual_investment_attestation

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.create_contractual_investment_attestation.async_create_contractual_investment_attestation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_billing.types.create_contractual_investment_attestation_request.CreateContractualInvestmentAttestationRequest",
        ) -> dict[str, Any]:
            import capo_billing.types.create_contractual_investment_attestation_request

            return capo_billing.types.create_contractual_investment_attestation_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateContractualInvestmentAttestation", redact_input=_redact_input
            ),
        )
        input_: capo_billing.types.create_contractual_investment_attestation_request.CreateContractualInvestmentAttestationRequest = {
            "contract_arn": contract_arn,
            "investment_summary_id": investment_summary_id,
            "investment_id": investment_id,
            "contract_document_id": contract_document_id,
            "approver_details": approver_details,
            "attestation_details": attestation_details,
        }
        if investment_disbursed_at is not None:
            input_["investment_disbursed_at"] = investment_disbursed_at
        if additional_recipients is not None:
            input_["additional_recipients"] = additional_recipients
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_billing_view(
        self,
        *,
        arn: "capo_billing.types.billing_view_arn.BillingViewArn",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        force: Optional[bool] = None,
    ) -> "capo_billing.types.delete_billing_view_response.DeleteBillingViewResponse":
        """<p>Deletes the specified billing view.</p>

        Args:
            arn (str): <p> The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. </p>
            force (bool, optional): <p> If set to true, forces deletion of the billing view even if it has derived resources (e.g. other billing views or budgets). Use with caution as this may break dependent resources. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke DeleteBillingView

            >>> await client.delete_billing_view(arn='arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.delete_billing_view_request.DeleteBillingViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.delete_billing_view_response.DeleteBillingViewResponse"
        ]:
            import capo_billing._operations.aws_billing.delete_billing_view

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.delete_billing_view.async_delete_billing_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBillingView")
        )
        input_: capo_billing.types.delete_billing_view_request.DeleteBillingViewRequest = {
            "arn": arn
        }
        if force is not None:
            input_["force"] = force

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_contract(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> (
        "capo_billing.types.disassociate_contract_response.DisassociateContractResponse"
    ):
        """<p>Removes the association between a private pricing contract and your Amazon Web Services account. The account must have been associated with the contract previously. This operation is idempotent, so retrying is safe.</p>

        Args:
            contract_arn (str): <p>The Amazon Resource Name (ARN) of the contract to disassociate from your account.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke DisassociateContract

            >>> await client.disassociate_contract(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.disassociate_contract_request.DisassociateContractRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.disassociate_contract_response.DisassociateContractResponse"
        ]:
            import capo_billing._operations.aws_billing.disassociate_contract

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.disassociate_contract.async_disassociate_contract(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateContract")
        )
        input_: capo_billing.types.disassociate_contract_request.DisassociateContractRequest = {
            "contract_arn": contract_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_source_views(
        self,
        *,
        arn: "capo_billing.types.billing_view_arn.BillingViewArn",
        source_views: "capo_billing.types.billing_view_source_views_list.BillingViewSourceViewsList",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.disassociate_source_views_response.DisassociateSourceViewsResponse":
        """<p> Removes the association between one or more source billing views and an existing billing view. This allows modifying the composition of aggregate billing views. </p>

        Args:
            arn (str): <p> The Amazon Resource Name (ARN) of the billing view to disassociate source views from. </p>
            source_views (list[str]): <p> A list of ARNs of the source billing views to disassociate. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> Exception thrown when a billing view's health status prevents an operation from being performed. This may occur if the billing view is in a state other than <code>HEALTHY</code>.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke DisassociateSourceViews

            >>> await client.disassociate_source_views(arn='arn:aws:billing::123456789012:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899', source_views=['arn:aws:billing::123456789012:billingview/primary', 'arn:aws:billing::123456789012:billingview/custom-d3f9c7e4-8b2f-4a6e-9d3b-2f7c8a1e5f6d'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.disassociate_source_views_request.DisassociateSourceViewsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.disassociate_source_views_response.DisassociateSourceViewsResponse"
        ]:
            import capo_billing._operations.aws_billing.disassociate_source_views

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.disassociate_source_views.async_disassociate_source_views(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateSourceViews")
        )
        input_: capo_billing.types.disassociate_source_views_request.DisassociateSourceViewsRequest = {
            "arn": arn,
            "source_views": source_views,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_billing_preferences(
        self,
        *,
        features: "capo_billing.types.billing_features.BillingFeatures",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
        filters: Optional[
            "capo_billing.types.billing_feature_filters.BillingFeatureFilters"
        ] = None,
    ) -> "capo_billing.types.get_billing_preferences_response.GetBillingPreferencesResponse":
        """<p>Retrieves billing preferences for the specified feature. Each feature controls a distinct billing capability: which accounts can share Reserved Instances or credits, whether billing alerts are enabled, the historical record of sharing changes, per-credit options, and which accounts an individual Reserved Instance or Savings Plan is shared with.</p>

        Args:
            next_token (str, optional): <p>Pagination token from a previous response. Pass the value returned in <code>nextToken</code> to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of records to return per page. Range: 1 to 50. Default: 50.</p>
            features (list[capo_billing.types.billing_feature.BillingFeature]): <p>The feature to retrieve. Specify exactly one value. Valid values: <code>BILLING_ALERTS</code>, <code>RI_SHARING</code>, <code>RI_SHARING_HISTORY</code>, <code>CREDIT_SHARING</code>, <code>CREDIT_SHARING_HISTORY</code>, <code>CREDIT_LEVEL_SHARING</code>, <code>CREDIT_PREFERENCE_OPTIONS</code>, <code>BENEFIT_LEVEL_SHARING</code>.</p>
            filters (list[capo_billing.types.billing_feature_filter.BillingFeatureFilter], optional): <p>Filters to narrow results. Specify exactly one filter when supplied. The supported filter name is <code>PREFERENCE_KEY</code>, which accepts 1 to 10 values to match preference keys.</p> <p>For <code>BENEFIT_LEVEL_SHARING</code>, this filter is required. Specify exactly one value that identifies the Reserved Instance (RI) or Savings Plan (SP), in the form <code>benefit/{ri|sp}/{benefitId}</code>.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.get_billing_preferences_request.GetBillingPreferencesRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.get_billing_preferences_response.GetBillingPreferencesResponse"
        ]:
            import capo_billing._operations.aws_billing.get_billing_preferences

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.get_billing_preferences.async_get_billing_preferences(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBillingPreferences")
        )
        input_: capo_billing.types.get_billing_preferences_request.GetBillingPreferencesRequest = {
            "features": features
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_billing_view(
        self,
        *,
        arn: "capo_billing.types.billing_view_arn.BillingViewArn",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.get_billing_view_response.GetBillingViewResponse":
        """<p>Returns the metadata associated to the specified billing view ARN. </p>

        Args:
            arn (str): <p> The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetBillingView

            >>> await client.get_billing_view(arn='arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.get_billing_view_request.GetBillingViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.get_billing_view_response.GetBillingViewResponse"
        ]:
            import capo_billing._operations.aws_billing.get_billing_view

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.get_billing_view.async_get_billing_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_billing.types.get_billing_view_response.GetBillingViewResponse",
        ) -> dict[str, Any]:
            import capo_billing.types.get_billing_view_response

            return capo_billing.types.get_billing_view_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetBillingView", redact_output=_redact_output),
        )
        input_: capo_billing.types.get_billing_view_request.GetBillingViewRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_contract_information(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.get_contract_information_response.GetContractInformationResponse":
        """<p>Returns information about a specific private pricing contract, including its term (duration), eligible payer accounts, investment accounts, and legal entities. This operation is read-only.</p>

        Args:
            contract_arn (str): <p>The Amazon Resource Name (ARN) of the contract to retrieve information about.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetContractInformation

            >>> await client.get_contract_information(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.get_contract_information_request.GetContractInformationRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.get_contract_information_response.GetContractInformationResponse"
        ]:
            import capo_billing._operations.aws_billing.get_contract_information

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.get_contract_information.async_get_contract_information(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_billing.types.get_contract_information_response.GetContractInformationResponse",
        ) -> dict[str, Any]:
            import capo_billing.types.get_contract_information_response

            return (
                capo_billing.types.get_contract_information_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetContractInformation", redact_output=_redact_output),
        )
        input_: capo_billing.types.get_contract_information_request.GetContractInformationRequest = {
            "contract_arn": contract_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_credit_allocation_history(
        self,
        *,
        account_id: "capo_billing.types.account_id.AccountId",
        start_date: datetime.datetime,
        end_date: datetime.datetime,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        credit_id: Optional[int] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_billing.types.get_credit_allocation_history_response.GetCreditAllocationHistoryResponse":
        """<p>Returns the per-billing-month allocation history for credits applied to an Amazon Web Services account's bills. Traverses the consolidated billing family to capture cross-account credit applications. Supports pagination and optional filtering to a single credit.</p>

        Args:
            account_id (str): <p>The Amazon Web Services account ID whose allocation history to retrieve. Must be a 12-digit numeric string.</p>
            credit_id (int, optional): <p>Filters the result to a single credit. When omitted, returns allocation entries for all credits.</p>
            start_date (datetime.datetime): <p>The inclusive start date of the range, in Unix epoch seconds. This value must be earlier than <code>endDate</code>. You get credit allocations for bills whose billing period starts on or after <code>startDate</code> and before <code>endDate</code>. If <code>startDate</code> is in the middle of a billing period, that period isn't included. The range can't exceed 24 calendar months.</p>
            end_date (datetime.datetime): <p>The exclusive end date of the range, in Unix epoch seconds. To get one billing month, set <code>startDate</code> to the first day of that month. Then set <code>endDate</code> to the first day of the next month. Use 00:00 UTC for both.</p>
            next_token (str, optional): <p>Pagination token from a previous response. Pass the value returned in <code>nextToken</code> to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of records to return per page. Range: 1 to 1000. Default: 100.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.get_credit_allocation_history_request.GetCreditAllocationHistoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.get_credit_allocation_history_response.GetCreditAllocationHistoryResponse"
        ]:
            import capo_billing._operations.aws_billing.get_credit_allocation_history

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.get_credit_allocation_history.async_get_credit_allocation_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCreditAllocationHistory")
        )
        input_: capo_billing.types.get_credit_allocation_history_request.GetCreditAllocationHistoryRequest = {
            "account_id": account_id,
            "start_date": start_date,
            "end_date": end_date,
        }
        if credit_id is not None:
            input_["credit_id"] = credit_id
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

    async def iter_get_credit_allocation_history(
        self,
        *,
        account_id: "capo_billing.types.account_id.AccountId",
        start_date: datetime.datetime,
        end_date: datetime.datetime,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        credit_id: Optional[int] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_billing.types.credit_allocation_history_entry.CreditAllocationHistoryEntry]":
        _token = next_token
        while True:
            _response = await self.get_credit_allocation_history(
                config_overrides=config_overrides,
                account_id=account_id,
                credit_id=credit_id,
                start_date=start_date,
                end_date=end_date,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("credit_allocation_history_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_credits(
        self,
        *,
        account_id: str,
        start_date: datetime.datetime,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        end_date: Optional[datetime.datetime] = None,
        payer_account_flag: Optional[bool] = None,
    ) -> "capo_billing.types.get_credits_response.GetCreditsResponse":
        """<p>Returns the list of Amazon Web Services account credits for the specified account. Each credit includes its identifier, type, monetary amounts, applicable products, expiration, sharing configuration, and current enabled status.</p> <p>When the caller is the management account of a consolidated billing family and <code>payerAccountFlag</code> is <code>true</code>, the response aggregates credits across the entire family. Otherwise, the response includes only credits owned by the account specified in <code>accountId</code>.</p>

        Args:
            account_id (str): <p>The Amazon Web Services account ID. Must be a 12-digit numeric string.</p>
            start_date (datetime.datetime): <p>The start date for the credit period as Unix epoch seconds. Must be a past date that is not more than one year before the current date.</p>
            end_date (datetime.datetime, optional): <p>The end date for the credit period as Unix epoch seconds. Must not be a future date and must be on or after <code>startDate</code>. Defaults to the current date when omitted.</p>
            payer_account_flag (bool, optional): <p>When <code>true</code> and the caller is the management account, the response aggregates credits across the entire consolidated billing family. When <code>false</code> or omitted, returns only credits for the specified <code>accountId</code>.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.get_credits_request.GetCreditsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.get_credits_response.GetCreditsResponse"
        ]:
            import capo_billing._operations.aws_billing.get_credits

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.get_credits.async_get_credits(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCredits")
        )
        input_: capo_billing.types.get_credits_request.GetCreditsRequest = {
            "account_id": account_id,
            "start_date": start_date,
        }
        if end_date is not None:
            input_["end_date"] = end_date
        if payer_account_flag is not None:
            input_["payer_account_flag"] = payer_account_flag

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_enterprise_support_charge_summary(
        self,
        *,
        billing_month: "capo_billing.types.enterprise_support_billing_month.EnterpriseSupportBillingMonth",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.get_enterprise_support_charge_summary_response.GetEnterpriseSupportChargeSummaryResponse":
        """<p>Returns a summary of Enterprise Support data aggregated across all accounts in the Enterprise Support profile.</p>

        Args:
            billing_month (str): <p>The billing month in YYYY-MM format. This must be a month in the past.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.get_enterprise_support_charge_summary_request.GetEnterpriseSupportChargeSummaryRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.get_enterprise_support_charge_summary_response.GetEnterpriseSupportChargeSummaryResponse"
        ]:
            import capo_billing._operations.aws_billing.get_enterprise_support_charge_summary

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.get_enterprise_support_charge_summary.async_get_enterprise_support_charge_summary(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEnterpriseSupportChargeSummary")
        )
        input_: capo_billing.types.get_enterprise_support_charge_summary_request.GetEnterpriseSupportChargeSummaryRequest = {
            "billing_month": billing_month
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_enterprise_support_contract_details(
        self,
        *,
        billing_month: "capo_billing.types.enterprise_support_billing_month.EnterpriseSupportBillingMonth",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.get_enterprise_support_contract_details_response.GetEnterpriseSupportContractDetailsResponse":
        """<p>Returns Enterprise Support contract details.</p>

        Args:
            billing_month (str): <p>The billing month in YYYY-MM format. This must be a month in the past.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.get_enterprise_support_contract_details_request.GetEnterpriseSupportContractDetailsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.get_enterprise_support_contract_details_response.GetEnterpriseSupportContractDetailsResponse"
        ]:
            import capo_billing._operations.aws_billing.get_enterprise_support_contract_details

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.get_enterprise_support_contract_details.async_get_enterprise_support_contract_details(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEnterpriseSupportContractDetails")
        )
        input_: capo_billing.types.get_enterprise_support_contract_details_request.GetEnterpriseSupportContractDetailsRequest = {
            "billing_month": billing_month
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_policy(
        self,
        *,
        resource_arn: "capo_billing.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.get_resource_policy_response.GetResourcePolicyResponse":
        """<p>Returns the resource-based policy document attached to the resource in <code>JSON</code> format. </p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the billing view resource to which the policy is attached to. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetResourcePolicy

            >>> await client.get_resource_policy(resource_arn='arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.get_resource_policy_request.GetResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.get_resource_policy_response.GetResourcePolicyResponse"
        ]:
            import capo_billing._operations.aws_billing.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourcePolicy")
        )
        input_: capo_billing.types.get_resource_policy_request.GetResourcePolicyRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_billing_views(
        self,
        *,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        active_time_range: Optional[
            "capo_billing.types.active_time_range.ActiveTimeRange"
        ] = None,
        arns: Optional[
            "capo_billing.types.billing_view_arn_list.BillingViewArnList"
        ] = None,
        billing_view_types: Optional[
            "capo_billing.types.billing_view_type_list.BillingViewTypeList"
        ] = None,
        names: Optional["capo_billing.types.string_searches.StringSearches"] = None,
        owner_account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        source_account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        max_results: Optional[
            "capo_billing.types.billing_views_max_results.BillingViewsMaxResults"
        ] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "capo_billing.types.list_billing_views_response.ListBillingViewsResponse":
        """<p>Lists the billing views available for a given time period. </p> <p>Every Amazon Web Services account has a unique <code>PRIMARY</code> billing view that represents the billing data available by default. Accounts that use Billing Conductor also have <code>BILLING_GROUP</code> billing views representing pro forma costs associated with each created billing group.</p>

        Args:
            active_time_range (capo_billing.types.active_time_range.ActiveTimeRange, optional): <p> The time range for the billing views listed. <code>PRIMARY</code> billing view is always listed. <code>BILLING_GROUP</code> billing views are listed for time ranges when the associated billing group resource in Billing Conductor is active. The time range must be within one calendar month. </p>
            arns (list[str], optional): <p>The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. </p>
            billing_view_types (list[capo_billing.types.billing_view_type.BillingViewType], optional): <p>The type of billing view.</p>
            names (list[capo_billing.types.string_search.StringSearch], optional): <p> Filters the list of billing views by name. You can specify search criteria to match billing view names based on the search option provided. </p>
            owner_account_id (str, optional): <p> The list of owners of the billing view. </p>
            source_account_id (str, optional): <p> Filters the results to include only billing views that use the specified account as a source. </p>
            max_results (int, optional): <p>The maximum number of billing views to retrieve. Default is 100. </p>
            next_token (str, optional): <p>The pagination token that is used on subsequent calls to list billing views.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListBillingViews

            >>> await client.list_billing_views(active_time_range={'activeAfterInclusive': 1719792000, 'activeBeforeInclusive': 1722470399.999})
            Error example for ListBillingViews

            >>> await client.list_billing_views(active_time_range={'activeAfterInclusive': 1719792001, 'activeBeforeInclusive': 1719792000})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_billing_views_request.ListBillingViewsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_billing_views_response.ListBillingViewsResponse"
        ]:
            import capo_billing._operations.aws_billing.list_billing_views

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_billing_views.async_list_billing_views(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_billing.types.list_billing_views_response.ListBillingViewsResponse",
        ) -> dict[str, Any]:
            import capo_billing.types.list_billing_views_response

            return capo_billing.types.list_billing_views_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListBillingViews", redact_output=_redact_output),
        )
        input_: capo_billing.types.list_billing_views_request.ListBillingViewsRequest = {}
        if active_time_range is not None:
            input_["active_time_range"] = active_time_range
        if arns is not None:
            input_["arns"] = arns
        if billing_view_types is not None:
            input_["billing_view_types"] = billing_view_types
        if names is not None:
            input_["names"] = names
        if owner_account_id is not None:
            input_["owner_account_id"] = owner_account_id
        if source_account_id is not None:
            input_["source_account_id"] = source_account_id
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

    async def iter_list_billing_views(
        self,
        *,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        active_time_range: Optional[
            "capo_billing.types.active_time_range.ActiveTimeRange"
        ] = None,
        arns: Optional[
            "capo_billing.types.billing_view_arn_list.BillingViewArnList"
        ] = None,
        billing_view_types: Optional[
            "capo_billing.types.billing_view_type_list.BillingViewTypeList"
        ] = None,
        names: Optional["capo_billing.types.string_searches.StringSearches"] = None,
        owner_account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        source_account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        max_results: Optional[
            "capo_billing.types.billing_views_max_results.BillingViewsMaxResults"
        ] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "AsyncIterator[capo_billing.types.billing_view_list_element.BillingViewListElement]":
        _token = next_token
        while True:
            _response = await self.list_billing_views(
                config_overrides=config_overrides,
                active_time_range=active_time_range,
                arns=arns,
                billing_view_types=billing_view_types,
                names=names,
                owner_account_id=owner_account_id,
                source_account_id=source_account_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("billing_views",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_billing_view_segments(
        self,
        *,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        time_range: Optional[
            "capo_billing.types.billing_view_segment_time_range.BillingViewSegmentTimeRange"
        ] = None,
        arn: Optional["capo_billing.types.billing_view_arn.BillingViewArn"] = None,
        max_results: Optional[
            "capo_billing.types.billing_views_max_results.BillingViewsMaxResults"
        ] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "capo_billing.types.list_billing_view_segments_response.ListBillingViewSegmentsResponse":
        """<p>Lists the segments of a billing view over a given time period. Each segment identifies the billing domain (<code>PRO_FORMA</code> or <code>BILLABLE</code>) and the account relationships that apply during its time range.</p> <p>If you don't provide an <code>arn</code>, the response includes segments for the caller's <code>PRIMARY</code> billing view.</p> <p>If a mid-period change occurs, the response includes multiple segments, each with its own time range. The response omits hidden segments, so the segments it returns might not cover the entire requested time period.</p>

        Args:
            time_range (capo_billing.types.billing_view_segment_time_range.BillingViewSegmentTimeRange, optional): <p> The billing period to query. If you don't provide a time range, the current billing period, which is the calendar month in UTC, is used. </p>
            arn (str, optional): <p>The Amazon Resource Name (ARN) of the billing view to query. If you don't provide an ARN, the request uses your <code>PRIMARY</code> billing view. The billing view must be one of the following valid types:</p> <ul> <li> <p> <code>PRIMARY</code> - The billing view that contains all cost management data associated with an account.</p> </li> <li> <p> <code>BILLING_GROUP</code> - The billing view for an Billing Conductor billing group.</p> </li> <li> <p> <code>BILLING_TRANSFER</code> - The billing view for the billing data that a bill transfer account is financially responsible for.</p> </li> <li> <p> <code>BILLING_TRANSFER_SHOWBACK</code> - The billing view for billing data configured for showback or chargeback purposes.</p> </li> </ul> <p> <code>CUSTOM</code> billing views aren't supported.</p> <p>In a billing transfer, the bill transfer account pays the bill of another organization, the bill source. The bill transfer account reads the bill source's segments from its own <code>BILLING_TRANSFER</code> and <code>BILLING_TRANSFER_SHOWBACK</code> views. It can't read the bill source's <code>PRIMARY</code> view.</p>
            max_results (int, optional): <p> The number of entries a paginated response contains. Valid values range from 1 to 100. The default is 100. </p>
            next_token (str, optional): <p> The pagination token that is used on subsequent calls to list billing view segments. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> Exception thrown when a billing view's health status prevents an operation from being performed. This may occur if the billing view is in a state other than <code>HEALTHY</code>.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListBillingViewSegments

            >>> await client.list_billing_view_segments(time_range={'beginDateInclusive': 1719792000, 'endDateExclusive': 1722470400})
            Error example for ListBillingViewSegments

            >>> await client.list_billing_view_segments(time_range={'beginDateInclusive': 1722470400, 'endDateExclusive': 1719792000})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_billing_view_segments_request.ListBillingViewSegmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_billing_view_segments_response.ListBillingViewSegmentsResponse"
        ]:
            import capo_billing._operations.aws_billing.list_billing_view_segments

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_billing_view_segments.async_list_billing_view_segments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBillingViewSegments")
        )
        input_: capo_billing.types.list_billing_view_segments_request.ListBillingViewSegmentsRequest = {}
        if time_range is not None:
            input_["time_range"] = time_range
        if arn is not None:
            input_["arn"] = arn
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

    async def iter_list_billing_view_segments(
        self,
        *,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        time_range: Optional[
            "capo_billing.types.billing_view_segment_time_range.BillingViewSegmentTimeRange"
        ] = None,
        arn: Optional["capo_billing.types.billing_view_arn.BillingViewArn"] = None,
        max_results: Optional[
            "capo_billing.types.billing_views_max_results.BillingViewsMaxResults"
        ] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "AsyncIterator[capo_billing.types.billing_view_segments_list_element.BillingViewSegmentsListElement]":
        _token = next_token
        while True:
            _response = await self.list_billing_view_segments(
                config_overrides=config_overrides,
                time_range=time_range,
                arn=arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_business_support_account_charges(
        self,
        *,
        billing_month: "capo_billing.types.business_support_billing_month.BusinessSupportBillingMonth",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "capo_billing.types.list_business_support_account_charges_response.ListBusinessSupportAccountChargesResponse":
        """<p>Returns Business Support charges broken down at the linked account level for a given billing month.</p>

        Args:
            billing_month (str): <p>The billing month to retrieve Business Support charges for, in YYYY-MM format. You can request the current month (charges will be estimated) or a past month (charges will be finalized).</p>
            account_id (str, optional): <p>The linked account ID to filter results to a specific account. If you don't specify a value, the response includes charges for all linked accounts.</p>
            max_results (int, optional): <p>The maximum number of results to return per page. Default is 100.</p>
            next_token (str, optional): <p>The pagination token for the next page of results.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_business_support_account_charges_request.ListBusinessSupportAccountChargesRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_business_support_account_charges_response.ListBusinessSupportAccountChargesResponse"
        ]:
            import capo_billing._operations.aws_billing.list_business_support_account_charges

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_business_support_account_charges.async_list_business_support_account_charges(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBusinessSupportAccountCharges")
        )
        input_: capo_billing.types.list_business_support_account_charges_request.ListBusinessSupportAccountChargesRequest = {
            "billing_month": billing_month
        }
        if account_id is not None:
            input_["account_id"] = account_id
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

    async def iter_list_business_support_account_charges(
        self,
        *,
        billing_month: "capo_billing.types.business_support_billing_month.BusinessSupportBillingMonth",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "AsyncIterator[capo_billing.types.business_support_account_charge.BusinessSupportAccountCharge]":
        _token = next_token
        while True:
            _response = await self.list_business_support_account_charges(
                config_overrides=config_overrides,
                billing_month=billing_month,
                account_id=account_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("account_charges",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_business_support_subscription_history(
        self,
        *,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        billing_month: Optional[
            "capo_billing.types.business_support_billing_month.BusinessSupportBillingMonth"
        ] = None,
        account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        start_date: Optional[datetime.datetime] = None,
        end_date: Optional[datetime.datetime] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "capo_billing.types.list_business_support_subscription_history_response.ListBusinessSupportSubscriptionHistoryResponse":
        """<p>Returns the history of Business Support subscription contracts across accounts.</p>

        Args:
            billing_month (str, optional): <p>The billing month to retrieve subscription contracts for, in YYYY-MM format. If you don't specify a value, defaults to the current month.</p>
            account_id (str, optional): <p>The account ID to filter results to a specific account. If you don't specify a value, the response includes subscription history for all accounts.</p>
            start_date (datetime.datetime, optional): <p>The start date to filter subscription contracts from.</p>
            end_date (datetime.datetime, optional): <p>The end date to filter subscription contracts to.</p>
            max_results (int, optional): <p>The maximum number of results to return per page. Default is 100.</p>
            next_token (str, optional): <p>The pagination token for the next page of results.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_business_support_subscription_history_request.ListBusinessSupportSubscriptionHistoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_business_support_subscription_history_response.ListBusinessSupportSubscriptionHistoryResponse"
        ]:
            import capo_billing._operations.aws_billing.list_business_support_subscription_history

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_business_support_subscription_history.async_list_business_support_subscription_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBusinessSupportSubscriptionHistory")
        )
        input_: capo_billing.types.list_business_support_subscription_history_request.ListBusinessSupportSubscriptionHistoryRequest = {}
        if billing_month is not None:
            input_["billing_month"] = billing_month
        if account_id is not None:
            input_["account_id"] = account_id
        if start_date is not None:
            input_["start_date"] = start_date
        if end_date is not None:
            input_["end_date"] = end_date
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

    async def iter_list_business_support_subscription_history(
        self,
        *,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        billing_month: Optional[
            "capo_billing.types.business_support_billing_month.BusinessSupportBillingMonth"
        ] = None,
        account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        start_date: Optional[datetime.datetime] = None,
        end_date: Optional[datetime.datetime] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "AsyncIterator[capo_billing.types.business_support_subscription_contract.BusinessSupportSubscriptionContract]":
        _token = next_token
        while True:
            _response = await self.list_business_support_subscription_history(
                config_overrides=config_overrides,
                billing_month=billing_month,
                account_id=account_id,
                start_date=start_date,
                end_date=end_date,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("subscription_contracts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_contracts(
        self,
        *,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_billing.types.list_contracts_response.ListContractsResponse":
        """<p>Lists the private pricing contracts that your Amazon Web Services account is an eligible payer account of. This operation is read-only and paginated.</p>

        Args:
            next_token (str, optional): <p>The pagination token that indicates the next set of results to retrieve.</p>
            max_results (int, optional): <p>The maximum number of contracts to return in a single call. Minimum value of 1, maximum value of 100.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListContracts

            >>> await client.list_contracts(max_results=100)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_contracts_request.ListContractsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_contracts_response.ListContractsResponse"
        ]:
            import capo_billing._operations.aws_billing.list_contracts

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_contracts.async_list_contracts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListContracts")
        )
        input_: capo_billing.types.list_contracts_request.ListContractsRequest = {}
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

    async def iter_list_contracts(
        self,
        *,
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_billing.types.contract_summary.ContractSummary]":
        _token = next_token
        while True:
            _response = await self.list_contracts(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_contractual_investment_attestations(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        investment_summary_id: Optional[
            "capo_billing.types.identifier_string.IdentifierString"
        ] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_billing.types.list_contractual_investment_attestations_response.ListContractualInvestmentAttestationsResponse":
        """<p>Lists the investment attestations submitted under a specific private pricing contract. Use this operation to track attestation status, including the terminal statuses <code>DISBURSED</code>, <code>REJECTED</code>, and <code>CANCELLED</code>. This operation is read-only and paginated.</p>

        Args:
            contract_arn (str): <p>The Amazon Resource Name (ARN) of the contract whose attestations you want to list.</p>
            investment_summary_id (str, optional): <p>The identifier of a specific investment summary to filter the attestations by. If omitted, attestations for all investment summaries in the contract are returned.</p>
            next_token (str, optional): <p>The pagination token that indicates the next set of results to retrieve.</p>
            max_results (int, optional): <p>The maximum number of attestations to return in a single call. Minimum value of 1, maximum value of 100.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListContractualInvestmentAttestations

            >>> await client.list_contractual_investment_attestations(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333', max_results=25)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_contractual_investment_attestations_request.ListContractualInvestmentAttestationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_contractual_investment_attestations_response.ListContractualInvestmentAttestationsResponse"
        ]:
            import capo_billing._operations.aws_billing.list_contractual_investment_attestations

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_contractual_investment_attestations.async_list_contractual_investment_attestations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListContractualInvestmentAttestations")
        )
        input_: capo_billing.types.list_contractual_investment_attestations_request.ListContractualInvestmentAttestationsRequest = {
            "contract_arn": contract_arn
        }
        if investment_summary_id is not None:
            input_["investment_summary_id"] = investment_summary_id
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

    async def iter_list_contractual_investment_attestations(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        investment_summary_id: Optional[
            "capo_billing.types.identifier_string.IdentifierString"
        ] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> (
        "AsyncIterator[capo_billing.types.investment_attestation.InvestmentAttestation]"
    ):
        _token = next_token
        while True:
            _response = await self.list_contractual_investment_attestations(
                config_overrides=config_overrides,
                contract_arn=contract_arn,
                investment_summary_id=investment_summary_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_contractual_investments(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        investment_summary_id: "capo_billing.types.identifier_string.IdentifierString",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_billing.types.list_contractual_investments_response.ListContractualInvestmentsResponse":
        """<p>Lists the investments within a specific investment summary. This operation is read-only and paginated.</p>

        Args:
            contract_arn (str): <p>The Amazon Resource Name (ARN) of the contract that contains the investment summary.</p>
            investment_summary_id (str): <p>The identifier of the investment summary whose investments you want to list.</p>
            next_token (str, optional): <p>The pagination token that indicates the next set of results to retrieve.</p>
            max_results (int, optional): <p>The maximum number of investments to return in a single call. Minimum value of 1, maximum value of 100.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListContractualInvestments

            >>> await client.list_contractual_investments(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333', investment_summary_id='Example-Investment-Summary-Id', max_results=100)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_contractual_investments_request.ListContractualInvestmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_contractual_investments_response.ListContractualInvestmentsResponse"
        ]:
            import capo_billing._operations.aws_billing.list_contractual_investments

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_contractual_investments.async_list_contractual_investments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListContractualInvestments")
        )
        input_: capo_billing.types.list_contractual_investments_request.ListContractualInvestmentsRequest = {
            "contract_arn": contract_arn,
            "investment_summary_id": investment_summary_id,
        }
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

    async def iter_list_contractual_investments(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        investment_summary_id: "capo_billing.types.identifier_string.IdentifierString",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_billing.types.investment.Investment]":
        _token = next_token
        while True:
            _response = await self.list_contractual_investments(
                config_overrides=config_overrides,
                contract_arn=contract_arn,
                investment_summary_id=investment_summary_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_contractual_investment_summaries(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_billing.types.list_contractual_investment_summaries_response.ListContractualInvestmentSummariesResponse":
        """<p>Lists the investment summaries within a specific private pricing contract. This operation is read-only and paginated.</p>

        Args:
            contract_arn (str): <p>The Amazon Resource Name (ARN) of the contract whose investment summaries you want to list.</p>
            next_token (str, optional): <p>The pagination token that indicates the next set of results to retrieve.</p>
            max_results (int, optional): <p>The maximum number of investment summaries to return in a single call. Minimum value of 1, maximum value of 100.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListContractualInvestmentSummaries

            >>> await client.list_contractual_investment_summaries(contract_arn='arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333', max_results=100)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_contractual_investment_summaries_request.ListContractualInvestmentSummariesRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_contractual_investment_summaries_response.ListContractualInvestmentSummariesResponse"
        ]:
            import capo_billing._operations.aws_billing.list_contractual_investment_summaries

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_contractual_investment_summaries.async_list_contractual_investment_summaries(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListContractualInvestmentSummaries")
        )
        input_: capo_billing.types.list_contractual_investment_summaries_request.ListContractualInvestmentSummariesRequest = {
            "contract_arn": contract_arn
        }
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

    async def iter_list_contractual_investment_summaries(
        self,
        *,
        contract_arn: "capo_billing.types.arn_string.ArnString",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_billing.types.investment_summary.InvestmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_contractual_investment_summaries(
                config_overrides=config_overrides,
                contract_arn=contract_arn,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_enterprise_support_linked_account_charges(
        self,
        *,
        billing_month: "capo_billing.types.enterprise_support_billing_month.EnterpriseSupportBillingMonth",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "capo_billing.types.list_enterprise_support_linked_account_charges_response.ListEnterpriseSupportLinkedAccountChargesResponse":
        """<p>Returns Support-eligible spend broken down at linked account level.</p>

        Args:
            billing_month (str): <p>The billing month in YYYY-MM format. This must be a month in the past.</p>
            account_id (str, optional): <p>The linked account ID to filter results to a specific account. If you don't specify a value, the response includes charges for all linked accounts.</p>
            max_results (int, optional): <p>The maximum number of results to return per page. Default is 100.</p>
            next_token (str, optional): <p>The pagination token for the next page of results.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_enterprise_support_linked_account_charges_request.ListEnterpriseSupportLinkedAccountChargesRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_enterprise_support_linked_account_charges_response.ListEnterpriseSupportLinkedAccountChargesResponse"
        ]:
            import capo_billing._operations.aws_billing.list_enterprise_support_linked_account_charges

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_enterprise_support_linked_account_charges.async_list_enterprise_support_linked_account_charges(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListEnterpriseSupportLinkedAccountCharges"),
        )
        input_: capo_billing.types.list_enterprise_support_linked_account_charges_request.ListEnterpriseSupportLinkedAccountChargesRequest = {
            "billing_month": billing_month
        }
        if account_id is not None:
            input_["account_id"] = account_id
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

    async def iter_list_enterprise_support_linked_account_charges(
        self,
        *,
        billing_month: "capo_billing.types.enterprise_support_billing_month.EnterpriseSupportBillingMonth",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        account_id: Optional["capo_billing.types.account_id.AccountId"] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "AsyncIterator[capo_billing.types.linked_account_charge.LinkedAccountCharge]":
        _token = next_token
        while True:
            _response = await self.list_enterprise_support_linked_account_charges(
                config_overrides=config_overrides,
                billing_month=billing_month,
                account_id=account_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("linked_account",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_source_views_for_billing_view(
        self,
        *,
        arn: "capo_billing.types.billing_view_arn.BillingViewArn",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        max_results: Optional[
            "capo_billing.types.billing_views_max_results.BillingViewsMaxResults"
        ] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "capo_billing.types.list_source_views_for_billing_view_response.ListSourceViewsForBillingViewResponse":
        """<p>Lists the source views (managed Amazon Web Services billing views) associated with the billing view. </p>

        Args:
            arn (str): <p> The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. </p>
            max_results (int, optional): <p> The number of entries a paginated response contains. </p>
            next_token (str, optional): <p> The pagination token that is used on subsequent calls to list billing views. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListSourceViewsForBillingView

            >>> await client.list_source_views_for_billing_view(arn='arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_source_views_for_billing_view_request.ListSourceViewsForBillingViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_source_views_for_billing_view_response.ListSourceViewsForBillingViewResponse"
        ]:
            import capo_billing._operations.aws_billing.list_source_views_for_billing_view

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_source_views_for_billing_view.async_list_source_views_for_billing_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSourceViewsForBillingView")
        )
        input_: capo_billing.types.list_source_views_for_billing_view_request.ListSourceViewsForBillingViewRequest = {
            "arn": arn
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

    async def iter_list_source_views_for_billing_view(
        self,
        *,
        arn: "capo_billing.types.billing_view_arn.BillingViewArn",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        max_results: Optional[
            "capo_billing.types.billing_views_max_results.BillingViewsMaxResults"
        ] = None,
        next_token: Optional["capo_billing.types.page_token.PageToken"] = None,
    ) -> "AsyncIterator[capo_billing.types.billing_view_arn.BillingViewArn]":
        _token = next_token
        while True:
            _response = await self.list_source_views_for_billing_view(
                config_overrides=config_overrides,
                arn=arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("source_views",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_billing.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> (
        "capo_billing.types.list_tags_for_resource_response.ListTagsForResourceResponse"
    ):
        """<p>Lists tags associated with the billing view resource. </p>

        Args:
            resource_arn (str): <p> The Amazon Resource Name (ARN) of the resource. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListTagsForResource

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_billing._operations.aws_billing.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_billing.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def redeem_credits(
        self,
        *,
        promo_code: "capo_billing.types.promo_code.PromoCode",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.redeem_credits_response.RedeemCreditsResponse":
        """<p>Redeems an Amazon Web Services promotional credit code on behalf of the calling account. On success, a new credit is added to the account's credit ledger with the amount, validity period, and applicable products defined by the promotion. The credit is then automatically applied to subsequent bills according to the standard credit application order.</p>

        Args:
            promo_code (str): <p>The promotional credit code to redeem.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.redeem_credits_request.RedeemCreditsRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.redeem_credits_response.RedeemCreditsResponse"
        ]:
            import capo_billing._operations.aws_billing.redeem_credits

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.redeem_credits.async_redeem_credits(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RedeemCredits")
        )
        input_: capo_billing.types.redeem_credits_request.RedeemCreditsRequest = {
            "promo_code": promo_code
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def split_credit(
        self,
        *,
        credit_id: "capo_billing.types.credit_id.CreditId",
        portions: "capo_billing.types.split_portions.SplitPortions",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        client_token: Optional["capo_billing.types.client_token.ClientToken"] = None,
        dry_run: Optional[bool] = None,
    ) -> "capo_billing.types.split_credit_response.SplitCreditResponse":
        """<p>Splits the available balance of a credit into 2 to 99 new credits in the same account, and cancels the original credit. The new credits keep the original credit's end date and applicable products.</p> <p>The available balance is the remaining balance minus any amount reserved for a bill that isn't finalized. The portions must add up to exactly the available balance. Each portion must be at least 100.00 in the currency of the credit. For example, if the credit is in USD, each portion must be at least USD $100.00. A reserved amount stays on the original credit and still applies to that bill.</p> <p>A credit and every credit split from it count toward a limit of 100 credits. After a split, you can't split or transfer the original credit. You can split or transfer its new credits, and you can split a credit after you transfer it.</p> <p>You must own the credit or be the payer of the account that owns it. You can't undo a split. This operation is idempotent and supports a dry run.</p>

        Args:
            credit_id (str): <p>The ID of the credit to split.</p>
            portions (list[capo_billing.types.split_portion.SplitPortion]): <p>The new credits to create, one for each portion, in the order listed.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a successful request with the same client token and parameters, the retry completes without performing any further actions. If you reuse a client token with different parameters, the request fails with a <code>ValidationException</code>.</p>
            dry_run (bool, optional): <p>Specifies whether to validate the request and return the result without changing any credit.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit of resources you can create, or exceeded the size of an individual resource. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.split_credit_request.SplitCreditRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.split_credit_response.SplitCreditResponse"
        ]:
            import capo_billing._operations.aws_billing.split_credit

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.split_credit.async_split_credit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SplitCredit")
        )
        input_: capo_billing.types.split_credit_request.SplitCreditRequest = {
            "credit_id": credit_id,
            "portions": portions,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if dry_run is not None:
            input_["dry_run"] = dry_run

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
        resource_arn: "capo_billing.types.resource_arn.ResourceArn",
        resource_tags: "capo_billing.types.resource_tag_list.ResourceTagList",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.tag_resource_response.TagResourceResponse":
        """<p> An API operation for adding one or more tags (key-value pairs) to a resource. </p>

        Args:
            resource_arn (str): <p> The Amazon Resource Name (ARN) of the resource. </p>
            resource_tags (list[capo_billing.types.resource_tag.ResourceTag]): <p> A list of tag key value pairs that are associated with the resource. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit of resources you can create, or exceeded the size of an individual resource. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke TagResource

            >>> await client.tag_resource(resource_arn='arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899', resource_tags=[{'key': 'ExampleTagKey', 'value': 'ExampleTagValue'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_billing._operations.aws_billing.tag_resource

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_billing.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "resource_tags": resource_tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def transfer_credit(
        self,
        *,
        credit_id: "capo_billing.types.credit_id.CreditId",
        destination_account_id: "capo_billing.types.account_id.AccountId",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        client_token: Optional["capo_billing.types.client_token.ClientToken"] = None,
        dry_run: Optional[bool] = None,
    ) -> "capo_billing.types.transfer_credit_response.TransferCreditResponse":
        """<p>Moves a credit to another account in the same consolidated billing family. The credit keeps its ID, balance, end date, and applicable products. Only the account that owns the credit changes.</p> <p>The transfer removes the credit's sharing settings. The new owner or the payer can set them again. Any amount reserved for a bill that isn't finalized moves with the credit and still applies to that bill.</p> <p>You must be the payer of both accounts. You can't transfer a credit that has ended, has no available balance, or is the original credit of a split. A transfer creates no credit, so it doesn't count toward the split limit, and the payer can transfer the credit back. This operation is idempotent and supports a dry run.</p>

        Args:
            credit_id (str): <p>The ID of the credit to transfer.</p>
            destination_account_id (str): <p>The Amazon Web Services account ID that becomes the owner of the credit. The account must be in your consolidated billing family and must not be the current owner.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a successful request with the same client token and parameters, the retry completes without performing any further actions. If you reuse a client token with different parameters, the request fails with a <code>ValidationException</code>.</p>
            dry_run (bool, optional): <p>Specifies whether to validate the request and return the result without changing the credit.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit of resources you can create, or exceeded the size of an individual resource. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.transfer_credit_request.TransferCreditRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.transfer_credit_response.TransferCreditResponse"
        ]:
            import capo_billing._operations.aws_billing.transfer_credit

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.transfer_credit.async_transfer_credit(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TransferCredit")
        )
        input_: capo_billing.types.transfer_credit_request.TransferCreditRequest = {
            "credit_id": credit_id,
            "destination_account_id": destination_account_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if dry_run is not None:
            input_["dry_run"] = dry_run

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
        resource_arn: "capo_billing.types.resource_arn.ResourceArn",
        resource_tag_keys: "capo_billing.types.resource_tag_key_list.ResourceTagKeyList",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.untag_resource_response.UntagResourceResponse":
        """<p> Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value. </p>

        Args:
            resource_arn (str): <p> The Amazon Resource Name (ARN) of the resource. </p>
            resource_tag_keys (list[str]): <p> A list of tag key value pairs that are associated with the resource. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UntagResource

            >>> await client.untag_resource(resource_arn='arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899', resource_tag_keys=['ExampleTagKey'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_billing._operations.aws_billing.untag_resource

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_billing.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "resource_tag_keys": resource_tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_billing_preferences(
        self,
        *,
        feature: "capo_billing.types.billing_feature.BillingFeature",
        billing_preferences_per_key: "capo_billing.types.billing_preferences_per_key.BillingPreferencesPerKey",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
    ) -> "capo_billing.types.update_billing_preferences_response.UpdateBillingPreferencesResponse":
        """<p>Updates billing preferences for the specified feature. Each feature targets a distinct billing capability and has its own set of supported keys. The action sets the value for each provided key; keys not present in the request are unchanged.</p> <p>To set sharing keys (<code>RI_SHARING</code>, <code>CREDIT_SHARING</code>, <code>CREDIT_LEVEL_SHARING</code>, <code>BENEFIT_LEVEL_SHARING</code>, and sharing keys under <code>CREDIT_PREFERENCE_OPTIONS</code>), you must use the management account of a consolidated billing family. To set the <code>credit/{creditId}/status</code> key, you must own the credit or use the management account of its family.</p>

        Args:
            feature (capo_billing.types.billing_feature.BillingFeature): <p>The feature to update. Valid values: <code>BILLING_ALERTS</code>, <code>RI_SHARING</code>, <code>CREDIT_SHARING</code>, <code>CREDIT_LEVEL_SHARING</code>, <code>CREDIT_PREFERENCE_OPTIONS</code>, <code>BENEFIT_LEVEL_SHARING</code>. The history features (<code>RI_SHARING_HISTORY</code> and <code>CREDIT_SHARING_HISTORY</code>) are read-only and cannot be updated.</p>
            billing_preferences_per_key (list[capo_billing.types.billing_preference_for_key.BillingPreferenceForKey]): <p>Key/value pairs to apply. All keys in a single request must be valid for the specified <code>feature</code> and must not be duplicated. For <code>CREDIT_PREFERENCE_OPTIONS</code>, all keys must reference the same <code>creditId</code>.</p> <p>For <code>BENEFIT_LEVEL_SHARING</code>, all keys must reference the same Reserved Instance or Savings Plan. To share it with the accounts in one Cost Category rule, send these three keys with the value <code>ENABLED</code>:</p> <ul> <li> <p> <code>benefit/{ri|sp}/{benefitId}/sharing/costCategoryArn/{costCategoryArn}</code> </p> </li> <li> <p> <code>benefit/{ri|sp}/{benefitId}/sharing/ruleName/{ruleName}</code> </p> </li> <li> <p> <code>benefit/{ri|sp}/{benefitId}/sharing/mode/{prioritized|restricted}</code> </p> </li> </ul> <p>With <code>prioritized</code>, any benefit that the rule's accounts don't use goes to the rest of your consolidated billing family, following your family sharing settings. With <code>restricted</code>, only the owner and the rule's accounts receive it. The Cost Category must belong to your account. To stop sharing, send the same three keys with the value <code>DISABLED</code>.</p> <p>For <code>RI_SHARING</code> and <code>CREDIT_SHARING</code>, you can share benefits by account group. Each rule in a Cost Category is one group. Send exactly one of these group keys with the value <code>ENABLED</code>:</p> <ul> <li> <p> <code>open-sharing</code> - Share across the whole consolidated billing family, with no groups.</p> </li> <li> <p> <code>costcategory-prioritized/{costCategoryArn}</code> - Share within each group first, then with the rest of the family.</p> </li> <li> <p> <code>costcategory-restricted/{costCategoryArn}</code> - An account in a group shares only with accounts in the same group.</p> </li> </ul> <p>For <code>RI_SHARING</code>, the <code>costcategory-</code> keys use a Cost Category that supports the <code>billing:rispgroupsharing</code> resource type. To use a Cost Category that supports the <code>billing:benefitgroupsharing</code> resource type, use the <code>benefitgroup-prioritized/</code> or <code>benefitgroup-restricted/</code> prefix instead. For <code>CREDIT_SHARING</code>, the Cost Category must support the <code>billing:benefitgroupsharing</code> resource type. The Cost Category must belong to your account. <code>GetBillingPreferences</code> returns the group key that is in effect.</p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.update_billing_preferences_request.UpdateBillingPreferencesRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.update_billing_preferences_response.UpdateBillingPreferencesResponse"
        ]:
            import capo_billing._operations.aws_billing.update_billing_preferences

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.update_billing_preferences.async_update_billing_preferences(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateBillingPreferences")
        )
        input_: capo_billing.types.update_billing_preferences_request.UpdateBillingPreferencesRequest = {
            "feature": feature,
            "billing_preferences_per_key": billing_preferences_per_key,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_billing_view(
        self,
        *,
        arn: "capo_billing.types.billing_view_arn.BillingViewArn",
        config_overrides: Optional[AsyncBillingClientConfig] = None,
        name: Optional["capo_billing.types.billing_view_name.BillingViewName"] = None,
        description: Optional[
            "capo_billing.types.billing_view_description.BillingViewDescription"
        ] = None,
        data_filter_expression: Optional[
            "capo_billing.types.expression.Expression"
        ] = None,
    ) -> "capo_billing.types.update_billing_view_response.UpdateBillingViewResponse":
        """<p>An API to update the attributes of the billing view. </p>

        Args:
            arn (str): <p> The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. </p>
            name (str, optional): <p> The name of the billing view. </p>
            description (str, optional): <p> The description of the billing view. </p>
            data_filter_expression (capo_billing.types.expression.Expression, optional): <p>See <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_billing_Expression.html">Expression</a>. Billing view only supports <code>LINKED_ACCOUNT</code>, <code>Tags</code>, and <code>CostCategories</code>. </p>

        Raises:
            capo_billing.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this action.</p>
            capo_billing.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> Exception thrown when a billing view's health status prevents an operation from being performed. This may occur if the billing view is in a state other than <code>HEALTHY</code>.</p>
            capo_billing.errors.conflict_exception.ConflictException: <p> The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request. </p>
            capo_billing.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. </p>
            capo_billing.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_billing.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit of resources you can create, or exceeded the size of an individual resource. </p>
            capo_billing.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. </p>
            capo_billing.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service. </p>
            capo_billing.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UpdateBillingView

            >>> await client.update_billing_view(name='Example Custom Billing View', arn='arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899', description='Custom Billing View Example -- updated description', data_filter_expression={'dimensions': {'key': 'LINKED_ACCOUNT', 'values': ['000000000000']}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_billing.types.update_billing_view_request.UpdateBillingViewRequest]",
        ) -> AsyncOperationResponse[
            "capo_billing.types.update_billing_view_response.UpdateBillingViewResponse"
        ]:
            import capo_billing._operations.aws_billing.update_billing_view

            (
                output,
                http_response,
            ) = await capo_billing._operations.aws_billing.update_billing_view.async_update_billing_view(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_billing.types.update_billing_view_request.UpdateBillingViewRequest",
        ) -> dict[str, Any]:
            import capo_billing.types.update_billing_view_request

            return capo_billing.types.update_billing_view_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateBillingView", redact_input=_redact_input),
        )
        input_: capo_billing.types.update_billing_view_request.UpdateBillingViewRequest = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if data_filter_expression is not None:
            input_["data_filter_expression"] = data_filter_expression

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
