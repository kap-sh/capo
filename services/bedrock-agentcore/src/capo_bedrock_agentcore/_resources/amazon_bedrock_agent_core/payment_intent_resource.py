from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

import capo_bedrock_agentcore._auth._signers
import capo_bedrock_agentcore._auth._sigv4
from capo_bedrock_agentcore._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.authorize_payment_intent_request
    import capo_bedrock_agentcore.types.authorize_payment_intent_response
    import capo_bedrock_agentcore.types.buyer_approval_parent_origin
    import capo_bedrock_agentcore.types.cancel_payment_intent_request
    import capo_bedrock_agentcore.types.cancel_payment_intent_response
    import capo_bedrock_agentcore.types.capture_payment_intent_request
    import capo_bedrock_agentcore.types.capture_payment_intent_response
    import capo_bedrock_agentcore.types.capture_strategy
    import capo_bedrock_agentcore.types.client_token
    import capo_bedrock_agentcore.types.create_buyer_approval_url_request
    import capo_bedrock_agentcore.types.create_buyer_approval_url_response
    import capo_bedrock_agentcore.types.create_payment_intent_request
    import capo_bedrock_agentcore.types.create_payment_intent_response
    import capo_bedrock_agentcore.types.get_payment_intent_request
    import capo_bedrock_agentcore.types.get_payment_intent_response
    import capo_bedrock_agentcore.types.initiate_payment_intent_request
    import capo_bedrock_agentcore.types.initiate_payment_intent_response
    import capo_bedrock_agentcore.types.partner_callback_result
    import capo_bedrock_agentcore.types.payment_agent_name
    import capo_bedrock_agentcore.types.payment_connector_id
    import capo_bedrock_agentcore.types.payment_intent_amount
    import capo_bedrock_agentcore.types.payment_intent_checkout_details
    import capo_bedrock_agentcore.types.payment_intent_id
    import capo_bedrock_agentcore.types.payment_manager_arn
    import capo_bedrock_agentcore.types.user_id
    from capo_bedrock_agentcore._services.async_bedrock_agent_core import (
        AsyncBedrockAgentCoreClient,
        AsyncBedrockAgentCoreClientConfig,
    )
    from capo_bedrock_agentcore._services.bedrock_agent_core import (
        BedrockAgentCoreClient,
        BedrockAgentCoreClientConfig,
    )


