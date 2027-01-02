"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AWSMPCommerceService_v20200301``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_marketplace_agreement._auth._signers
import capo_marketplace_agreement._auth._sigv4
from capo_marketplace_agreement._auth._identity import Credentials
from capo_marketplace_agreement._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_marketplace_agreement._auth._zapros_handler import AuthMiddleware
from capo_marketplace_agreement._pagination import resolve_path as _resolve_path
from capo_marketplace_agreement._services._aws_config import aaws_config
from capo_marketplace_agreement._services._pipeline import (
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
    import capo_marketplace_agreement.types.accept_agreement_approval_input
    import capo_marketplace_agreement.types.accept_agreement_approval_output
    import capo_marketplace_agreement.types.accept_agreement_cancellation_request_input
    import capo_marketplace_agreement.types.accept_agreement_cancellation_request_output
    import capo_marketplace_agreement.types.accept_agreement_payment_request_input
    import capo_marketplace_agreement.types.accept_agreement_payment_request_output
    import capo_marketplace_agreement.types.accept_agreement_request_input
    import capo_marketplace_agreement.types.accept_agreement_request_output
    import capo_marketplace_agreement.types.accepted_term
    import capo_marketplace_agreement.types.acceptor_contact
    import capo_marketplace_agreement.types.agreement_approval_id
    import capo_marketplace_agreement.types.agreement_approval_party_type
    import capo_marketplace_agreement.types.agreement_approval_plan
    import capo_marketplace_agreement.types.agreement_approval_plan_inputs
    import capo_marketplace_agreement.types.agreement_approval_purchase_orders
    import capo_marketplace_agreement.types.agreement_approval_status
    import capo_marketplace_agreement.types.agreement_approval_summary
    import capo_marketplace_agreement.types.agreement_approval_type
    import capo_marketplace_agreement.types.agreement_cancellation_request_cancellation_reason
    import capo_marketplace_agreement.types.agreement_cancellation_request_description
    import capo_marketplace_agreement.types.agreement_cancellation_request_id
    import capo_marketplace_agreement.types.agreement_cancellation_request_reason_code
    import capo_marketplace_agreement.types.agreement_cancellation_request_rejection_reason
    import capo_marketplace_agreement.types.agreement_cancellation_request_status
    import capo_marketplace_agreement.types.agreement_cancellation_request_summary
    import capo_marketplace_agreement.types.agreement_entitlement
    import capo_marketplace_agreement.types.agreement_id
    import capo_marketplace_agreement.types.agreement_invoice_line_item_group_summary
    import capo_marketplace_agreement.types.agreement_proposal_id
    import capo_marketplace_agreement.types.agreement_request_id
    import capo_marketplace_agreement.types.agreement_request_status
    import capo_marketplace_agreement.types.agreement_request_summary
    import capo_marketplace_agreement.types.agreement_request_term
    import capo_marketplace_agreement.types.agreement_request_terms_max_results
    import capo_marketplace_agreement.types.agreement_type
    import capo_marketplace_agreement.types.agreement_view_summary
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_request_entry_list
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_request_input
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_request_output
    import capo_marketplace_agreement.types.billing_adjustment_request_id
    import capo_marketplace_agreement.types.billing_adjustment_status
    import capo_marketplace_agreement.types.billing_adjustment_summary
    import capo_marketplace_agreement.types.buyer_agreement_approval_approver_input
    import capo_marketplace_agreement.types.buyer_agreement_approval_rejection_input
    import capo_marketplace_agreement.types.cancel_agreement_cancellation_request_input
    import capo_marketplace_agreement.types.cancel_agreement_cancellation_request_output
    import capo_marketplace_agreement.types.cancel_agreement_input
    import capo_marketplace_agreement.types.cancel_agreement_output
    import capo_marketplace_agreement.types.cancel_agreement_payment_request_input
    import capo_marketplace_agreement.types.cancel_agreement_payment_request_output
    import capo_marketplace_agreement.types.cancel_agreement_request_input
    import capo_marketplace_agreement.types.cancel_agreement_request_output
    import capo_marketplace_agreement.types.catalog
    import capo_marketplace_agreement.types.charge
    import capo_marketplace_agreement.types.client_token
    import capo_marketplace_agreement.types.create_agreement_request_input
    import capo_marketplace_agreement.types.create_agreement_request_output
    import capo_marketplace_agreement.types.describe_agreement_input
    import capo_marketplace_agreement.types.describe_agreement_output
    import capo_marketplace_agreement.types.filter_list
    import capo_marketplace_agreement.types.get_agreement_approval_input
    import capo_marketplace_agreement.types.get_agreement_approval_output
    import capo_marketplace_agreement.types.get_agreement_cancellation_request_input
    import capo_marketplace_agreement.types.get_agreement_cancellation_request_output
    import capo_marketplace_agreement.types.get_agreement_contacts_input
    import capo_marketplace_agreement.types.get_agreement_contacts_output
    import capo_marketplace_agreement.types.get_agreement_entitlements_input
    import capo_marketplace_agreement.types.get_agreement_entitlements_output
    import capo_marketplace_agreement.types.get_agreement_payment_request_input
    import capo_marketplace_agreement.types.get_agreement_payment_request_output
    import capo_marketplace_agreement.types.get_agreement_request_approval_plans_input
    import capo_marketplace_agreement.types.get_agreement_request_approval_plans_output
    import capo_marketplace_agreement.types.get_agreement_request_input
    import capo_marketplace_agreement.types.get_agreement_request_output
    import capo_marketplace_agreement.types.get_agreement_request_terms_input
    import capo_marketplace_agreement.types.get_agreement_request_terms_output
    import capo_marketplace_agreement.types.get_agreement_terms_input
    import capo_marketplace_agreement.types.get_agreement_terms_output
    import capo_marketplace_agreement.types.get_billing_adjustment_request_input
    import capo_marketplace_agreement.types.get_billing_adjustment_request_output
    import capo_marketplace_agreement.types.intent
    import capo_marketplace_agreement.types.invoice_billing_period
    import capo_marketplace_agreement.types.invoice_description
    import capo_marketplace_agreement.types.invoice_type
    import capo_marketplace_agreement.types.line_item_group_by
    import capo_marketplace_agreement.types.list_agreement_approvals_input
    import capo_marketplace_agreement.types.list_agreement_approvals_output
    import capo_marketplace_agreement.types.list_agreement_cancellation_requests_input
    import capo_marketplace_agreement.types.list_agreement_cancellation_requests_output
    import capo_marketplace_agreement.types.list_agreement_charges_input
    import capo_marketplace_agreement.types.list_agreement_charges_output
    import capo_marketplace_agreement.types.list_agreement_invoice_line_items_input
    import capo_marketplace_agreement.types.list_agreement_invoice_line_items_output
    import capo_marketplace_agreement.types.list_agreement_payment_requests_input
    import capo_marketplace_agreement.types.list_agreement_payment_requests_output
    import capo_marketplace_agreement.types.list_agreement_requests_input
    import capo_marketplace_agreement.types.list_agreement_requests_output
    import capo_marketplace_agreement.types.list_billing_adjustment_requests_input
    import capo_marketplace_agreement.types.list_billing_adjustment_requests_output
    import capo_marketplace_agreement.types.max_results
    import capo_marketplace_agreement.types.next_token
    import capo_marketplace_agreement.types.party_type
    import capo_marketplace_agreement.types.payment_request_description
    import capo_marketplace_agreement.types.payment_request_id
    import capo_marketplace_agreement.types.payment_request_name
    import capo_marketplace_agreement.types.payment_request_rejection_reason
    import capo_marketplace_agreement.types.payment_request_status
    import capo_marketplace_agreement.types.payment_request_summary
    import capo_marketplace_agreement.types.positive_amount_upto8_decimals
    import capo_marketplace_agreement.types.purchase_order_reference
    import capo_marketplace_agreement.types.purchase_orders
    import capo_marketplace_agreement.types.reject_agreement_approval_input
    import capo_marketplace_agreement.types.reject_agreement_approval_output
    import capo_marketplace_agreement.types.reject_agreement_cancellation_request_input
    import capo_marketplace_agreement.types.reject_agreement_cancellation_request_output
    import capo_marketplace_agreement.types.reject_agreement_payment_request_input
    import capo_marketplace_agreement.types.reject_agreement_payment_request_output
    import capo_marketplace_agreement.types.requested_term_list
    import capo_marketplace_agreement.types.resource_id
    import capo_marketplace_agreement.types.search_agreements_input
    import capo_marketplace_agreement.types.search_agreements_output
    import capo_marketplace_agreement.types.send_agreement_cancellation_request_input
    import capo_marketplace_agreement.types.send_agreement_cancellation_request_output
    import capo_marketplace_agreement.types.send_agreement_payment_request_input
    import capo_marketplace_agreement.types.send_agreement_payment_request_output
    import capo_marketplace_agreement.types.sort
    import capo_marketplace_agreement.types.start_agreement_approvals_input
    import capo_marketplace_agreement.types.start_agreement_approvals_output
    import capo_marketplace_agreement.types.tax_configuration
    import capo_marketplace_agreement.types.term_id
    import capo_marketplace_agreement.types.timestamp
    import capo_marketplace_agreement.types.update_purchase_orders_input
    import capo_marketplace_agreement.types.update_purchase_orders_output


class AsyncMarketplaceAgreementClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_0", "rpcv2Cbor"]
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncMarketplaceAgreementClient:
    """A client for the ``MarketplaceAgreement`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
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
        protocol: Literal["awsJson1_0", "rpcv2Cbor"] = "awsJson1_0",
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
        self._config = AsyncMarketplaceAgreementClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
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
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncMarketplaceAgreementClientConfig = config_overrides or {}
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
            protocol=overrides.get(
                "protocol", self._config.get("protocol", "awsJson1_0")
            ),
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

    async def accept_agreement_approval(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        buyer_agreement_approval_approver_input: Optional[
            "capo_marketplace_agreement.types.buyer_agreement_approval_approver_input.BuyerAgreementApprovalApproverInput"
        ] = None,
    ) -> "capo_marketplace_agreement.types.accept_agreement_approval_output.AcceptAgreementApprovalOutput":
        """<p>Allows the management account or a delegated administrator of the buyer's AWS organization to approve an agreement approval that is in <code>PENDING_APPROVAL</code> status, as the organization administrator approver or on behalf of another approver. Once every level is approved, the agreement approval transitions to <code>APPROVED</code> status. You can optionally provide purchase order references and a note.</p>

        Args:
            buyer_agreement_approval_approver_input (capo_marketplace_agreement.types.buyer_agreement_approval_approver_input.BuyerAgreementApprovalApproverInput, optional): <p>The approval decision for an agreement approval that the buyer's organization requires.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Approve an agreement approval

            >>> await client.accept_agreement_approval(buyer_agreement_approval_approver_input={'agreementApprovalId': 'apr-EXAMPLE9s0t1u2v3w4x', 'purchaseOrders': [{'chargeId': 'ch-EXAMPLE4b4296145c3EXAMPLE56', 'purchaseOrderReference': 'PO-123'}], 'note': 'Approved. Budget confirmed for this fiscal year.'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.accept_agreement_approval_input.AcceptAgreementApprovalInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.accept_agreement_approval_output.AcceptAgreementApprovalOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.accept_agreement_approval

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.accept_agreement_approval.async_accept_agreement_approval(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.accept_agreement_approval

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.accept_agreement_approval.async_accept_agreement_approval(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.accept_agreement_approval_input.AcceptAgreementApprovalInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.accept_agreement_approval_input

            return capo_marketplace_agreement.types.accept_agreement_approval_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("AcceptAgreementApproval", redact_input=_redact_input),
        )
        input_: capo_marketplace_agreement.types.accept_agreement_approval_input.AcceptAgreementApprovalInput = {}
        if buyer_agreement_approval_approver_input is not None:
            input_["buyer_agreement_approval_approver_input"] = (
                buyer_agreement_approval_approver_input
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def accept_agreement_cancellation_request(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        agreement_cancellation_request_id: "capo_marketplace_agreement.types.agreement_cancellation_request_id.AgreementCancellationRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.accept_agreement_cancellation_request_output.AcceptAgreementCancellationRequestOutput":
        """<p>Allows buyers (acceptors) to accept a cancellation request that is in <code>PENDING_APPROVAL</code> status. Once accepted, the cancellation request transitions to <code>APPROVED</code> status and the agreement cancellation will be processed.</p> <note> <p>Only cancellation requests in <code>PENDING_APPROVAL</code> status can be accepted. A <code>ConflictException</code> is thrown if the cancellation request is in any other status.</p> </note>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement associated with the cancellation request.</p>
            agreement_cancellation_request_id (str): <p>The unique identifier of the cancellation request to accept.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.accept_agreement_cancellation_request_input.AcceptAgreementCancellationRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.accept_agreement_cancellation_request_output.AcceptAgreementCancellationRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.accept_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.accept_agreement_cancellation_request.async_accept_agreement_cancellation_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.accept_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.accept_agreement_cancellation_request.async_accept_agreement_cancellation_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.accept_agreement_cancellation_request_output.AcceptAgreementCancellationRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.accept_agreement_cancellation_request_output

            return capo_marketplace_agreement.types.accept_agreement_cancellation_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "AcceptAgreementCancellationRequest", redact_output=_redact_output
            ),
        )
        input_: capo_marketplace_agreement.types.accept_agreement_cancellation_request_input.AcceptAgreementCancellationRequestInput = {
            "agreement_id": agreement_id,
            "agreement_cancellation_request_id": agreement_cancellation_request_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def accept_agreement_payment_request(
        self,
        *,
        payment_request_id: "capo_marketplace_agreement.types.payment_request_id.PaymentRequestId",
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        purchase_order_reference: Optional[
            "capo_marketplace_agreement.types.purchase_order_reference.PurchaseOrderReference"
        ] = None,
    ) -> "capo_marketplace_agreement.types.accept_agreement_payment_request_output.AcceptAgreementPaymentRequestOutput":
        """<p>Allows buyers (acceptors) to accept a payment request that is in <code>PENDING_APPROVAL</code> status. Once accepted, the payment request transitions to <code>APPROVED</code> status and the charge will be processed. Buyers can optionally provide a purchase order reference for their internal tracking.</p> <note> <p>Only payment requests in <code>PENDING_APPROVAL</code> status can be accepted. A <code>ConflictException</code> is thrown if the payment request is in any other status.</p> </note>

        Args:
            payment_request_id (str): <p>The unique identifier of the payment request to accept.</p>
            agreement_id (str): <p>The unique identifier of the agreement associated with the payment request.</p>
            purchase_order_reference (str, optional): <p>An optional purchase order reference that buyers can provide to associate the payment request with their internal purchase order system.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.accept_agreement_payment_request_input.AcceptAgreementPaymentRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.accept_agreement_payment_request_output.AcceptAgreementPaymentRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.accept_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.accept_agreement_payment_request.async_accept_agreement_payment_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.accept_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.accept_agreement_payment_request.async_accept_agreement_payment_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.accept_agreement_payment_request_output.AcceptAgreementPaymentRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.accept_agreement_payment_request_output

            return capo_marketplace_agreement.types.accept_agreement_payment_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "AcceptAgreementPaymentRequest", redact_output=_redact_output
            ),
        )
        input_: capo_marketplace_agreement.types.accept_agreement_payment_request_input.AcceptAgreementPaymentRequestInput = {
            "payment_request_id": payment_request_id,
            "agreement_id": agreement_id,
        }
        if purchase_order_reference is not None:
            input_["purchase_order_reference"] = purchase_order_reference

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def accept_agreement_request(
        self,
        *,
        agreement_request_id: "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        purchase_orders: Optional[
            "capo_marketplace_agreement.types.purchase_orders.PurchaseOrders"
        ] = None,
    ) -> "capo_marketplace_agreement.types.accept_agreement_request_output.AcceptAgreementRequestOutput":
        """<p>Accepts an agreement request to finalize the agreement. The acceptor can optionally provide purchase orders to associate with the agreement charges.</p>

        Args:
            agreement_request_id (str): <p>The unique identifier of the agreement request.</p>
            purchase_orders (list[capo_marketplace_agreement.types.purchase_order.PurchaseOrder], optional): <p>A list of purchase orders associated with accepting a marketplace agreement request.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Request exceeded the maximum allowed limit (quota) for a specific resource or API operation.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.accept_agreement_request_input.AcceptAgreementRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.accept_agreement_request_output.AcceptAgreementRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.accept_agreement_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.accept_agreement_request.async_accept_agreement_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.accept_agreement_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.accept_agreement_request.async_accept_agreement_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AcceptAgreementRequest")
        )
        input_: capo_marketplace_agreement.types.accept_agreement_request_input.AcceptAgreementRequestInput = {
            "agreement_request_id": agreement_request_id
        }
        if purchase_orders is not None:
            input_["purchase_orders"] = purchase_orders

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_create_billing_adjustment_request(
        self,
        *,
        billing_adjustment_request_entries: "capo_marketplace_agreement.types.batch_create_billing_adjustment_request_entry_list.BatchCreateBillingAdjustmentRequestEntryList",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.batch_create_billing_adjustment_request_output.BatchCreateBillingAdjustmentRequestOutput":
        """<p>Allows sellers (proposers) to submit billing adjustment requests for one or more invoices within an agreement. Each entry in the batch specifies an invoice and the adjustment amount. The operation returns successfully created adjustment request IDs and any errors for entries that failed to process.</p> <note> <p>Each entry requires a unique <code>clientToken</code> for idempotency.</p> </note>

        Args:
            billing_adjustment_request_entries (list[capo_marketplace_agreement.types.batch_create_billing_adjustment_request_entry.BatchCreateBillingAdjustmentRequestEntry]): <p>A list of billing adjustment request entries. Each entry specifies the invoice and adjustment details.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create billing adjustment requests

            >>> await client.batch_create_billing_adjustment_request(billing_adjustment_request_entries=[{'originalInvoiceId': 'E2E20230929a108cfae', 'agreementId': 'agmt-SvIzsqYMyQwI3GWgJAe17URx', 'adjustmentAmount': '500.00', 'currencyCode': 'USD', 'clientToken': '71a5e82e-a49b-4075-8c7f-52df1d294379', 'adjustmentReasonCode': 'OTHER', 'description': 'Customer requested adjustment due to service outage during critical business period.'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.batch_create_billing_adjustment_request_input.BatchCreateBillingAdjustmentRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.batch_create_billing_adjustment_request_output.BatchCreateBillingAdjustmentRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.batch_create_billing_adjustment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.batch_create_billing_adjustment_request.async_batch_create_billing_adjustment_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.batch_create_billing_adjustment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.batch_create_billing_adjustment_request.async_batch_create_billing_adjustment_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.batch_create_billing_adjustment_request_input.BatchCreateBillingAdjustmentRequestInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.batch_create_billing_adjustment_request_input

            return capo_marketplace_agreement.types.batch_create_billing_adjustment_request_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "BatchCreateBillingAdjustmentRequest", redact_input=_redact_input
            ),
        )
        input_: capo_marketplace_agreement.types.batch_create_billing_adjustment_request_input.BatchCreateBillingAdjustmentRequestInput = {
            "billing_adjustment_request_entries": billing_adjustment_request_entries
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_agreement(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> (
        "capo_marketplace_agreement.types.cancel_agreement_output.CancelAgreementOutput"
    ):
        """<p>Allows an acceptor to cancel an active agreement. Not all agreements are eligible for cancellation. Use the error response to determine why a cancellation request was rejected.</p>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.cancel_agreement_input.CancelAgreementInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.cancel_agreement_output.CancelAgreementOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.cancel_agreement

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.cancel_agreement.async_cancel_agreement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.cancel_agreement

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.cancel_agreement.async_cancel_agreement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelAgreement")
        )
        input_: capo_marketplace_agreement.types.cancel_agreement_input.CancelAgreementInput = {
            "agreement_id": agreement_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_agreement_cancellation_request(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        agreement_cancellation_request_id: "capo_marketplace_agreement.types.agreement_cancellation_request_id.AgreementCancellationRequestId",
        cancellation_reason: "capo_marketplace_agreement.types.agreement_cancellation_request_cancellation_reason.AgreementCancellationRequestCancellationReason",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.cancel_agreement_cancellation_request_output.CancelAgreementCancellationRequestOutput":
        """<p>Allows sellers (proposers) to withdraw an existing agreement cancellation request that is in a pending state. Once cancelled, the cancellation request transitions to <code>CANCELLED</code> status and can no longer be approved or rejected by the buyer.</p> <note> <p>Only cancellation requests in <code>PENDING_APPROVAL</code> status can be cancelled. A <code>ConflictException</code> is thrown if the cancellation request is in any other status.</p> </note>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement associated with the cancellation request.</p>
            agreement_cancellation_request_id (str): <p>The unique identifier of the cancellation request to cancel.</p>
            cancellation_reason (str): <p>A required message explaining why the cancellation request is being withdrawn (1-2000 characters).</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Cancel a cancellation request

            >>> await client.cancel_agreement_cancellation_request(agreement_cancellation_request_id='acr-752jqvg74yo7k4h56cakk6396', agreement_id='agmt-752jqvg74yo7k4h56cakk6396', cancellation_reason='Requested agreement cancellation by mistake')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.cancel_agreement_cancellation_request_input.CancelAgreementCancellationRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.cancel_agreement_cancellation_request_output.CancelAgreementCancellationRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.cancel_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.cancel_agreement_cancellation_request.async_cancel_agreement_cancellation_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.cancel_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.cancel_agreement_cancellation_request.async_cancel_agreement_cancellation_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.cancel_agreement_cancellation_request_input.CancelAgreementCancellationRequestInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.cancel_agreement_cancellation_request_input

            return capo_marketplace_agreement.types.cancel_agreement_cancellation_request_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_marketplace_agreement.types.cancel_agreement_cancellation_request_output.CancelAgreementCancellationRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.cancel_agreement_cancellation_request_output

            return capo_marketplace_agreement.types.cancel_agreement_cancellation_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CancelAgreementCancellationRequest",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_marketplace_agreement.types.cancel_agreement_cancellation_request_input.CancelAgreementCancellationRequestInput = {
            "agreement_id": agreement_id,
            "agreement_cancellation_request_id": agreement_cancellation_request_id,
            "cancellation_reason": cancellation_reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_agreement_payment_request(
        self,
        *,
        payment_request_id: "capo_marketplace_agreement.types.payment_request_id.PaymentRequestId",
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.cancel_agreement_payment_request_output.CancelAgreementPaymentRequestOutput":
        """<p>Allows sellers (proposers) to cancel a payment request that is in <code>PENDING_APPROVAL</code> status. Once cancelled, the payment request transitions to <code>CANCELLED</code> status and can no longer be accepted or rejected by the buyer.</p> <note> <p>Only payment requests in <code>PENDING_APPROVAL</code> status can be cancelled. A <code>ConflictException</code> is thrown if the payment request is in any other status.</p> </note>

        Args:
            payment_request_id (str): <p>The unique identifier of the payment request to cancel.</p>
            agreement_id (str): <p>The unique identifier of the agreement associated with the payment request.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.cancel_agreement_payment_request_input.CancelAgreementPaymentRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.cancel_agreement_payment_request_output.CancelAgreementPaymentRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.cancel_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.cancel_agreement_payment_request.async_cancel_agreement_payment_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.cancel_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.cancel_agreement_payment_request.async_cancel_agreement_payment_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.cancel_agreement_payment_request_output.CancelAgreementPaymentRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.cancel_agreement_payment_request_output

            return capo_marketplace_agreement.types.cancel_agreement_payment_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CancelAgreementPaymentRequest", redact_output=_redact_output
            ),
        )
        input_: capo_marketplace_agreement.types.cancel_agreement_payment_request_input.CancelAgreementPaymentRequestInput = {
            "payment_request_id": payment_request_id,
            "agreement_id": agreement_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_agreement_request(
        self,
        *,
        agreement_request_id: "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.cancel_agreement_request_output.CancelAgreementRequestOutput":
        """<p>Allows buyers (acceptors) to cancel an agreement request that is in <code>PENDING_APPROVAL</code> status, or in <code>APPROVED</code> status when no agreement has been created from it. Once cancelled, the agreement request transitions to <code>CANCELLED</code> status and its open agreement approvals are cancelled.</p>

        Args:
            agreement_request_id (str): <p>The unique identifier of the agreement request to cancel.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Cancel an agreement request

            >>> await client.cancel_agreement_request(agreement_request_id='ar-EXAMPLE4a539b123d4EXAMPLE78')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.cancel_agreement_request_input.CancelAgreementRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.cancel_agreement_request_output.CancelAgreementRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.cancel_agreement_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.cancel_agreement_request.async_cancel_agreement_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.cancel_agreement_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.cancel_agreement_request.async_cancel_agreement_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelAgreementRequest")
        )
        input_: capo_marketplace_agreement.types.cancel_agreement_request_input.CancelAgreementRequestInput = {
            "agreement_request_id": agreement_request_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agreement_request(
        self,
        *,
        intent: "capo_marketplace_agreement.types.intent.Intent",
        requested_terms: "capo_marketplace_agreement.types.requested_term_list.RequestedTermList",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        client_token: Optional[
            "capo_marketplace_agreement.types.client_token.ClientToken"
        ] = None,
        source_agreement_identifier: Optional[
            "capo_marketplace_agreement.types.resource_id.ResourceId"
        ] = None,
        agreement_proposal_identifier: Optional[
            "capo_marketplace_agreement.types.agreement_proposal_id.AgreementProposalId"
        ] = None,
        tax_configuration: Optional[
            "capo_marketplace_agreement.types.tax_configuration.TaxConfiguration"
        ] = None,
        acceptor_contact: Optional[
            "capo_marketplace_agreement.types.acceptor_contact.AcceptorContact"
        ] = None,
    ) -> "capo_marketplace_agreement.types.create_agreement_request_output.CreateAgreementRequestOutput":
        """<p>Creates an agreement request that acts as a quote for the terms you want to accept. The agreement request captures the requested terms, calculates charges, and returns a summary. Use <code>AcceptAgreementRequest</code> with the returned <code>agreementRequestId</code> to finalize the agreement.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            intent (capo_marketplace_agreement.types.intent.Intent): <p>The purpose and desired outcome of the agreement request. This is a required parameter that determines how the agreement request is processed.</p> <ul> <li> <p> <code>NEW</code> – Creates a new agreement for terms in the request.</p> </li> <li> <p> <code>AMEND</code> – Modifies an existing agreement with terms that are accepted in the request.</p> </li> <li> <p> <code>REPLACE</code> – Creates a new agreement with accepted terms and replaces the existing agreement.</p> </li> </ul>
            requested_terms (list[capo_marketplace_agreement.types.requested_term.RequestedTerm]): <p>A list of terms that define what is being accepted as part of the agreement. Some terms require configuration.</p>
            source_agreement_identifier (str, optional): <p>The agreement's identifier that the request acts upon.</p> <important> <p> This parameter is required for all non-<code>NEW</code> intents (i.e., <code>AMEND</code> or <code>REPLACE</code>). Don't provide this parameter if the intent is <code>NEW</code>. </p> </important>
            agreement_proposal_identifier (str, optional): <p>The agreement proposal signed by the proposer. The proposal includes the requested resources and the terms that outline an agreement outcome.</p> <important> <p> This parameter is required if the intent is not <code>AMEND</code>.</p> </important>
            tax_configuration (capo_marketplace_agreement.types.tax_configuration.TaxConfiguration, optional): <p>Configuration for tax estimation in the agreement request response.</p>
            acceptor_contact (capo_marketplace_agreement.types.acceptor_contact.AcceptorContact, optional): <p>The contact information of the acceptor.</p> <important> <p>Don't provide this parameter if the intent is <code>AMEND</code>.</p> </important>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Request exceeded the maximum allowed limit (quota) for a specific resource or API operation.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.create_agreement_request_input.CreateAgreementRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.create_agreement_request_output.CreateAgreementRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.create_agreement_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.create_agreement_request.async_create_agreement_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.create_agreement_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.create_agreement_request.async_create_agreement_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.create_agreement_request_input.CreateAgreementRequestInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.create_agreement_request_input

            return capo_marketplace_agreement.types.create_agreement_request_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateAgreementRequest", redact_input=_redact_input),
        )
        input_: capo_marketplace_agreement.types.create_agreement_request_input.CreateAgreementRequestInput = {
            "intent": intent,
            "requested_terms": requested_terms,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if source_agreement_identifier is not None:
            input_["source_agreement_identifier"] = source_agreement_identifier
        if agreement_proposal_identifier is not None:
            input_["agreement_proposal_identifier"] = agreement_proposal_identifier
        if tax_configuration is not None:
            input_["tax_configuration"] = tax_configuration
        if acceptor_contact is not None:
            input_["acceptor_contact"] = acceptor_contact

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_agreement(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.describe_agreement_output.DescribeAgreementOutput":
        """<p>Provides details about an agreement, such as the proposer, acceptor, start date, and end date.</p>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.describe_agreement_input.DescribeAgreementInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.describe_agreement_output.DescribeAgreementOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.describe_agreement

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.describe_agreement.async_describe_agreement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.describe_agreement

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.describe_agreement.async_describe_agreement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAgreement")
        )
        input_: capo_marketplace_agreement.types.describe_agreement_input.DescribeAgreementInput = {
            "agreement_id": agreement_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agreement_approval(
        self,
        *,
        agreement_approval_id: "capo_marketplace_agreement.types.agreement_approval_id.AgreementApprovalId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_approval_output.GetAgreementApprovalOutput":
        """<p>Retrieves detailed information about a specific agreement approval, including its approval levels, the approvers at each level, and the decision of each approver. The acceptor, or the management account or a delegated administrator of the acceptor's AWS organization, can call this operation.</p>

        Args:
            agreement_approval_id (str): <p>The unique identifier of the agreement approval to retrieve.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an agreement approval

            >>> await client.get_agreement_approval(agreement_approval_id='apr-EXAMPLE9s0t1u2v3w4x')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_approval_input.GetAgreementApprovalInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_approval_output.GetAgreementApprovalOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_approval

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_approval.async_get_agreement_approval(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_approval

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_approval.async_get_agreement_approval(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.get_agreement_approval_output.GetAgreementApprovalOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.get_agreement_approval_output

            return capo_marketplace_agreement.types.get_agreement_approval_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgreementApproval", redact_output=_redact_output),
        )
        input_: capo_marketplace_agreement.types.get_agreement_approval_input.GetAgreementApprovalInput = {
            "agreement_approval_id": agreement_approval_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agreement_cancellation_request(
        self,
        *,
        agreement_cancellation_request_id: "capo_marketplace_agreement.types.agreement_cancellation_request_id.AgreementCancellationRequestId",
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_cancellation_request_output.GetAgreementCancellationRequestOutput":
        """<p>Retrieves detailed information about a specific agreement cancellation request. Both sellers (proposers) and buyers (acceptors) can use this operation to view cancellation requests associated with their agreements.</p>

        Args:
            agreement_cancellation_request_id (str): <p>The unique identifier of the cancellation request.</p>
            agreement_id (str): <p>The unique identifier of the agreement associated with the cancellation request.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a cancellation request

            >>> await client.get_agreement_cancellation_request(agreement_id='agmt-752jqvg74yo7k', agreement_cancellation_request_id='acr-sgew33rhsds')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_cancellation_request_input.GetAgreementCancellationRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_cancellation_request_output.GetAgreementCancellationRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_cancellation_request.async_get_agreement_cancellation_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_cancellation_request.async_get_agreement_cancellation_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.get_agreement_cancellation_request_output.GetAgreementCancellationRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.get_agreement_cancellation_request_output

            return capo_marketplace_agreement.types.get_agreement_cancellation_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetAgreementCancellationRequest", redact_output=_redact_output
            ),
        )
        input_: capo_marketplace_agreement.types.get_agreement_cancellation_request_input.GetAgreementCancellationRequestInput = {
            "agreement_cancellation_request_id": agreement_cancellation_request_id,
            "agreement_id": agreement_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agreement_contacts(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_contacts_output.GetAgreementContactsOutput":
        """<p>Obtains details about the acceptor's contact information for an active agreement that you participate in as the proposer, acceptor, or manufacturer.</p> <note> <p>If the acceptor's contact information isn't available, the operation succeeds but doesn't return <code>acceptorContact</code>. This happens when the acceptor didn't provide it, the information was removed, or the agreement isn't active.</p> </note>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get the contacts captured on an agreement

            >>> await client.get_agreement_contacts(agreement_id='agmt-xxxxxxx')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_contacts_input.GetAgreementContactsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_contacts_output.GetAgreementContactsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_contacts

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_contacts.async_get_agreement_contacts(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_contacts

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_contacts.async_get_agreement_contacts(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.get_agreement_contacts_output.GetAgreementContactsOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.get_agreement_contacts_output

            return capo_marketplace_agreement.types.get_agreement_contacts_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgreementContacts", redact_output=_redact_output),
        )
        input_: capo_marketplace_agreement.types.get_agreement_contacts_input.GetAgreementContactsInput = {
            "agreement_id": agreement_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agreement_entitlements(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_entitlements_output.GetAgreementEntitlementsOutput":
        """<p>Obtains details about the entitlements of an agreement.</p>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement.</p>
            max_results (int, optional): <p>The maximum number of agreement entitlements to return in the response.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_entitlements_input.GetAgreementEntitlementsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_entitlements_output.GetAgreementEntitlementsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_entitlements

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_entitlements.async_get_agreement_entitlements(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_entitlements

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_entitlements.async_get_agreement_entitlements(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.get_agreement_entitlements_output.GetAgreementEntitlementsOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.get_agreement_entitlements_output

            return capo_marketplace_agreement.types.get_agreement_entitlements_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgreementEntitlements", redact_output=_redact_output),
        )
        input_: capo_marketplace_agreement.types.get_agreement_entitlements_input.GetAgreementEntitlementsInput = {
            "agreement_id": agreement_id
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

    async def iter_get_agreement_entitlements(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.agreement_entitlement.AgreementEntitlement]":
        _token = next_token
        while True:
            _response = await self.get_agreement_entitlements(
                config_overrides=config_overrides,
                agreement_id=agreement_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agreement_entitlements",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_agreement_payment_request(
        self,
        *,
        payment_request_id: "capo_marketplace_agreement.types.payment_request_id.PaymentRequestId",
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_payment_request_output.GetAgreementPaymentRequestOutput":
        """<p>Retrieves detailed information about a specific payment request. Both sellers (proposers) and buyers (acceptors) can use this operation to view payment requests associated with their agreements. The response includes the current status, charge details, timestamps, and the charge ID if the request has been approved.</p> <note> <p>The calling identity must be either the acceptor or proposer of the payment request. A <code>ResourceNotFoundException</code> is returned if the payment request does not exist.</p> </note>

        Args:
            payment_request_id (str): <p>The identifier of the payment request.</p>
            agreement_id (str): <p>The unique identifier of the agreement associated with the payment request.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_payment_request_input.GetAgreementPaymentRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_payment_request_output.GetAgreementPaymentRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_payment_request.async_get_agreement_payment_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_payment_request.async_get_agreement_payment_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.get_agreement_payment_request_output.GetAgreementPaymentRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.get_agreement_payment_request_output

            return capo_marketplace_agreement.types.get_agreement_payment_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetAgreementPaymentRequest", redact_output=_redact_output
            ),
        )
        input_: capo_marketplace_agreement.types.get_agreement_payment_request_input.GetAgreementPaymentRequestInput = {
            "payment_request_id": payment_request_id,
            "agreement_id": agreement_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agreement_request(
        self,
        *,
        agreement_request_id: "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_request_output.GetAgreementRequestOutput":
        """<p>Retrieves detailed information about a specific agreement request, including its status, intent, approval requirement, and charges. The acceptor, or the management account or a delegated administrator of the acceptor's AWS organization, can call this operation.</p>

        Args:
            agreement_request_id (str): <p>The unique identifier of the agreement request.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an agreement request

            >>> await client.get_agreement_request(agreement_request_id='ar-EXAMPLE4a539b123d4EXAMPLE78')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_request_input.GetAgreementRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_request_output.GetAgreementRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_request.async_get_agreement_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_request.async_get_agreement_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgreementRequest")
        )
        input_: capo_marketplace_agreement.types.get_agreement_request_input.GetAgreementRequestInput = {
            "agreement_request_id": agreement_request_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agreement_request_approval_plans(
        self,
        *,
        agreement_request_id: "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_request_approval_plans_output.GetAgreementRequestApprovalPlansOutput":
        """<p>Retrieves the approval plans that apply to an agreement request. The acceptor, or the management account or a delegated administrator of the acceptor's AWS organization, can call this operation. Each approval plan lists its approval levels and the approvers at each level. Pass the <code>planReference</code> of an approval plan to <code>StartAgreementApprovals</code> to start an agreement approval for it.</p>

        Args:
            agreement_request_id (str): <p>The unique identifier of the agreement request to retrieve the approval plans for.</p>
            max_results (int, optional): <p>The maximum number of approval plans to return in a single response (1-50). Default is 10.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get the approval plans of an agreement request

            >>> await client.get_agreement_request_approval_plans(agreement_request_id='ar-EXAMPLE4a539b123d4EXAMPLE78')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_request_approval_plans_input.GetAgreementRequestApprovalPlansInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_request_approval_plans_output.GetAgreementRequestApprovalPlansOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_request_approval_plans

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_request_approval_plans.async_get_agreement_request_approval_plans(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_request_approval_plans

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_request_approval_plans.async_get_agreement_request_approval_plans(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.get_agreement_request_approval_plans_output.GetAgreementRequestApprovalPlansOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.get_agreement_request_approval_plans_output

            return capo_marketplace_agreement.types.get_agreement_request_approval_plans_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetAgreementRequestApprovalPlans", redact_output=_redact_output
            ),
        )
        input_: capo_marketplace_agreement.types.get_agreement_request_approval_plans_input.GetAgreementRequestApprovalPlansInput = {
            "agreement_request_id": agreement_request_id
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

    async def iter_get_agreement_request_approval_plans(
        self,
        *,
        agreement_request_id: "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.agreement_approval_plan.AgreementApprovalPlan]":
        _token = next_token
        while True:
            _response = await self.get_agreement_request_approval_plans(
                config_overrides=config_overrides,
                agreement_request_id=agreement_request_id,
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

    async def get_agreement_request_terms(
        self,
        *,
        agreement_request_id: "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.agreement_request_terms_max_results.AgreementRequestTermsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_request_terms_output.GetAgreementRequestTermsOutput":
        """<p>Retrieves the terms proposed for an agreement request, such as pricing, legal, and renewal terms. The acceptor, or the management account or a delegated administrator of the acceptor's AWS organization, can call this operation. This operation is similar to <code>GetAgreementTerms</code>, but it takes an <code>agreementRequestId</code> instead of an <code>agreementId</code>.</p>

        Args:
            agreement_request_id (str): <p>The unique identifier of the agreement request.</p>
            max_results (int, optional): <p>The maximum number of terms to return in the response.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get the terms of an agreement request

            >>> await client.get_agreement_request_terms(agreement_request_id='ar-EXAMPLE4a539b123d4EXAMPLE78')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_request_terms_input.GetAgreementRequestTermsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_request_terms_output.GetAgreementRequestTermsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_request_terms

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_request_terms.async_get_agreement_request_terms(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_request_terms

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_request_terms.async_get_agreement_request_terms(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgreementRequestTerms")
        )
        input_: capo_marketplace_agreement.types.get_agreement_request_terms_input.GetAgreementRequestTermsInput = {
            "agreement_request_id": agreement_request_id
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

    async def iter_get_agreement_request_terms(
        self,
        *,
        agreement_request_id: "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.agreement_request_terms_max_results.AgreementRequestTermsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.agreement_request_term.AgreementRequestTerm]":
        _token = next_token
        while True:
            _response = await self.get_agreement_request_terms(
                config_overrides=config_overrides,
                agreement_request_id=agreement_request_id,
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

    async def get_agreement_terms(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.get_agreement_terms_output.GetAgreementTermsOutput":
        """<p>Obtains details about the terms in an agreement that you participated in as proposer or acceptor.</p> <p>The details include:</p> <ul> <li> <p> <code>TermType</code> – The type of term, such as <code>LegalTerm</code>, <code>RenewalTerm</code>, or <code>ConfigurableUpfrontPricingTerm</code>.</p> </li> <li> <p> <code>TermID</code> – The ID of the particular term, which is common between offer and agreement.</p> </li> <li> <p> <code>TermPayload</code> – The key information contained in the term, such as the EULA for <code>LegalTerm</code> or pricing and dimensions for various pricing terms, such as <code>ConfigurableUpfrontPricingTerm</code> or <code>UsageBasedPricingTerm</code>.</p> </li> </ul> <ul> <li> <p> <code>Configuration</code> – The buyer/acceptor's selection at the time of agreement creation, such as the number of units purchased for a dimension or setting the <code>EnableAutoRenew</code> flag.</p> </li> </ul>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement.</p>
            max_results (int, optional): <p>The maximum number of agreements to return in the response.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_agreement_terms_input.GetAgreementTermsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_agreement_terms_output.GetAgreementTermsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_terms

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_agreement_terms.async_get_agreement_terms(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_terms

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_agreement_terms.async_get_agreement_terms(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgreementTerms")
        )
        input_: capo_marketplace_agreement.types.get_agreement_terms_input.GetAgreementTermsInput = {
            "agreement_id": agreement_id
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

    async def iter_get_agreement_terms(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.accepted_term.AcceptedTerm]":
        _token = next_token
        while True:
            _response = await self.get_agreement_terms(
                config_overrides=config_overrides,
                agreement_id=agreement_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("accepted_terms",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_billing_adjustment_request(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        billing_adjustment_request_id: "capo_marketplace_agreement.types.billing_adjustment_request_id.BillingAdjustmentRequestId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.get_billing_adjustment_request_output.GetBillingAdjustmentRequestOutput":
        """<p>Retrieves detailed information about a specific billing adjustment request. Sellers (proposers) can use this operation to view the status and details of a billing adjustment request they submitted.</p>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement associated with the billing adjustment request.</p>
            billing_adjustment_request_id (str): <p>The unique identifier of the billing adjustment request.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a billing adjustment request

            >>> await client.get_billing_adjustment_request(billing_adjustment_request_id='ba-1a2b3c4d5e6f7g', agreement_id='agmt-SvIzsqYMyQwI3GWgJAe17URx')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.get_billing_adjustment_request_input.GetBillingAdjustmentRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.get_billing_adjustment_request_output.GetBillingAdjustmentRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_billing_adjustment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.get_billing_adjustment_request.async_get_billing_adjustment_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_billing_adjustment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.get_billing_adjustment_request.async_get_billing_adjustment_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBillingAdjustmentRequest")
        )
        input_: capo_marketplace_agreement.types.get_billing_adjustment_request_input.GetBillingAdjustmentRequestInput = {
            "agreement_id": agreement_id,
            "billing_adjustment_request_id": billing_adjustment_request_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agreement_approvals(
        self,
        *,
        party_type: "capo_marketplace_agreement.types.agreement_approval_party_type.AgreementApprovalPartyType",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        agreement_request_id: Optional[
            "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId"
        ] = None,
        approval_type: Optional[
            "capo_marketplace_agreement.types.agreement_approval_type.AgreementApprovalType"
        ] = None,
        status: Optional[
            "capo_marketplace_agreement.types.agreement_approval_status.AgreementApprovalStatus"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.list_agreement_approvals_output.ListAgreementApprovalsOutput":
        """<p>Lists agreement approvals available to you as a buyer. Use <code>REQUESTER</code> as the <code>partyType</code> to list the agreement approvals that your account started. Use <code>AWS_ORGANIZATION_ADMIN</code> to list the agreement approvals in your AWS organization, if your account is the management account or a delegated administrator of the organization. You can filter the results by agreement request, approval type, and status.</p>

        Args:
            catalog (str, optional): <p>An optional parameter to filter agreement approvals by catalog (for example, <code>AWSMarketplace</code>).</p>
            party_type (capo_marketplace_agreement.types.agreement_approval_party_type.AgreementApprovalPartyType): <p>The party type for the agreement approvals. Required parameter. Use <code>REQUESTER</code> to list agreement approvals for agreement requests that you created, or <code>AWS_ORGANIZATION_ADMIN</code> to list agreement approvals as an AWS Organizations administrator.</p>
            agreement_request_id (str, optional): <p>An optional parameter to filter agreement approvals for a specific agreement request.</p>
            approval_type (capo_marketplace_agreement.types.agreement_approval_type.AgreementApprovalType, optional): <p>An optional parameter to filter agreement approvals by type. The only valid value is <code>BUYER_AGREEMENT_APPROVAL</code>.</p>
            status (capo_marketplace_agreement.types.agreement_approval_status.AgreementApprovalStatus, optional): <p>An optional parameter to filter agreement approvals by status. Valid values include <code>PENDING_APPROVAL</code>, <code>APPROVED</code>, <code>REJECTED</code>, <code>EXPIRED</code>, and <code>CANCELLED</code>. If you don't specify a status, agreement approvals of all statuses are returned.</p>
            max_results (int, optional): <p>The maximum number of agreement approvals to return in a single response (1-50). Default is 20.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List agreement approvals

            >>> await client.list_agreement_approvals(party_type='REQUESTER', status='PENDING_APPROVAL', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.list_agreement_approvals_input.ListAgreementApprovalsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.list_agreement_approvals_output.ListAgreementApprovalsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_approvals

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_approvals.async_list_agreement_approvals(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_approvals

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_approvals.async_list_agreement_approvals(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgreementApprovals")
        )
        input_: capo_marketplace_agreement.types.list_agreement_approvals_input.ListAgreementApprovalsInput = {
            "party_type": party_type
        }
        if catalog is not None:
            input_["catalog"] = catalog
        if agreement_request_id is not None:
            input_["agreement_request_id"] = agreement_request_id
        if approval_type is not None:
            input_["approval_type"] = approval_type
        if status is not None:
            input_["status"] = status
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

    async def iter_list_agreement_approvals(
        self,
        *,
        party_type: "capo_marketplace_agreement.types.agreement_approval_party_type.AgreementApprovalPartyType",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        agreement_request_id: Optional[
            "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId"
        ] = None,
        approval_type: Optional[
            "capo_marketplace_agreement.types.agreement_approval_type.AgreementApprovalType"
        ] = None,
        status: Optional[
            "capo_marketplace_agreement.types.agreement_approval_status.AgreementApprovalStatus"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.agreement_approval_summary.AgreementApprovalSummary]":
        _token = next_token
        while True:
            _response = await self.list_agreement_approvals(
                config_overrides=config_overrides,
                catalog=catalog,
                party_type=party_type,
                agreement_request_id=agreement_request_id,
                approval_type=approval_type,
                status=status,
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

    async def list_agreement_cancellation_requests(
        self,
        *,
        party_type: "capo_marketplace_agreement.types.party_type.PartyType",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        agreement_id: Optional[
            "capo_marketplace_agreement.types.agreement_id.AgreementId"
        ] = None,
        status: Optional[
            "capo_marketplace_agreement.types.agreement_cancellation_request_status.AgreementCancellationRequestStatus"
        ] = None,
        agreement_type: Optional[
            "capo_marketplace_agreement.types.agreement_type.AgreementType"
        ] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.list_agreement_cancellation_requests_output.ListAgreementCancellationRequestsOutput":
        """<p>Lists agreement cancellation requests available to you as a seller or buyer. Both sellers (proposers) and buyers (acceptors) can use this operation to find cancellation requests by specifying their party type and applying optional filters.</p> <note> <p> <code>PartyType</code> is a required parameter. A <code>ValidationException</code> is returned if <code>PartyType</code> is not provided.</p> </note>

        Args:
            party_type (str): <p>The party type for the cancellation requests. Required parameter. Use <code>Proposer</code> to list cancellation requests where you are the seller, or <code>Acceptor</code> to list cancellation requests where you are the buyer.</p>
            agreement_id (str, optional): <p>An optional parameter to filter cancellation requests for a specific agreement.</p>
            status (capo_marketplace_agreement.types.agreement_cancellation_request_status.AgreementCancellationRequestStatus, optional): <p>An optional parameter to filter cancellation requests by status.</p>
            agreement_type (str, optional): <p>An optional parameter to filter cancellation requests by agreement type (e.g., <code>PurchaseAgreement</code>).</p>
            catalog (str, optional): <p>An optional parameter to filter cancellation requests by catalog (e.g., <code>AWSMarketplace</code>).</p>
            max_results (int, optional): <p>The maximum number of cancellation requests to return in the response.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List cancellation requests

            >>> await client.list_agreement_cancellation_requests(party_type='Proposer', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.list_agreement_cancellation_requests_input.ListAgreementCancellationRequestsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.list_agreement_cancellation_requests_output.ListAgreementCancellationRequestsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_cancellation_requests

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_cancellation_requests.async_list_agreement_cancellation_requests(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_cancellation_requests

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_cancellation_requests.async_list_agreement_cancellation_requests(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgreementCancellationRequests")
        )
        input_: capo_marketplace_agreement.types.list_agreement_cancellation_requests_input.ListAgreementCancellationRequestsInput = {
            "party_type": party_type
        }
        if agreement_id is not None:
            input_["agreement_id"] = agreement_id
        if status is not None:
            input_["status"] = status
        if agreement_type is not None:
            input_["agreement_type"] = agreement_type
        if catalog is not None:
            input_["catalog"] = catalog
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

    async def iter_list_agreement_cancellation_requests(
        self,
        *,
        party_type: "capo_marketplace_agreement.types.party_type.PartyType",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        agreement_id: Optional[
            "capo_marketplace_agreement.types.agreement_id.AgreementId"
        ] = None,
        status: Optional[
            "capo_marketplace_agreement.types.agreement_cancellation_request_status.AgreementCancellationRequestStatus"
        ] = None,
        agreement_type: Optional[
            "capo_marketplace_agreement.types.agreement_type.AgreementType"
        ] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.agreement_cancellation_request_summary.AgreementCancellationRequestSummary]":
        _token = next_token
        while True:
            _response = await self.list_agreement_cancellation_requests(
                config_overrides=config_overrides,
                party_type=party_type,
                agreement_id=agreement_id,
                status=status,
                agreement_type=agreement_type,
                catalog=catalog,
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

    async def list_agreement_charges(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        agreement_id: Optional[
            "capo_marketplace_agreement.types.resource_id.ResourceId"
        ] = None,
        agreement_type: Optional[
            "capo_marketplace_agreement.types.agreement_type.AgreementType"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.list_agreement_charges_output.ListAgreementChargesOutput":
        """<p>Allows acceptors to view charges and purchase orders that are associated with an agreement. The response includes details about all charges regardless of whether a purchase order is linked to each charge.</p>

        Args:
            catalog (str, optional): <p>The catalog in which the charges were created.</p>
            agreement_id (str, optional): <p>The unique identifier of the agreement.</p>
            agreement_type (str, optional): <p>Filter to retrieve charges of a specific agreement type (for example, <code>PurchaseAgreement</code>).</p>
            max_results (int, optional): <p>The maximum number of charges to return in the response.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.list_agreement_charges_input.ListAgreementChargesInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.list_agreement_charges_output.ListAgreementChargesOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_charges

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_charges.async_list_agreement_charges(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_charges

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_charges.async_list_agreement_charges(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgreementCharges")
        )
        input_: capo_marketplace_agreement.types.list_agreement_charges_input.ListAgreementChargesInput = {}
        if catalog is not None:
            input_["catalog"] = catalog
        if agreement_id is not None:
            input_["agreement_id"] = agreement_id
        if agreement_type is not None:
            input_["agreement_type"] = agreement_type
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

    async def iter_list_agreement_charges(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        agreement_id: Optional[
            "capo_marketplace_agreement.types.resource_id.ResourceId"
        ] = None,
        agreement_type: Optional[
            "capo_marketplace_agreement.types.agreement_type.AgreementType"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.charge.Charge]":
        _token = next_token
        while True:
            _response = await self.list_agreement_charges(
                config_overrides=config_overrides,
                catalog=catalog,
                agreement_id=agreement_id,
                agreement_type=agreement_type,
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

    async def list_agreement_invoice_line_items(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        group_by: "capo_marketplace_agreement.types.line_item_group_by.LineItemGroupBy",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        invoice_id: Optional[
            "capo_marketplace_agreement.types.resource_id.ResourceId"
        ] = None,
        invoice_type: Optional[
            "capo_marketplace_agreement.types.invoice_type.InvoiceType"
        ] = None,
        invoice_billing_period: Optional[
            "capo_marketplace_agreement.types.invoice_billing_period.InvoiceBillingPeriod"
        ] = None,
        before_issued_time: Optional[
            "capo_marketplace_agreement.types.timestamp.Timestamp"
        ] = None,
        after_issued_time: Optional[
            "capo_marketplace_agreement.types.timestamp.Timestamp"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.list_agreement_invoice_line_items_output.ListAgreementInvoiceLineItemsOutput":
        """<p>Allows sellers (proposers) to retrieve aggregated billing data from AWS Marketplace agreements using flexible grouping. Supports invoice-level aggregation with filtering by billing period, invoice type, and issued date.</p> <note> <p>The <code>groupBy</code> parameter is required and supports only <code>INVOICE_ID</code> as a value. The <code>agreementId</code> parameter is required.</p> </note>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement.</p>
            group_by (capo_marketplace_agreement.types.line_item_group_by.LineItemGroupBy): <p>Specifies a grouping strategy for line items. Currently supports <code>INVOICE_ID</code>.</p>
            invoice_id (str, optional): <p>An optional filter to retrieve invoice information for a specific invoice.</p>
            invoice_type (capo_marketplace_agreement.types.invoice_type.InvoiceType, optional): <p>An optional filter for the type of invoice. Valid values are <code>INVOICE</code> and <code>CREDIT_MEMO</code>.</p>
            invoice_billing_period (capo_marketplace_agreement.types.invoice_billing_period.InvoiceBillingPeriod, optional): <p>An optional filter for the billing period associated with the invoice.</p>
            before_issued_time (datetime.datetime, optional): <p>An optional filter for invoices issued before the specified timestamp.</p>
            after_issued_time (datetime.datetime, optional): <p>An optional filter for invoices issued after the specified timestamp.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List agreement invoice line items

            >>> await client.list_agreement_invoice_line_items(agreement_id='agmt-EXAMPLESvIzsqYMyQwI3', group_by='INVOICE_ID')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.list_agreement_invoice_line_items_input.ListAgreementInvoiceLineItemsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.list_agreement_invoice_line_items_output.ListAgreementInvoiceLineItemsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_invoice_line_items

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_invoice_line_items.async_list_agreement_invoice_line_items(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_invoice_line_items

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_invoice_line_items.async_list_agreement_invoice_line_items(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgreementInvoiceLineItems")
        )
        input_: capo_marketplace_agreement.types.list_agreement_invoice_line_items_input.ListAgreementInvoiceLineItemsInput = {
            "agreement_id": agreement_id,
            "group_by": group_by,
        }
        if invoice_id is not None:
            input_["invoice_id"] = invoice_id
        if invoice_type is not None:
            input_["invoice_type"] = invoice_type
        if invoice_billing_period is not None:
            input_["invoice_billing_period"] = invoice_billing_period
        if before_issued_time is not None:
            input_["before_issued_time"] = before_issued_time
        if after_issued_time is not None:
            input_["after_issued_time"] = after_issued_time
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

    async def iter_list_agreement_invoice_line_items(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId",
        group_by: "capo_marketplace_agreement.types.line_item_group_by.LineItemGroupBy",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        invoice_id: Optional[
            "capo_marketplace_agreement.types.resource_id.ResourceId"
        ] = None,
        invoice_type: Optional[
            "capo_marketplace_agreement.types.invoice_type.InvoiceType"
        ] = None,
        invoice_billing_period: Optional[
            "capo_marketplace_agreement.types.invoice_billing_period.InvoiceBillingPeriod"
        ] = None,
        before_issued_time: Optional[
            "capo_marketplace_agreement.types.timestamp.Timestamp"
        ] = None,
        after_issued_time: Optional[
            "capo_marketplace_agreement.types.timestamp.Timestamp"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.agreement_invoice_line_item_group_summary.AgreementInvoiceLineItemGroupSummary]":
        _token = next_token
        while True:
            _response = await self.list_agreement_invoice_line_items(
                config_overrides=config_overrides,
                agreement_id=agreement_id,
                group_by=group_by,
                invoice_id=invoice_id,
                invoice_type=invoice_type,
                invoice_billing_period=invoice_billing_period,
                before_issued_time=before_issued_time,
                after_issued_time=after_issued_time,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(
                _response, ("agreement_invoice_line_item_group_summaries",)
            )
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_agreement_payment_requests(
        self,
        *,
        party_type: "capo_marketplace_agreement.types.party_type.PartyType",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        agreement_type: Optional[
            "capo_marketplace_agreement.types.agreement_type.AgreementType"
        ] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        agreement_id: Optional[
            "capo_marketplace_agreement.types.agreement_id.AgreementId"
        ] = None,
        status: Optional[
            "capo_marketplace_agreement.types.payment_request_status.PaymentRequestStatus"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.list_agreement_payment_requests_output.ListAgreementPaymentRequestsOutput":
        """<p>Lists payment requests available to you as a seller or buyer. Both sellers (proposers) and buyers (acceptors) can use this operation to find payment requests by specifying their party type and applying optional parameters.</p> <note> <p> <code>PartyType</code> is a required parameter. A <code>ValidationException</code> is returned if <code>PartyType</code> is not provided. Pagination is supported through <code>maxResults</code> (1-50, default 50) and <code>nextToken</code> parameters.</p> </note>

        Args:
            party_type (str): <p>The party type for the payment requests. Required parameter. Use <code>Proposer</code> to list payment requests where you are the seller, or <code>Acceptor</code> to list payment requests where you are the buyer.</p>
            agreement_type (str, optional): <p>An optional parameter to list payment requests by agreement type (e.g., <code>PurchaseAgreement</code>).</p>
            catalog (str, optional): <p>An optional parameter to list payment requests by catalog (e.g., <code>AWSMarketplace</code>).</p>
            agreement_id (str, optional): <p>An optional parameter to list payment requests for a specific agreement.</p>
            status (capo_marketplace_agreement.types.payment_request_status.PaymentRequestStatus, optional): <p>An optional parameter to list payment requests by status. Valid values include <code>VALIDATING</code>, <code>VALIDATION_FAILED</code>, <code>PENDING_APPROVAL</code>, <code>APPROVED</code>, <code>REJECTED</code>, and <code>CANCELLED</code>.</p>
            max_results (int, optional): <p>The maximum number of payment requests to return in a single response (1-50). Default is 50.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.list_agreement_payment_requests_input.ListAgreementPaymentRequestsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.list_agreement_payment_requests_output.ListAgreementPaymentRequestsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_payment_requests

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_payment_requests.async_list_agreement_payment_requests(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_payment_requests

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_payment_requests.async_list_agreement_payment_requests(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgreementPaymentRequests")
        )
        input_: capo_marketplace_agreement.types.list_agreement_payment_requests_input.ListAgreementPaymentRequestsInput = {
            "party_type": party_type
        }
        if agreement_type is not None:
            input_["agreement_type"] = agreement_type
        if catalog is not None:
            input_["catalog"] = catalog
        if agreement_id is not None:
            input_["agreement_id"] = agreement_id
        if status is not None:
            input_["status"] = status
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

    async def iter_list_agreement_payment_requests(
        self,
        *,
        party_type: "capo_marketplace_agreement.types.party_type.PartyType",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        agreement_type: Optional[
            "capo_marketplace_agreement.types.agreement_type.AgreementType"
        ] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        agreement_id: Optional[
            "capo_marketplace_agreement.types.agreement_id.AgreementId"
        ] = None,
        status: Optional[
            "capo_marketplace_agreement.types.payment_request_status.PaymentRequestStatus"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.payment_request_summary.PaymentRequestSummary]":
        _token = next_token
        while True:
            _response = await self.list_agreement_payment_requests(
                config_overrides=config_overrides,
                party_type=party_type,
                agreement_type=agreement_type,
                catalog=catalog,
                agreement_id=agreement_id,
                status=status,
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

    async def list_agreement_requests(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        status: Optional[
            "capo_marketplace_agreement.types.agreement_request_status.AgreementRequestStatus"
        ] = None,
        resource_id: Optional[
            "capo_marketplace_agreement.types.resource_id.ResourceId"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.list_agreement_requests_output.ListAgreementRequestsOutput":
        """<p>Lists agreement requests available to you as a buyer (acceptor). You can filter the results by <code>catalog</code>, <code>status</code>, and <code>resourceId</code>.</p>

        Args:
            catalog (str, optional): <p>An optional parameter to list agreement requests by catalog (for example, <code>AWSMarketplace</code>).</p>
            status (capo_marketplace_agreement.types.agreement_request_status.AgreementRequestStatus, optional): <p>An optional parameter to list agreement requests by status. Valid values include <code>DRAFT</code>, <code>PENDING_APPROVAL</code>, <code>APPROVED</code>, <code>ACCEPTED</code>, <code>REJECTED</code>, and <code>CANCELLED</code>. If you don't specify a status, agreement requests of all statuses are returned.</p>
            resource_id (str, optional): <p>An optional parameter to list agreement requests for a specific resource, such as a product.</p>
            max_results (int, optional): <p>The maximum number of agreement requests to return in a single response (1-50). Default is 20.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List agreement requests

            >>> await client.list_agreement_requests(status='PENDING_APPROVAL', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.list_agreement_requests_input.ListAgreementRequestsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.list_agreement_requests_output.ListAgreementRequestsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_requests

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_agreement_requests.async_list_agreement_requests(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_requests

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_agreement_requests.async_list_agreement_requests(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgreementRequests")
        )
        input_: capo_marketplace_agreement.types.list_agreement_requests_input.ListAgreementRequestsInput = {}
        if catalog is not None:
            input_["catalog"] = catalog
        if status is not None:
            input_["status"] = status
        if resource_id is not None:
            input_["resource_id"] = resource_id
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

    async def iter_list_agreement_requests(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        status: Optional[
            "capo_marketplace_agreement.types.agreement_request_status.AgreementRequestStatus"
        ] = None,
        resource_id: Optional[
            "capo_marketplace_agreement.types.resource_id.ResourceId"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.agreement_request_summary.AgreementRequestSummary]":
        _token = next_token
        while True:
            _response = await self.list_agreement_requests(
                config_overrides=config_overrides,
                catalog=catalog,
                status=status,
                resource_id=resource_id,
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

    async def list_billing_adjustment_requests(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        agreement_id: Optional[
            "capo_marketplace_agreement.types.agreement_id.AgreementId"
        ] = None,
        status: Optional[
            "capo_marketplace_agreement.types.billing_adjustment_status.BillingAdjustmentStatus"
        ] = None,
        created_after: Optional[
            "capo_marketplace_agreement.types.timestamp.Timestamp"
        ] = None,
        created_before: Optional[
            "capo_marketplace_agreement.types.timestamp.Timestamp"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        agreement_type: Optional[
            "capo_marketplace_agreement.types.agreement_type.AgreementType"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.list_billing_adjustment_requests_output.ListBillingAdjustmentRequestsOutput":
        """<p>Lists billing adjustment requests for a specific agreement. Sellers (proposers) can use this operation to view all billing adjustment requests associated with an agreement.</p>

        Args:
            agreement_id (str, optional): <p>The unique identifier of the agreement to list billing adjustment requests for.</p>
            status (capo_marketplace_agreement.types.billing_adjustment_status.BillingAdjustmentStatus, optional): <p>An optional filter to return billing adjustment requests with the specified status.</p>
            created_after (datetime.datetime, optional): <p>An optional filter to return billing adjustment requests created after the specified timestamp.</p>
            created_before (datetime.datetime, optional): <p>An optional filter to return billing adjustment requests created before the specified timestamp.</p>
            max_results (int, optional): <p>The maximum number of billing adjustment requests to return in the response.</p>
            catalog (str, optional): <p>An optional filter to return billing adjustment requests by catalog (e.g., <code>AWSMarketplace</code>).</p>
            agreement_type (str, optional): <p>An optional filter to return billing adjustment requests by agreement type (e.g., <code>PurchaseAgreement</code>).</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List billing adjustment requests

            >>> await client.list_billing_adjustment_requests(agreement_id='agmt-SvIzsqYMyQwI3GWgJAe17URx')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.list_billing_adjustment_requests_input.ListBillingAdjustmentRequestsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.list_billing_adjustment_requests_output.ListBillingAdjustmentRequestsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_billing_adjustment_requests

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.list_billing_adjustment_requests.async_list_billing_adjustment_requests(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_billing_adjustment_requests

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.list_billing_adjustment_requests.async_list_billing_adjustment_requests(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBillingAdjustmentRequests")
        )
        input_: capo_marketplace_agreement.types.list_billing_adjustment_requests_input.ListBillingAdjustmentRequestsInput = {}
        if agreement_id is not None:
            input_["agreement_id"] = agreement_id
        if status is not None:
            input_["status"] = status
        if created_after is not None:
            input_["created_after"] = created_after
        if created_before is not None:
            input_["created_before"] = created_before
        if max_results is not None:
            input_["max_results"] = max_results
        if catalog is not None:
            input_["catalog"] = catalog
        if agreement_type is not None:
            input_["agreement_type"] = agreement_type
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_billing_adjustment_requests(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        agreement_id: Optional[
            "capo_marketplace_agreement.types.agreement_id.AgreementId"
        ] = None,
        status: Optional[
            "capo_marketplace_agreement.types.billing_adjustment_status.BillingAdjustmentStatus"
        ] = None,
        created_after: Optional[
            "capo_marketplace_agreement.types.timestamp.Timestamp"
        ] = None,
        created_before: Optional[
            "capo_marketplace_agreement.types.timestamp.Timestamp"
        ] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        agreement_type: Optional[
            "capo_marketplace_agreement.types.agreement_type.AgreementType"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.billing_adjustment_summary.BillingAdjustmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_billing_adjustment_requests(
                config_overrides=config_overrides,
                agreement_id=agreement_id,
                status=status,
                created_after=created_after,
                created_before=created_before,
                max_results=max_results,
                catalog=catalog,
                agreement_type=agreement_type,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def reject_agreement_approval(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        buyer_agreement_approval_rejection_input: Optional[
            "capo_marketplace_agreement.types.buyer_agreement_approval_rejection_input.BuyerAgreementApprovalRejectionInput"
        ] = None,
    ) -> "capo_marketplace_agreement.types.reject_agreement_approval_output.RejectAgreementApprovalOutput":
        """<p>Allows the management account or a delegated administrator of the buyer's AWS organization to reject an agreement approval that is in <code>PENDING_APPROVAL</code> status, as the organization administrator approver or on behalf of another approver. Once rejected, the agreement approval and its agreement request transition to <code>REJECTED</code> status. You must provide a reason for the rejection.</p>

        Args:
            buyer_agreement_approval_rejection_input (capo_marketplace_agreement.types.buyer_agreement_approval_rejection_input.BuyerAgreementApprovalRejectionInput, optional): <p>The rejection decision for an agreement approval that the buyer's organization requires.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Reject an agreement approval

            >>> await client.reject_agreement_approval(buyer_agreement_approval_rejection_input={'agreementApprovalId': 'apr-EXAMPLE9s0t1u2v3w4x', 'note': "Rejected. This purchase isn't in the approved budget."})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.reject_agreement_approval_input.RejectAgreementApprovalInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.reject_agreement_approval_output.RejectAgreementApprovalOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.reject_agreement_approval

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.reject_agreement_approval.async_reject_agreement_approval(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.reject_agreement_approval

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.reject_agreement_approval.async_reject_agreement_approval(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.reject_agreement_approval_input.RejectAgreementApprovalInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.reject_agreement_approval_input

            return capo_marketplace_agreement.types.reject_agreement_approval_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("RejectAgreementApproval", redact_input=_redact_input),
        )
        input_: capo_marketplace_agreement.types.reject_agreement_approval_input.RejectAgreementApprovalInput = {}
        if buyer_agreement_approval_rejection_input is not None:
            input_["buyer_agreement_approval_rejection_input"] = (
                buyer_agreement_approval_rejection_input
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reject_agreement_cancellation_request(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        agreement_cancellation_request_id: "capo_marketplace_agreement.types.agreement_cancellation_request_id.AgreementCancellationRequestId",
        rejection_reason: "capo_marketplace_agreement.types.agreement_cancellation_request_rejection_reason.AgreementCancellationRequestRejectionReason",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.reject_agreement_cancellation_request_output.RejectAgreementCancellationRequestOutput":
        """<p>Allows buyers (acceptors) to reject a cancellation request that is in <code>PENDING_APPROVAL</code> status. Once rejected, the cancellation request transitions to <code>REJECTED</code> status and the agreement remains active. Buyers must provide a reason for the rejection.</p> <note> <p>Only cancellation requests in <code>PENDING_APPROVAL</code> status can be rejected. A <code>ConflictException</code> is thrown if the cancellation request is in any other status.</p> </note>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement associated with the cancellation request.</p>
            agreement_cancellation_request_id (str): <p>The unique identifier of the cancellation request to reject.</p>
            rejection_reason (str): <p>The reason for rejecting the cancellation request (1-2000 characters). This message is visible to the seller.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.reject_agreement_cancellation_request_input.RejectAgreementCancellationRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.reject_agreement_cancellation_request_output.RejectAgreementCancellationRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.reject_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.reject_agreement_cancellation_request.async_reject_agreement_cancellation_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.reject_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.reject_agreement_cancellation_request.async_reject_agreement_cancellation_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.reject_agreement_cancellation_request_input.RejectAgreementCancellationRequestInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.reject_agreement_cancellation_request_input

            return capo_marketplace_agreement.types.reject_agreement_cancellation_request_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_marketplace_agreement.types.reject_agreement_cancellation_request_output.RejectAgreementCancellationRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.reject_agreement_cancellation_request_output

            return capo_marketplace_agreement.types.reject_agreement_cancellation_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "RejectAgreementCancellationRequest",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_marketplace_agreement.types.reject_agreement_cancellation_request_input.RejectAgreementCancellationRequestInput = {
            "agreement_id": agreement_id,
            "agreement_cancellation_request_id": agreement_cancellation_request_id,
            "rejection_reason": rejection_reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reject_agreement_payment_request(
        self,
        *,
        payment_request_id: "capo_marketplace_agreement.types.payment_request_id.PaymentRequestId",
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        rejection_reason: Optional[
            "capo_marketplace_agreement.types.payment_request_rejection_reason.PaymentRequestRejectionReason"
        ] = None,
    ) -> "capo_marketplace_agreement.types.reject_agreement_payment_request_output.RejectAgreementPaymentRequestOutput":
        """<p>Allows buyers (acceptors) to reject a payment request that is in <code>PENDING_APPROVAL</code> status. Once rejected, the payment request transitions to <code>REJECTED</code> status and cannot be accepted. Buyers can optionally provide a reason for the rejection.</p> <note> <p>Only payment requests in <code>PENDING_APPROVAL</code> status can be rejected. A <code>ConflictException</code> is thrown if the payment request is in any other status.</p> </note>

        Args:
            payment_request_id (str): <p>The unique identifier of the payment request to reject.</p>
            agreement_id (str): <p>The unique identifier of the agreement associated with the payment request.</p>
            rejection_reason (str, optional): <p>An optional reason for rejecting the payment request (1-250 characters). This message is visible to the seller.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.reject_agreement_payment_request_input.RejectAgreementPaymentRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.reject_agreement_payment_request_output.RejectAgreementPaymentRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.reject_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.reject_agreement_payment_request.async_reject_agreement_payment_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.reject_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.reject_agreement_payment_request.async_reject_agreement_payment_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_marketplace_agreement.types.reject_agreement_payment_request_output.RejectAgreementPaymentRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.reject_agreement_payment_request_output

            return capo_marketplace_agreement.types.reject_agreement_payment_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "RejectAgreementPaymentRequest", redact_output=_redact_output
            ),
        )
        input_: capo_marketplace_agreement.types.reject_agreement_payment_request_input.RejectAgreementPaymentRequestInput = {
            "payment_request_id": payment_request_id,
            "agreement_id": agreement_id,
        }
        if rejection_reason is not None:
            input_["rejection_reason"] = rejection_reason

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_agreements(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        filters: Optional[
            "capo_marketplace_agreement.types.filter_list.FilterList"
        ] = None,
        sort: Optional["capo_marketplace_agreement.types.sort.Sort"] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "capo_marketplace_agreement.types.search_agreements_output.SearchAgreementsOutput":
        """<p>Searches across all agreements that a proposer or an acceptor has in AWS Marketplace. The search returns a list of agreements with basic agreement information.</p>

        Args:
            catalog (str, optional): <p>The catalog in which the agreement was created.</p>
            filters (list[capo_marketplace_agreement.types.filter.Filter], optional): <p>The filter name and value pair used to return a specific list of results.</p> <p>The following filters are supported:</p> <ul> <li> <p> <code>ResourceIdentifier</code> – The unique identifier of the resource. This filter is supported for a <code>PurchaseAgreement</code>, not for a <code>PrincipalPurchaseAgreement</code>.</p> </li> <li> <p> <code>ResourceType</code> – Type of the resource, which is the product (<code>AmiProduct</code>, <code>ContainerProduct</code>, <code>SaaSProduct</code>, <code>ProfessionalServicesProduct</code>, or <code>MachineLearningProduct</code>). This filter is supported for a <code>PurchaseAgreement</code>, not for a <code>PrincipalPurchaseAgreement</code>.</p> </li> <li> <p> <code>PartyType</code> – The party type of the caller. Use <code>Proposer</code> or <code>Acceptor</code>.</p> </li> <li> <p> <code>AcceptorAccountId</code> – The AWS account ID of the party accepting the agreement terms.</p> </li> <li> <p> <code>OfferId</code> – The unique identifier of the offer in which the terms are registered in the agreement token.</p> </li> <li> <p> <code>Status</code> – The current status of the agreement. Values include <code>ACTIVE</code>, <code>CANCELLED</code>, <code>EXPIRED</code>, <code>RENEWED</code>, <code>REPLACED</code>, and <code>TERMINATED</code>.</p> </li> <li> <p> <code>BeforeEndTime</code> – A date used to filter agreements with a date before the <code>endTime</code> of an agreement.</p> </li> <li> <p> <code>AfterEndTime</code> – A date used to filter agreements with a date after the <code>endTime</code> of an agreement.</p> </li> <li> <p> <code>BeforeStartTime</code> – A date used to filter agreements with a date before the <code>startTime</code> of an agreement.</p> </li> <li> <p> <code>AfterStartTime</code> – A date used to filter agreements with a date after the <code>startTime</code> of an agreement.</p> </li> <li> <p> <code>BeforeLastUpdateTime</code> – A date used to filter agreements with a date before the <code>lastUpdateTime</code> of an agreement.</p> </li> <li> <p> <code>AfterLastUpdateTime</code> – A date used to filter agreements with a date after the <code>lastUpdateTime</code> of an agreement.</p> </li> <li> <p> <code>AgreementType</code> – The type of agreement. Supported values include <code>PurchaseAgreement</code> and <code>PrincipalPurchaseAgreement</code>.</p> </li> <li> <p> <code>OfferSetId</code> – A unique identifier for the offer set containing this offer. All agreements created from offers in this set include this identifier as context.</p> </li> <li> <p> <code>EndTimeBehaviorType</code> – What happens to the agreement when it reaches its end date. Values include <code>RENEW</code>, <code>REPLACE</code>, and <code>EXPIRE</code>.</p> </li> <li> <p> <code>EndTimeBehaviorReasonCode</code> – The reason why the agreement doesn't renew at its end date. Values include <code>PROPOSER_RENEW_OPTED_OUT</code>, <code>ACCEPTOR_RENEW_OPTED_OUT</code>, <code>NO_RENEWAL_TERM</code>, and <code>RENEWAL_LIMIT_EXHAUSTED</code>.</p> </li> <li> <p> <code>InitialAgreementId</code> – The unique identifier of the very first agreement in a chain of related agreements. Use this filter to return every agreement in the same chain.</p> </li> <li> <p> <code>LicenseArn</code> – The Amazon Resource Name (ARN) of the AWS License Manager license associated with an entitlement granted by the agreement.</p> </li> <li> <p> <code>IncludesContactOfType</code> – The type of contact information on file for the agreement. Supported value includes <code>ACCEPTOR</code>.</p> </li> </ul> <p>The <code>PartyType</code> filter is required. If you omit <code>AgreementType</code>, the search returns <code>PurchaseAgreement</code> agreements.</p> <p>When the <code>PartyType</code> is <code>Proposer</code>, you can use any combination of the preceding filters that the requested agreement type supports.</p> <p>The following filter combinations are supported when the <code>PartyType</code> is <code>Acceptor</code> and the <code>AgreementType</code> is <code>PurchaseAgreement</code>:</p> <ul> <li> <p> <code>AgreementType</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>Status</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>Status</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>ResourceIdentifier</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>ResourceIdentifier</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>ResourceIdentifier</code> + <code>Status</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>ResourceIdentifier</code> + <code>Status</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>ResourceType</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>ResourceType</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>OfferId</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>OfferId</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>OfferId</code> + <code>Status</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>OfferId</code> + <code>Status</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>OfferSetId</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>OfferSetId</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>OfferSetId</code> + <code>Status</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>OfferSetId</code> + <code>Status</code> + <code>EndTime</code> </p> </li> </ul> <p>The following filter combinations are supported when the <code>PartyType</code> is <code>Acceptor</code> and the <code>AgreementType</code> is <code>PrincipalPurchaseAgreement</code>:</p> <ul> <li> <p> <code>AgreementType</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>Status</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>EndTime</code> </p> </li> <li> <p> <code>AgreementType</code> + <code>Status</code> + <code>EndTime</code> </p> </li> </ul> <note> <p>To filter by <code>EndTime</code>, you can use <code>BeforeEndTime</code>, <code>AfterEndTime</code>, or both.</p> </note>
            sort (capo_marketplace_agreement.types.sort.Sort, optional): <p>An object that contains the <code>SortBy</code> and <code>SortOrder</code> attributes. For <code>SearchAgreements</code>, <code>SortBy</code> supports <code>EndTime</code> for both party types, and <code>StartTime</code> and <code>LastUpdateTime</code> only when <code>PartyType</code> is <code>Proposer</code>. The default <code>SortBy</code> value is <code>EndTime</code>.</p>
            max_results (int, optional): <p>The maximum number of agreements to return in the response.</p>
            next_token (str, optional): <p>A token to specify where to start pagination.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.search_agreements_input.SearchAgreementsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.search_agreements_output.SearchAgreementsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.search_agreements

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.search_agreements.async_search_agreements(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.search_agreements

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.search_agreements.async_search_agreements(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchAgreements")
        )
        input_: capo_marketplace_agreement.types.search_agreements_input.SearchAgreementsInput = {}
        if catalog is not None:
            input_["catalog"] = catalog
        if filters is not None:
            input_["filters"] = filters
        if sort is not None:
            input_["sort"] = sort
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

    async def iter_search_agreements(
        self,
        *,
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        catalog: Optional["capo_marketplace_agreement.types.catalog.Catalog"] = None,
        filters: Optional[
            "capo_marketplace_agreement.types.filter_list.FilterList"
        ] = None,
        sort: Optional["capo_marketplace_agreement.types.sort.Sort"] = None,
        max_results: Optional[
            "capo_marketplace_agreement.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_marketplace_agreement.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_marketplace_agreement.types.agreement_view_summary.AgreementViewSummary]":
        _token = next_token
        while True:
            _response = await self.search_agreements(
                config_overrides=config_overrides,
                catalog=catalog,
                filters=filters,
                sort=sort,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agreement_view_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def send_agreement_cancellation_request(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        reason_code: "capo_marketplace_agreement.types.agreement_cancellation_request_reason_code.AgreementCancellationRequestReasonCode",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        client_token: Optional[
            "capo_marketplace_agreement.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_marketplace_agreement.types.agreement_cancellation_request_description.AgreementCancellationRequestDescription"
        ] = None,
    ) -> "capo_marketplace_agreement.types.send_agreement_cancellation_request_output.SendAgreementCancellationRequestOutput":
        """<p>Allows sellers (proposers) to submit a cancellation request for an active agreement. The cancellation request is created in <code>PENDING_APPROVAL</code> status, at which point the buyer can review it.</p>

        Args:
            agreement_id (str): <p>The unique identifier of the agreement for which the cancellation request is being submitted.</p>
            reason_code (capo_marketplace_agreement.types.agreement_cancellation_request_reason_code.AgreementCancellationRequestReasonCode): <p>The reason code for the cancellation request.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            description (str, optional): <p>An optional detailed description of the cancellation reason (1-2000 characters).</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Send a cancellation request

            >>> await client.send_agreement_cancellation_request(agreement_id='agmt-752jqvg74yo7k4h56cakk6396', reason_code='OTHER', description='Due to budget constraints, we are unable to continue with our current subscription', client_token='53nQSKWt6AjrsiZPhzQyZT')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.send_agreement_cancellation_request_input.SendAgreementCancellationRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.send_agreement_cancellation_request_output.SendAgreementCancellationRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.send_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.send_agreement_cancellation_request.async_send_agreement_cancellation_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.send_agreement_cancellation_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.send_agreement_cancellation_request.async_send_agreement_cancellation_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.send_agreement_cancellation_request_input.SendAgreementCancellationRequestInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.send_agreement_cancellation_request_input

            return capo_marketplace_agreement.types.send_agreement_cancellation_request_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_marketplace_agreement.types.send_agreement_cancellation_request_output.SendAgreementCancellationRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.send_agreement_cancellation_request_output

            return capo_marketplace_agreement.types.send_agreement_cancellation_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "SendAgreementCancellationRequest",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_marketplace_agreement.types.send_agreement_cancellation_request_input.SendAgreementCancellationRequestInput = {
            "agreement_id": agreement_id,
            "reason_code": reason_code,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def send_agreement_payment_request(
        self,
        *,
        agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId",
        term_id: "capo_marketplace_agreement.types.term_id.TermId",
        name: "capo_marketplace_agreement.types.payment_request_name.PaymentRequestName",
        charge_amount: "capo_marketplace_agreement.types.positive_amount_upto8_decimals.PositiveAmountUpto8Decimals",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        client_token: Optional[
            "capo_marketplace_agreement.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_marketplace_agreement.types.payment_request_description.PaymentRequestDescription"
        ] = None,
        invoice_description: Optional[
            "capo_marketplace_agreement.types.invoice_description.InvoiceDescription"
        ] = None,
    ) -> "capo_marketplace_agreement.types.send_agreement_payment_request_output.SendAgreementPaymentRequestOutput":
        """<p>Allows sellers (proposers) to submit a payment request to buyers (acceptors) for a specific charge amount for an agreement that includes a <code>VariablePaymentTerm</code>. The payment request is created in <code>PENDING_APPROVAL</code> status, at which point the buyer can accept or reject it.</p> <note> <p>The agreement must be active and have a <code>VariablePaymentTerm</code> to support payment requests. The <code>chargeAmount</code> must not exceed the remaining available balance under the <code>VariablePaymentTerm</code> <code>maxTotalChargeAmount</code>.</p> </note>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            agreement_id (str): <p>The unique identifier of the agreement for which the payment request is being submitted. Use <code>GetAgreementTerms</code> to retrieve agreement term details.</p>
            term_id (str): <p>The unique identifier of the <code>VariablePaymentTerm</code> for the agreement that the payment request is being sent for.</p>
            name (str): <p>A descriptive name for the payment request (5-64 characters).</p>
            charge_amount (str): <p>The amount requested to be charged to the buyer, positive decimal value in the currency of the accepted term.</p> <note> <p>A <code>ValidationException</code> is returned if the <code>chargeAmount</code> exceeds the available balance, if the agreement doesn't have an active <code>VariablePaymentTerm</code>, or if the <code>termId</code> is invalid.</p> </note>
            description (str, optional): <p>An optional detailed description of the payment request (1-2000 characters).</p>
            invoice_description (str, optional): <p>An optional description to include on the invoice generated for the payment request.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.send_agreement_payment_request_input.SendAgreementPaymentRequestInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.send_agreement_payment_request_output.SendAgreementPaymentRequestOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.send_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.send_agreement_payment_request.async_send_agreement_payment_request(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.send_agreement_payment_request

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.send_agreement_payment_request.async_send_agreement_payment_request(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.send_agreement_payment_request_input.SendAgreementPaymentRequestInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.send_agreement_payment_request_input

            return capo_marketplace_agreement.types.send_agreement_payment_request_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_marketplace_agreement.types.send_agreement_payment_request_output.SendAgreementPaymentRequestOutput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.send_agreement_payment_request_output

            return capo_marketplace_agreement.types.send_agreement_payment_request_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "SendAgreementPaymentRequest",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_marketplace_agreement.types.send_agreement_payment_request_input.SendAgreementPaymentRequestInput = {
            "agreement_id": agreement_id,
            "term_id": term_id,
            "name": name,
            "charge_amount": charge_amount,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if invoice_description is not None:
            input_["invoice_description"] = invoice_description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_agreement_approvals(
        self,
        *,
        agreement_request_id: "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId",
        plan_inputs: "capo_marketplace_agreement.types.agreement_approval_plan_inputs.AgreementApprovalPlanInputs",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
        purchase_orders: Optional[
            "capo_marketplace_agreement.types.agreement_approval_purchase_orders.AgreementApprovalPurchaseOrders"
        ] = None,
    ) -> "capo_marketplace_agreement.types.start_agreement_approvals_output.StartAgreementApprovalsOutput":
        """<p>Allows buyers (acceptors) to start the approvals that their organization requires for an agreement request. You start one agreement approval for each approval plan that you specify. Use <code>GetAgreementRequestApprovalPlans</code> to retrieve the approval plans of the agreement request. Once the agreement approvals start, the agreement request transitions to <code>PENDING_APPROVAL</code> status.</p>

        Args:
            agreement_request_id (str): <p>The unique identifier of the agreement request to start approvals for.</p>
            plan_inputs (list[capo_marketplace_agreement.types.agreement_approval_plan_input.AgreementApprovalPlanInput]): <p>The approval plans to start agreement approvals for.</p>
            purchase_orders (list[capo_marketplace_agreement.types.agreement_approval_purchase_order.AgreementApprovalPurchaseOrder], optional): <p>An optional list of purchase order references to associate with charges on the agreement request.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start agreement approvals

            >>> await client.start_agreement_approvals(agreement_request_id='ar-EXAMPLE4a539b123d4EXAMPLE78', plan_inputs=[{'buyerAgreementApprovalPlanInput': {'planReference': 'aplan-EXAMPLE7g8h9i0j1k2l', 'requesterNote': 'Annual subscription for the data platform team.'}}], purchase_orders=[{'chargeId': 'ch-EXAMPLE4b4296145c3EXAMPLE56', 'purchaseOrderReference': 'PO-123'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.start_agreement_approvals_input.StartAgreementApprovalsInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.start_agreement_approvals_output.StartAgreementApprovalsOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.start_agreement_approvals

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.start_agreement_approvals.async_start_agreement_approvals(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.start_agreement_approvals

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.start_agreement_approvals.async_start_agreement_approvals(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_marketplace_agreement.types.start_agreement_approvals_input.StartAgreementApprovalsInput",
        ) -> dict[str, Any]:
            import capo_marketplace_agreement.types.start_agreement_approvals_input

            return capo_marketplace_agreement.types.start_agreement_approvals_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("StartAgreementApprovals", redact_input=_redact_input),
        )
        input_: capo_marketplace_agreement.types.start_agreement_approvals_input.StartAgreementApprovalsInput = {
            "agreement_request_id": agreement_request_id,
            "plan_inputs": plan_inputs,
        }
        if purchase_orders is not None:
            input_["purchase_orders"] = purchase_orders

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_purchase_orders(
        self,
        *,
        purchase_orders: "capo_marketplace_agreement.types.purchase_orders.PurchaseOrders",
        config_overrides: Optional[AsyncMarketplaceAgreementClientConfig] = None,
    ) -> "capo_marketplace_agreement.types.update_purchase_orders_output.UpdatePurchaseOrdersOutput":
        """<p>Allows acceptors to associate purchase orders with agreement charges after an agreement is created.</p>

        Args:
            purchase_orders (list[capo_marketplace_agreement.types.purchase_order.PurchaseOrder]): <p>Contains information about purchase order associations.</p>

        Raises:
            capo_marketplace_agreement.errors.access_denied_exception.AccessDeniedException: <p>User does not have sufficient access to perform this action.</p>
            capo_marketplace_agreement.errors.conflict_exception.ConflictException: <p>Request was denied due to a resource conflict.</p>
            capo_marketplace_agreement.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_marketplace_agreement.errors.resource_not_found_exception.ResourceNotFoundException: <p>Request references a resource which does not exist.</p>
            capo_marketplace_agreement.errors.throttling_exception.ThrottlingException: <p>Request was denied due to request throttling.</p>
            capo_marketplace_agreement.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_marketplace_agreement.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_marketplace_agreement.types.update_purchase_orders_input.UpdatePurchaseOrdersInput]",
        ) -> AsyncOperationResponse[
            "capo_marketplace_agreement.types.update_purchase_orders_output.UpdatePurchaseOrdersOutput"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.update_purchase_orders

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.aws_json1_0.update_purchase_orders.async_update_purchase_orders(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.update_purchase_orders

                (
                    output,
                    http_response,
                ) = await capo_marketplace_agreement._operations.awsmp_commerce_service_v20200301.rpcv2_cbor.update_purchase_orders.async_update_purchase_orders(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePurchaseOrders")
        )
        input_: capo_marketplace_agreement.types.update_purchase_orders_input.UpdatePurchaseOrdersInput = {
            "purchase_orders": purchase_orders
        }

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
