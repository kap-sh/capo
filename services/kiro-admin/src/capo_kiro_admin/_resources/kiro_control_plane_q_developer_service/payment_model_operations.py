from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from capo_kiro_admin._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_kiro_admin.types.get_payment_model_eligibility_request
    import capo_kiro_admin.types.get_payment_model_eligibility_response
    from capo_kiro_admin._services.async_kiro_admin import (
        AsyncKiroAdminClient,
        AsyncKiroAdminClientConfig,
    )
    from capo_kiro_admin._services.kiro_admin import (
        KiroAdminClient,
        KiroAdminClientConfig,
    )


class PaymentModelOperations:
    def __init__(self, service: KiroAdminClient) -> None:
        self._service = service

    def get_payment_model_eligibility(
        self, *, config_overrides: Optional[KiroAdminClientConfig] = None
    ) -> "capo_kiro_admin.types.get_payment_model_eligibility_response.GetPaymentModelEligibilityResponse":
        """Returns whether your account uses, or would use, a prepaid or postpaid credit pool. Also returns whether another account pays for your account (for example, a member account in consolidated billing), whether credit pooling is available for your account's seller of record, and whether your account can add individual Kiro subscriptions. The result always applies to the account that makes the request.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Check the payment model
            Checks which payment model your account can use for a credit pool.

            >>> client.get_payment_model_eligibility()
        """

        def _handler(
            req: "OperationRequest[capo_kiro_admin.types.get_payment_model_eligibility_request.GetPaymentModelEligibilityRequest]",
        ) -> OperationResponse[
            "capo_kiro_admin.types.get_payment_model_eligibility_response.GetPaymentModelEligibilityResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.get_payment_model_eligibility

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.get_payment_model_eligibility.get_payment_model_eligibility(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.get_payment_model_eligibility

                output, http_response = (
                    capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.get_payment_model_eligibility.get_payment_model_eligibility(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetPaymentModelEligibility")
        )
        input_: capo_kiro_admin.types.get_payment_model_eligibility_request.GetPaymentModelEligibilityRequest = {}

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncPaymentModelOperations:
    def __init__(self, service: AsyncKiroAdminClient) -> None:
        self._service = service

    async def get_payment_model_eligibility(
        self, *, config_overrides: Optional[AsyncKiroAdminClientConfig] = None
    ) -> "capo_kiro_admin.types.get_payment_model_eligibility_response.GetPaymentModelEligibilityResponse":
        """Returns whether your account uses, or would use, a prepaid or postpaid credit pool. Also returns whether another account pays for your account (for example, a member account in consolidated billing), whether credit pooling is available for your account's seller of record, and whether your account can add individual Kiro subscriptions. The result always applies to the account that makes the request.

        Raises:
            capo_kiro_admin.errors.throttling_exception.ThrottlingException: The request was denied because of request throttling.
            capo_kiro_admin.errors.access_denied_exception.AccessDeniedException: You don't have sufficient access to perform this action.
            capo_kiro_admin.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_kiro_admin.errors.validation_exception.ValidationException: The input fails to satisfy the constraints specified by the service.
            capo_kiro_admin.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Check the payment model
            Checks which payment model your account can use for a credit pool.

            >>> await client.get_payment_model_eligibility()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kiro_admin.types.get_payment_model_eligibility_request.GetPaymentModelEligibilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_kiro_admin.types.get_payment_model_eligibility_response.GetPaymentModelEligibilityResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.get_payment_model_eligibility

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.aws_json1_0.get_payment_model_eligibility.async_get_payment_model_eligibility(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.get_payment_model_eligibility

                (
                    output,
                    http_response,
                ) = await capo_kiro_admin._operations.kiro_control_plane_q_developer_service.rpcv2_cbor.get_payment_model_eligibility.async_get_payment_model_eligibility(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetPaymentModelEligibility")
        )
        input_: capo_kiro_admin.types.get_payment_model_eligibility_request.GetPaymentModelEligibilityRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