class PaymentIntentResource:
    def __init__(self, service: BedrockAgentCoreClient) -> None:
        self._service = service

    def create(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_connector_id: "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId",
        checkout_details: "capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails",
        capture_strategy: "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy",
        *,
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.create_payment_intent_response.CreatePaymentIntentResponse":
        """Create a new payment intent. A payment intent represents a customer's intention to make a payment. It captures the checkout details (line items, total amount, return URL) and serves as the entry point for the traditional payment flow before a specific connector is selected. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_connector_id: The connector used for this payment intent.
            checkout_details: The checkout details for this payment intent including line items and total amount.
            capture_strategy: The capture timing strategy (INSTANT | FUTURE).
            client_token: Idempotency token to ensure request uniqueness.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The exception that occurs when the request would cause a service quota to be exceeded. Review your service quotas and either reduce your request rate or request a quota increase.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock_agentcore.types.create_payment_intent_request.CreatePaymentIntentRequest]",
        ) -> OperationResponse[
            "capo_bedrock_agentcore.types.create_payment_intent_response.CreatePaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.create_payment_intent

            output, http_response = (
                capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.create_payment_intent.create_payment_intent(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("CreatePaymentIntent")
        )
        input_: capo_bedrock_agentcore.types.create_payment_intent_request.CreatePaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_connector_id": payment_connector_id,
            "checkout_details": checkout_details,
            "capture_strategy": capture_strategy,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def read(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.get_payment_intent_response.GetPaymentIntentResponse":
        """Get a payment intent by ID. Returns the full payment intent record from the database. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to retrieve.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock_agentcore.types.get_payment_intent_request.GetPaymentIntentRequest]",
        ) -> OperationResponse[
            "capo_bedrock_agentcore.types.get_payment_intent_response.GetPaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.get_payment_intent

            output, http_response = (
                capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.get_payment_intent.get_payment_intent(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("GetPaymentIntent")
        )
        input_: capo_bedrock_agentcore.types.get_payment_intent_request.GetPaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def authorize_payment_intent(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        partner_callback_result: Optional[
            "capo_bedrock_agentcore.types.partner_callback_result.PartnerCallbackResult"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.authorize_payment_intent_response.AuthorizePaymentIntentResponse":
        """Authorize a payment intent with its stored payment connector. Completes provider authorization and transitions the intent to AUTHORIZED (captureStrategy=FUTURE — funds held) or CAPTURED (captureStrategy=INSTANT — funds captured). For Stripe this is a server-side verify of the browser-confirmed authorization; for PayPal/Amazon Pay it is a mandatory server call that produces the authorization/charge-permission. The partnerCallbackResult varies by partner: - Stripe: not required (confirmed client-side) - PayPal: not required - Amazon Pay: amazonCheckoutSessionId (required) Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to authorize (must be in INITIATED status).
            partner_callback_result: Optional callback result returned by the payment partner after browser interaction. Stripe and PayPal do not require it in the current flow; Amazon Pay uses it.
            client_token: Idempotency token to ensure request uniqueness.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock_agentcore.types.authorize_payment_intent_request.AuthorizePaymentIntentRequest]",
        ) -> OperationResponse[
            "capo_bedrock_agentcore.types.authorize_payment_intent_response.AuthorizePaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.authorize_payment_intent

            output, http_response = (
                capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.authorize_payment_intent.authorize_payment_intent(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agentcore.types.authorize_payment_intent_request.AuthorizePaymentIntentRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agentcore.types.authorize_payment_intent_request

            return capo_bedrock_agentcore.types.authorize_payment_intent_request.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("AuthorizePaymentIntent", redact_input=_redact_input),
        )
        input_: capo_bedrock_agentcore.types.authorize_payment_intent_request.AuthorizePaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
        if partner_callback_result is not None:
            input_["partner_callback_result"] = partner_callback_result
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def cancel_payment_intent(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.cancel_payment_intent_response.CancelPaymentIntentResponse":
        """Cancel a payment intent. Cancels an intent that has not been captured: a pre-authorization intent is abandoned (CANCELLED), and an authorized (held) intent has its authorization released / voided. Terminal intents (CAPTURED, FAILED, already CANCELLED) cannot be cancelled. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to cancel.
            client_token: Idempotency token to ensure request uniqueness.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock_agentcore.types.cancel_payment_intent_request.CancelPaymentIntentRequest]",
        ) -> OperationResponse[
            "capo_bedrock_agentcore.types.cancel_payment_intent_response.CancelPaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.cancel_payment_intent

            output, http_response = (
                capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.cancel_payment_intent.cancel_payment_intent(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("CancelPaymentIntent")
        )
        input_: capo_bedrock_agentcore.types.cancel_payment_intent_request.CancelPaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def capture_payment_intent(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        capture_amount: Optional[
            "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.capture_payment_intent_response.CapturePaymentIntentResponse":
        """Capture previously-authorized funds for a payment intent (FUTURE capture strategy). Settles funds held at Authorize using the intent's partnerAuthorizationReference. Transitions the intent to CAPTURED (full/final) or PARTIALLY_CAPTURED. Not used for INSTANT intents (already captured at Authorize). Supported for Stripe and PayPal. If the provider accepts the capture but has not settled it yet (e.g. PayPal capture status PENDING), the capture is returned with status CAPTURE_PENDING, it is not counted in the intent's capturedAmount, and the intent status is unchanged. Do not retry with a new clientToken: the capture already exists at the provider. Any later CapturePaymentIntent call first refreshes pending captures, and GetPaymentIntent lists them. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to capture (must be in AUTHORIZED or PARTIALLY_CAPTURED status).
            capture_amount: The amount to capture. Omit to capture the remaining authorized amount.
            client_token: Idempotency token identifying this capture. AWS SDKs and the CLI generate one automatically. An intent can be captured more than once (partial captures), so the service cannot tell a retry from a new capture on its own: the token is what makes them distinguishable. Reuse the same clientToken when retrying the same capture (the original result is returned and the provider is not charged again); a new clientToken always requests a new capture.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock_agentcore.types.capture_payment_intent_request.CapturePaymentIntentRequest]",
        ) -> OperationResponse[
            "capo_bedrock_agentcore.types.capture_payment_intent_response.CapturePaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.capture_payment_intent

            output, http_response = (
                capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.capture_payment_intent.capture_payment_intent(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("CapturePaymentIntent")
        )
        input_: capo_bedrock_agentcore.types.capture_payment_intent_request.CapturePaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
        if capture_amount is not None:
            input_["capture_amount"] = capture_amount
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def create_buyer_approval_url(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        parent_origin: "capo_bedrock_agentcore.types.buyer_approval_parent_origin.BuyerApprovalParentOrigin",
        *,
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.create_buyer_approval_url_response.CreateBuyerApprovalUrlResponse":
        """Create an opaque URL for collecting buyer approval of the current PaymentIntent version. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent whose current version requires approval.
            parent_origin: The exact origin that is permitted to embed the Buyer Approval widget.
            client_token: Idempotency token used to replay the original created URL response.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock_agentcore.types.create_buyer_approval_url_request.CreateBuyerApprovalUrlRequest]",
        ) -> OperationResponse[
            "capo_bedrock_agentcore.types.create_buyer_approval_url_response.CreateBuyerApprovalUrlResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.create_buyer_approval_url

            output, http_response = (
                capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.create_buyer_approval_url.create_buyer_approval_url(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agentcore.types.create_buyer_approval_url_response.CreateBuyerApprovalUrlResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agentcore.types.create_buyer_approval_url_response

            return capo_bedrock_agentcore.types.create_buyer_approval_url_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("CreateBuyerApprovalUrl", redact_output=_redact_output),
        )
        input_: capo_bedrock_agentcore.types.create_buyer_approval_url_request.CreateBuyerApprovalUrlRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
            "parent_origin": parent_origin,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def initiate_payment_intent(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.initiate_payment_intent_response.InitiatePaymentIntentResponse":
        """Initiate the approved payment intent with its stored payment connector. Creates a partner-side payment session only after Buyer Approval is confirmed for the current PaymentIntent version. The connector is selected at CreatePaymentIntent and loaded by the service. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to initiate.
            client_token: Idempotency token to ensure request uniqueness.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock_agentcore.types.initiate_payment_intent_request.InitiatePaymentIntentRequest]",
        ) -> OperationResponse[
            "capo_bedrock_agentcore.types.initiate_payment_intent_response.InitiatePaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.initiate_payment_intent

            output, http_response = (
                capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.initiate_payment_intent.initiate_payment_intent(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agentcore.types.initiate_payment_intent_response.InitiatePaymentIntentResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agentcore.types.initiate_payment_intent_response

            return capo_bedrock_agentcore.types.initiate_payment_intent_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("InitiatePaymentIntent", redact_output=_redact_output),
        )
        input_: capo_bedrock_agentcore.types.initiate_payment_intent_request.InitiatePaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncPaymentIntentResource:
    def __init__(self, service: AsyncBedrockAgentCoreClient) -> None:
        self._service = service

    async def create(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_connector_id: "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId",
        checkout_details: "capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails",
        capture_strategy: "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy",
        *,
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.create_payment_intent_response.CreatePaymentIntentResponse":
        """Create a new payment intent. A payment intent represents a customer's intention to make a payment. It captures the checkout details (line items, total amount, return URL) and serves as the entry point for the traditional payment flow before a specific connector is selected. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_connector_id: The connector used for this payment intent.
            checkout_details: The checkout details for this payment intent including line items and total amount.
            capture_strategy: The capture timing strategy (INSTANT | FUTURE).
            client_token: Idempotency token to ensure request uniqueness.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The exception that occurs when the request would cause a service quota to be exceeded. Review your service quotas and either reduce your request rate or request a quota increase.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agentcore.types.create_payment_intent_request.CreatePaymentIntentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agentcore.types.create_payment_intent_response.CreatePaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.create_payment_intent

            (
                output,
                http_response,
            ) = await capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.create_payment_intent.async_create_payment_intent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("CreatePaymentIntent")
        )
        input_: capo_bedrock_agentcore.types.create_payment_intent_request.CreatePaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_connector_id": payment_connector_id,
            "checkout_details": checkout_details,
            "capture_strategy": capture_strategy,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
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

    async def read(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.get_payment_intent_response.GetPaymentIntentResponse":
        """Get a payment intent by ID. Returns the full payment intent record from the database. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to retrieve.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agentcore.types.get_payment_intent_request.GetPaymentIntentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agentcore.types.get_payment_intent_response.GetPaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.get_payment_intent

            (
                output,
                http_response,
            ) = await capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.get_payment_intent.async_get_payment_intent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("GetPaymentIntent")
        )
        input_: capo_bedrock_agentcore.types.get_payment_intent_request.GetPaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def authorize_payment_intent(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        partner_callback_result: Optional[
            "capo_bedrock_agentcore.types.partner_callback_result.PartnerCallbackResult"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.authorize_payment_intent_response.AuthorizePaymentIntentResponse":
        """Authorize a payment intent with its stored payment connector. Completes provider authorization and transitions the intent to AUTHORIZED (captureStrategy=FUTURE — funds held) or CAPTURED (captureStrategy=INSTANT — funds captured). For Stripe this is a server-side verify of the browser-confirmed authorization; for PayPal/Amazon Pay it is a mandatory server call that produces the authorization/charge-permission. The partnerCallbackResult varies by partner: - Stripe: not required (confirmed client-side) - PayPal: not required - Amazon Pay: amazonCheckoutSessionId (required) Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to authorize (must be in INITIATED status).
            partner_callback_result: Optional callback result returned by the payment partner after browser interaction. Stripe and PayPal do not require it in the current flow; Amazon Pay uses it.
            client_token: Idempotency token to ensure request uniqueness.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agentcore.types.authorize_payment_intent_request.AuthorizePaymentIntentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agentcore.types.authorize_payment_intent_response.AuthorizePaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.authorize_payment_intent

            (
                output,
                http_response,
            ) = await capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.authorize_payment_intent.async_authorize_payment_intent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agentcore.types.authorize_payment_intent_request.AuthorizePaymentIntentRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agentcore.types.authorize_payment_intent_request

            return capo_bedrock_agentcore.types.authorize_payment_intent_request.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("AuthorizePaymentIntent", redact_input=_redact_input),
        )
        input_: capo_bedrock_agentcore.types.authorize_payment_intent_request.AuthorizePaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
        if partner_callback_result is not None:
            input_["partner_callback_result"] = partner_callback_result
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

    async def cancel_payment_intent(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.cancel_payment_intent_response.CancelPaymentIntentResponse":
        """Cancel a payment intent. Cancels an intent that has not been captured: a pre-authorization intent is abandoned (CANCELLED), and an authorized (held) intent has its authorization released / voided. Terminal intents (CAPTURED, FAILED, already CANCELLED) cannot be cancelled. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to cancel.
            client_token: Idempotency token to ensure request uniqueness.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agentcore.types.cancel_payment_intent_request.CancelPaymentIntentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agentcore.types.cancel_payment_intent_response.CancelPaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.cancel_payment_intent

            (
                output,
                http_response,
            ) = await capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.cancel_payment_intent.async_cancel_payment_intent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("CancelPaymentIntent")
        )
        input_: capo_bedrock_agentcore.types.cancel_payment_intent_request.CancelPaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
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

    async def capture_payment_intent(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        capture_amount: Optional[
            "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.capture_payment_intent_response.CapturePaymentIntentResponse":
        """Capture previously-authorized funds for a payment intent (FUTURE capture strategy). Settles funds held at Authorize using the intent's partnerAuthorizationReference. Transitions the intent to CAPTURED (full/final) or PARTIALLY_CAPTURED. Not used for INSTANT intents (already captured at Authorize). Supported for Stripe and PayPal. If the provider accepts the capture but has not settled it yet (e.g. PayPal capture status PENDING), the capture is returned with status CAPTURE_PENDING, it is not counted in the intent's capturedAmount, and the intent status is unchanged. Do not retry with a new clientToken: the capture already exists at the provider. Any later CapturePaymentIntent call first refreshes pending captures, and GetPaymentIntent lists them. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to capture (must be in AUTHORIZED or PARTIALLY_CAPTURED status).
            capture_amount: The amount to capture. Omit to capture the remaining authorized amount.
            client_token: Idempotency token identifying this capture. AWS SDKs and the CLI generate one automatically. An intent can be captured more than once (partial captures), so the service cannot tell a retry from a new capture on its own: the token is what makes them distinguishable. Reuse the same clientToken when retrying the same capture (the original result is returned and the provider is not charged again); a new clientToken always requests a new capture.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agentcore.types.capture_payment_intent_request.CapturePaymentIntentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agentcore.types.capture_payment_intent_response.CapturePaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.capture_payment_intent

            (
                output,
                http_response,
            ) = await capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.capture_payment_intent.async_capture_payment_intent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("CapturePaymentIntent")
        )
        input_: capo_bedrock_agentcore.types.capture_payment_intent_request.CapturePaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
        if capture_amount is not None:
            input_["capture_amount"] = capture_amount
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

    async def create_buyer_approval_url(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        parent_origin: "capo_bedrock_agentcore.types.buyer_approval_parent_origin.BuyerApprovalParentOrigin",
        *,
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.create_buyer_approval_url_response.CreateBuyerApprovalUrlResponse":
        """Create an opaque URL for collecting buyer approval of the current PaymentIntent version. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent whose current version requires approval.
            parent_origin: The exact origin that is permitted to embed the Buyer Approval widget.
            client_token: Idempotency token used to replay the original created URL response.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agentcore.types.create_buyer_approval_url_request.CreateBuyerApprovalUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agentcore.types.create_buyer_approval_url_response.CreateBuyerApprovalUrlResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.create_buyer_approval_url

            (
                output,
                http_response,
            ) = await capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.create_buyer_approval_url.async_create_buyer_approval_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agentcore.types.create_buyer_approval_url_response.CreateBuyerApprovalUrlResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agentcore.types.create_buyer_approval_url_response

            return capo_bedrock_agentcore.types.create_buyer_approval_url_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("CreateBuyerApprovalUrl", redact_output=_redact_output),
        )
        input_: capo_bedrock_agentcore.types.create_buyer_approval_url_request.CreateBuyerApprovalUrlRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
            "parent_origin": parent_origin,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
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

    async def initiate_payment_intent(
        self,
        payment_manager_arn: "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn",
        payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId",
        *,
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.initiate_payment_intent_response.InitiatePaymentIntentResponse":
        """Initiate the approved payment intent with its stored payment connector. Creates a partner-side payment session only after Buyer Approval is confirmed for the current PaymentIntent version. The connector is selected at CreatePaymentIntent and loaded by the service. Authentication: IAM or OAuth

        Args:
            user_id: The user ID associated with this payment intent.
            agent_name: The agent name associated with this request, used for observability.
            payment_manager_arn: The ARN of the payment manager that owns this payment intent.
            payment_intent_id: The ID of the payment intent to initiate.
            client_token: Idempotency token to ensure request uniqueness.

        Raises:
            capo_bedrock_agentcore.errors.access_denied_exception.AccessDeniedException: <p>The exception that occurs when you do not have sufficient permissions to perform an action. Verify that your IAM policy includes the necessary permissions for the operation you are trying to perform.</p>
            capo_bedrock_agentcore.errors.conflict_exception.ConflictException: <p>The exception that occurs when the request conflicts with the current state of the resource. This can happen when trying to modify a resource that is currently being modified by another request, or when trying to create a resource that already exists.</p>
            capo_bedrock_agentcore.errors.internal_server_exception.InternalServerException: <p>The exception that occurs when the service encounters an unexpected internal error. This is a temporary condition that will resolve itself with retries. We recommend implementing exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.resource_not_found_exception.ResourceNotFoundException: <p>The exception that occurs when the specified resource does not exist. This can happen when using an invalid identifier or when trying to access a resource that has been deleted.</p>
            capo_bedrock_agentcore.errors.throttling_exception.ThrottlingException: <p>The exception that occurs when the request was denied due to request throttling. This happens when you exceed the allowed request rate for an operation. Reduce the frequency of requests or implement exponential backoff retry logic in your application.</p>
            capo_bedrock_agentcore.errors.validation_exception.ValidationException: <p>The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.</p>
            capo_bedrock_agentcore.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agentcore.types.initiate_payment_intent_request.InitiatePaymentIntentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agentcore.types.initiate_payment_intent_response.InitiatePaymentIntentResponse"
        ]:
            import capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.initiate_payment_intent

            (
                output,
                http_response,
            ) = await capo_bedrock_agentcore._operations.amazon_bedrock_agent_core.initiate_payment_intent.async_initiate_payment_intent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agentcore.types.initiate_payment_intent_response.InitiatePaymentIntentResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agentcore.types.initiate_payment_intent_response

            return capo_bedrock_agentcore.types.initiate_payment_intent_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("InitiatePaymentIntent", redact_output=_redact_output),
        )
        input_: capo_bedrock_agentcore.types.initiate_payment_intent_request.InitiatePaymentIntentRequest = {
            "payment_manager_arn": payment_manager_arn,
            "payment_intent_id": payment_intent_id,
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if agent_name is not None:
            input_["agent_name"] = agent_name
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
