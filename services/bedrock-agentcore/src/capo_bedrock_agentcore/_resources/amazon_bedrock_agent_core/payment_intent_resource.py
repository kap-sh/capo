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
        *,
        payment_connector_id: "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId",
        checkout_details: "capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails",
        capture_strategy: "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy",
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.create_payment_intent_response.CreatePaymentIntentResponse":
        """<p>Amazon Bedrock AgentCore Payments (AgentCore Payments) lets you create and manage payment intents, which represent a buyer's intention to pay a merchant. <code>CreatePaymentIntent</code> creates a payment intent that records the checkout details, such as the line items, the total amount, and the return URL, and the payment connector that processes the payment.</p> <p>Before the payment can proceed, the buyer approves the payment intent through the URL that <code>CreateBuyerApprovalUrl</code> returns.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_connector_id (str): <p>The ID of the payment connector that processes this payment intent.</p>
            checkout_details (capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails): <p>The checkout details for this payment intent, including the line items and the total amount.</p>
            capture_strategy (capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy): <p>When the funds are captured. Valid values:</p> <ul> <li> <p> <code>INSTANT</code> - Captures the funds when the payment intent is authorized.</p> </li> <li> <p> <code>FUTURE</code> - Holds the funds when the payment intent is authorized, so that you can capture them later with <code>CapturePaymentIntent</code>.</p> </li> <li> <p> <code>SETUP</code> - Saves a payment method without charging it. The service starts a Stripe-hosted Checkout Session in setup mode. Later <code>CapturePaymentIntent</code> calls charge the saved payment method off-session, one or more times, until the charges reach the total amount. Use it with the <code>UPTO</code> amount mode. Supported for Stripe payment connectors only.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Gets a payment intent, including its checkout details, status, and captures.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to get.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Authorizes a payment intent with its payment connector. For the <code>FUTURE</code> capture strategy, the funds are held and the payment intent moves to <code>AUTHORIZED</code>. For the <code>INSTANT</code> capture strategy, the funds are captured and the payment intent moves to <code>CAPTURED</code>.</p> <p>For Stripe, this operation verifies the authorization that the buyer confirmed in the browser. For PayPal and Amazon Pay, this operation creates the authorization with the payment provider.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to authorize. The payment intent must be in the <code>INITIATED</code> status.</p>
            partner_callback_result (str, optional): <p>The result that the payment provider returns after the buyer completes the provider's checkout. The content depends on the payment provider:</p> <ul> <li> <p>Amazon Pay - Required. The Amazon Pay checkout session ID.</p> </li> <li> <p>PayPal - Not required.</p> </li> <li> <p>Stripe - Not required. The buyer confirms the payment in the browser.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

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

            return capo_bedrock_agentcore.types.authorize_payment_intent_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Cancels a payment intent that hasn't been captured. You can cancel a payment intent in the <code>CREATED</code>, <code>INITIATED</code>, or <code>AUTHORIZED</code> status. A payment intent that the payment provider has authorized has its authorization released (voided). The payment intent moves to <code>CANCELLED</code>.</p> <p>Supported for Stripe, PayPal, and Amazon Pay payment connectors. For the <code>SETUP</code> capture strategy, cancellation is supported for Stripe only.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to cancel.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Captures funds for a payment intent. For the <code>FUTURE</code> capture strategy, this operation captures funds that were held at authorization. For the <code>SETUP</code> capture strategy, it charges the saved payment method off-session. You don't call this operation for the <code>INSTANT</code> capture strategy, which captures the funds at authorization.</p> <p>The payment intent moves to <code>CAPTURED</code> when the full amount is captured, or to <code>PARTIALLY_CAPTURED</code> when part of it is. Supported for Stripe, PayPal, and Amazon Pay payment connectors. Amazon Pay supports one capture per authorization.</p> <p>If the payment provider accepts the capture but hasn't settled it yet, for example a PayPal capture with the status <code>PENDING</code>, the capture is returned with the status <code>CAPTURE_PENDING</code>. A pending capture isn't counted in the payment intent's <code>capturedAmount</code>, and the payment intent status doesn't change. Don't retry with a new <code>clientToken</code>, because the capture already exists with the payment provider. Later <code>CapturePaymentIntent</code> calls refresh pending captures, and <code>GetPaymentIntent</code> lists them.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to capture. The payment intent must be in the <code>AUTHORIZED</code> or <code>PARTIALLY_CAPTURED</code> status, or, for the <code>SETUP</code> capture strategy, in the <code>SAVED</code> status.</p>
            capture_amount (capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount, optional): <p>The amount to capture. If you omit it, the service captures the remaining authorized amount, or, for the <code>SETUP</code> capture strategy, charges the rest of the total amount.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier for this capture. The Amazon Web Services SDKs and the Amazon Web Services CLI generate one automatically.</p> <p>Because you can capture a payment intent more than once, the token is what distinguishes a retry from a new capture. To retry a capture, use the same <code>clientToken</code>: the original result is returned, and the payment provider doesn't charge the buyer again. A new <code>clientToken</code> always requests a new capture.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        *,
        parent_origin: "capo_bedrock_agentcore.types.buyer_approval_parent_origin.BuyerApprovalParentOrigin",
        config_overrides: Optional[BedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.create_buyer_approval_url_response.CreateBuyerApprovalUrlResponse":
        """<p>Creates a URL that the buyer opens to approve the current version of a payment intent. The URL is opaque, and it must first be opened before the time in <code>expiresAt</code>.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent whose current version the buyer approves.</p>
            parent_origin (str): <p>The exact origin of the web page that is permitted to embed the buyer approval widget.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. A retry with the same token returns the original URL.</p>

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

            return capo_bedrock_agentcore.types.create_buyer_approval_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Initiates a payment intent with its payment connector after the buyer approves it. This operation creates a payment session with the payment provider, and it succeeds only after buyer approval is confirmed for the current version of the payment intent. The payment connector is the one that you specified when you created the payment intent.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to initiate.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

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

            return capo_bedrock_agentcore.types.initiate_payment_intent_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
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
        *,
        payment_connector_id: "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId",
        checkout_details: "capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails",
        capture_strategy: "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy",
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.create_payment_intent_response.CreatePaymentIntentResponse":
        """<p>Amazon Bedrock AgentCore Payments (AgentCore Payments) lets you create and manage payment intents, which represent a buyer's intention to pay a merchant. <code>CreatePaymentIntent</code> creates a payment intent that records the checkout details, such as the line items, the total amount, and the return URL, and the payment connector that processes the payment.</p> <p>Before the payment can proceed, the buyer approves the payment intent through the URL that <code>CreateBuyerApprovalUrl</code> returns.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_connector_id (str): <p>The ID of the payment connector that processes this payment intent.</p>
            checkout_details (capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails): <p>The checkout details for this payment intent, including the line items and the total amount.</p>
            capture_strategy (capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy): <p>When the funds are captured. Valid values:</p> <ul> <li> <p> <code>INSTANT</code> - Captures the funds when the payment intent is authorized.</p> </li> <li> <p> <code>FUTURE</code> - Holds the funds when the payment intent is authorized, so that you can capture them later with <code>CapturePaymentIntent</code>.</p> </li> <li> <p> <code>SETUP</code> - Saves a payment method without charging it. The service starts a Stripe-hosted Checkout Session in setup mode. Later <code>CapturePaymentIntent</code> calls charge the saved payment method off-session, one or more times, until the charges reach the total amount. Use it with the <code>UPTO</code> amount mode. Supported for Stripe payment connectors only.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Gets a payment intent, including its checkout details, status, and captures.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to get.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Authorizes a payment intent with its payment connector. For the <code>FUTURE</code> capture strategy, the funds are held and the payment intent moves to <code>AUTHORIZED</code>. For the <code>INSTANT</code> capture strategy, the funds are captured and the payment intent moves to <code>CAPTURED</code>.</p> <p>For Stripe, this operation verifies the authorization that the buyer confirmed in the browser. For PayPal and Amazon Pay, this operation creates the authorization with the payment provider.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to authorize. The payment intent must be in the <code>INITIATED</code> status.</p>
            partner_callback_result (str, optional): <p>The result that the payment provider returns after the buyer completes the provider's checkout. The content depends on the payment provider:</p> <ul> <li> <p>Amazon Pay - Required. The Amazon Pay checkout session ID.</p> </li> <li> <p>PayPal - Not required.</p> </li> <li> <p>Stripe - Not required. The buyer confirms the payment in the browser.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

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

            return capo_bedrock_agentcore.types.authorize_payment_intent_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Cancels a payment intent that hasn't been captured. You can cancel a payment intent in the <code>CREATED</code>, <code>INITIATED</code>, or <code>AUTHORIZED</code> status. A payment intent that the payment provider has authorized has its authorization released (voided). The payment intent moves to <code>CANCELLED</code>.</p> <p>Supported for Stripe, PayPal, and Amazon Pay payment connectors. For the <code>SETUP</code> capture strategy, cancellation is supported for Stripe only.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to cancel.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Captures funds for a payment intent. For the <code>FUTURE</code> capture strategy, this operation captures funds that were held at authorization. For the <code>SETUP</code> capture strategy, it charges the saved payment method off-session. You don't call this operation for the <code>INSTANT</code> capture strategy, which captures the funds at authorization.</p> <p>The payment intent moves to <code>CAPTURED</code> when the full amount is captured, or to <code>PARTIALLY_CAPTURED</code> when part of it is. Supported for Stripe, PayPal, and Amazon Pay payment connectors. Amazon Pay supports one capture per authorization.</p> <p>If the payment provider accepts the capture but hasn't settled it yet, for example a PayPal capture with the status <code>PENDING</code>, the capture is returned with the status <code>CAPTURE_PENDING</code>. A pending capture isn't counted in the payment intent's <code>capturedAmount</code>, and the payment intent status doesn't change. Don't retry with a new <code>clientToken</code>, because the capture already exists with the payment provider. Later <code>CapturePaymentIntent</code> calls refresh pending captures, and <code>GetPaymentIntent</code> lists them.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to capture. The payment intent must be in the <code>AUTHORIZED</code> or <code>PARTIALLY_CAPTURED</code> status, or, for the <code>SETUP</code> capture strategy, in the <code>SAVED</code> status.</p>
            capture_amount (capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount, optional): <p>The amount to capture. If you omit it, the service captures the remaining authorized amount, or, for the <code>SETUP</code> capture strategy, charges the rest of the total amount.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier for this capture. The Amazon Web Services SDKs and the Amazon Web Services CLI generate one automatically.</p> <p>Because you can capture a payment intent more than once, the token is what distinguishes a retry from a new capture. To retry a capture, use the same <code>clientToken</code>: the original result is returned, and the payment provider doesn't charge the buyer again. A new <code>clientToken</code> always requests a new capture.</p>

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

        interceptors_, options_ = self._service._operation_options(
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
        *,
        parent_origin: "capo_bedrock_agentcore.types.buyer_approval_parent_origin.BuyerApprovalParentOrigin",
        config_overrides: Optional[AsyncBedrockAgentCoreClientConfig] = None,
        user_id: Optional["capo_bedrock_agentcore.types.user_id.UserId"] = None,
        agent_name: Optional[
            "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agentcore.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agentcore.types.create_buyer_approval_url_response.CreateBuyerApprovalUrlResponse":
        """<p>Creates a URL that the buyer opens to approve the current version of a payment intent. The URL is opaque, and it must first be opened before the time in <code>expiresAt</code>.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent whose current version the buyer approves.</p>
            parent_origin (str): <p>The exact origin of the web page that is permitted to embed the buyer approval widget.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. A retry with the same token returns the original URL.</p>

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

            return capo_bedrock_agentcore.types.create_buyer_approval_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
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
        """<p>Initiates a payment intent with its payment connector after the buyer approves it. This operation creates a payment session with the payment provider, and it succeeds only after buyer approval is confirmed for the current version of the payment intent. The payment connector is the one that you specified when you created the payment intent.</p>

        Args:
            user_id (str, optional): <p>The user ID associated with this payment intent.</p>
            agent_name (str, optional): <p>The agent name associated with this request, used for observability.</p>
            payment_manager_arn (str): <p>The ARN of the payment manager that owns this payment intent.</p>
            payment_intent_id (str): <p>The ID of the payment intent to initiate.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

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

            return capo_bedrock_agentcore.types.initiate_payment_intent_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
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
