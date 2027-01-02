from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

import capo_account._auth._signers
import capo_account._auth._sigv4
from capo_account._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_account.types.delete_mpa_configuration_request
    import capo_account.types.delete_mpa_configuration_response
    import capo_account.types.get_mpa_configuration_request
    import capo_account.types.get_mpa_configuration_response
    import capo_account.types.mpa_approval_team_arn
    import capo_account.types.protected_actions_version
    import capo_account.types.put_mpa_configuration_request
    import capo_account.types.put_mpa_configuration_response
    import capo_account.types.requester_comment
    from capo_account._services.account import AccountClient, AccountClientConfig
    from capo_account._services.async_account import (
        AsyncAccountClient,
        AsyncAccountClientConfig,
    )


class MpaConfigurationResource:
    def __init__(self, service: AccountClient) -> None:
        self._service = service

    def delete_mpa_configuration(
        self,
        *,
        config_overrides: Optional[AccountClientConfig] = None,
        client_token: Optional[str] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> "capo_account.types.delete_mpa_configuration_response.DeleteMpaConfigurationResponse":
        """<p>Removes multi-party approval from the calling management account. This operation starts an approval session for the currently associated team and returns an HTTP 202 response. Multi-party approval stays in effect for your account until the team approves the session.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and the same parameters, the operation returns the result of the original request without an error and doesn't start a new approval session. If you use the same client token with different parameters, the operation returns a <code>ConflictException</code>. Amazon Web Services SDKs generate a client token for you if you don't specify one.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters, that the approvers see with the approval request. Use it to explain why you're removing multi-party approval.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest]",
        ) -> OperationResponse[
            "capo_account.types.delete_mpa_configuration_response.DeleteMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.delete_mpa_configuration

            output, http_response = (
                capo_account._operations.account.delete_mpa_configuration.delete_mpa_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_account.types.delete_mpa_configuration_request

            return (
                capo_account.types.delete_mpa_configuration_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("DeleteMpaConfiguration", redact_input=_redact_input),
        )
        input_: capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest = {}
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_mpa_configuration(
        self, *, config_overrides: Optional[AccountClientConfig] = None
    ) -> (
        "capo_account.types.get_mpa_configuration_response.GetMpaConfigurationResponse"
    ):
        """<p>Returns the multi-party approval configuration of the calling account, which must be the management account of an organization. A call from any other account returns an <code>AccessDeniedException</code>.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_account.types.get_mpa_configuration_request.GetMpaConfigurationRequest]",
        ) -> OperationResponse[
            "capo_account.types.get_mpa_configuration_response.GetMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.get_mpa_configuration

            output, http_response = (
                capo_account._operations.account.get_mpa_configuration.get_mpa_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetMpaConfiguration")
        )
        input_: capo_account.types.get_mpa_configuration_request.GetMpaConfigurationRequest = {}

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_mpa_configuration(
        self,
        *,
        mpa_approval_team_arn: "capo_account.types.mpa_approval_team_arn.MpaApprovalTeamArn",
        protected_actions_version: "capo_account.types.protected_actions_version.ProtectedActionsVersion",
        config_overrides: Optional[AccountClientConfig] = None,
        client_token: Optional[str] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> (
        "capo_account.types.put_mpa_configuration_response.PutMpaConfigurationResponse"
    ):
        """<p>Enables multi-party approval for the calling management account, or changes its approval team. The operation starts the required approval sessions and returns an HTTP 202 response. The change takes effect only after every session is approved.</p> <p>To enable multi-party approval, the new team must approve. To change the team, both the new team and the currently associated team must approve.</p> <p>Each approval session lasts 24 hours. If a session is rejected or expires, the configuration doesn't change. The account can have only one pending configuration request at a time.</p> <p>When multi-party approval isn't yet enabled, the request must come from the root user of the management account.</p>

        Args:
            mpa_approval_team_arn (str): <p>The Amazon Resource Name (ARN) of the multi-party approval team to associate with the account. The team must be an <code>AWS::MPA::ApprovalTeam</code> in the calling account, must be active, and must not be pending deletion. It must be different from the team that is currently associated with the account.</p>
            protected_actions_version (str): <p>The version of protected actions to apply to the account. When you enable multi-party approval, including when you re-enable it after removing it, you must specify the newest version (<code>V1</code>). When you change an existing configuration, you can keep the current version or move to a newer version. You can't move to an older version.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and the same parameters, the operation returns the result of the original request without an error and doesn't start new approval sessions. If you use the same client token with different parameters, the operation returns a <code>ConflictException</code>. Amazon Web Services SDKs generate a client token for you if you don't specify one.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters, that the approvers see with the approval request. Use it to explain why you're making the change.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest]",
        ) -> OperationResponse[
            "capo_account.types.put_mpa_configuration_response.PutMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.put_mpa_configuration

            output, http_response = (
                capo_account._operations.account.put_mpa_configuration.put_mpa_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_account.types.put_mpa_configuration_request

            return capo_account.types.put_mpa_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutMpaConfiguration", redact_input=_redact_input),
        )
        input_: capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest = {
            "mpa_approval_team_arn": mpa_approval_team_arn,
            "protected_actions_version": protected_actions_version,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncMpaConfigurationResource:
    def __init__(self, service: AsyncAccountClient) -> None:
        self._service = service

    async def delete_mpa_configuration(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        client_token: Optional[str] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> "capo_account.types.delete_mpa_configuration_response.DeleteMpaConfigurationResponse":
        """<p>Removes multi-party approval from the calling management account. This operation starts an approval session for the currently associated team and returns an HTTP 202 response. Multi-party approval stays in effect for your account until the team approves the session.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and the same parameters, the operation returns the result of the original request without an error and doesn't start a new approval session. If you use the same client token with different parameters, the operation returns a <code>ConflictException</code>. Amazon Web Services SDKs generate a client token for you if you don't specify one.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters, that the approvers see with the approval request. Use it to explain why you're removing multi-party approval.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.delete_mpa_configuration_response.DeleteMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.delete_mpa_configuration

            (
                output,
                http_response,
            ) = await capo_account._operations.account.delete_mpa_configuration.async_delete_mpa_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_account.types.delete_mpa_configuration_request

            return (
                capo_account.types.delete_mpa_configuration_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("DeleteMpaConfiguration", redact_input=_redact_input),
        )
        input_: capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest = {}
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_mpa_configuration(
        self, *, config_overrides: Optional[AsyncAccountClientConfig] = None
    ) -> (
        "capo_account.types.get_mpa_configuration_response.GetMpaConfigurationResponse"
    ):
        """<p>Returns the multi-party approval configuration of the calling account, which must be the management account of an organization. A call from any other account returns an <code>AccessDeniedException</code>.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_mpa_configuration_request.GetMpaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_mpa_configuration_response.GetMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.get_mpa_configuration

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_mpa_configuration.async_get_mpa_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetMpaConfiguration")
        )
        input_: capo_account.types.get_mpa_configuration_request.GetMpaConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_mpa_configuration(
        self,
        *,
        mpa_approval_team_arn: "capo_account.types.mpa_approval_team_arn.MpaApprovalTeamArn",
        protected_actions_version: "capo_account.types.protected_actions_version.ProtectedActionsVersion",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        client_token: Optional[str] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> (
        "capo_account.types.put_mpa_configuration_response.PutMpaConfigurationResponse"
    ):
        """<p>Enables multi-party approval for the calling management account, or changes its approval team. The operation starts the required approval sessions and returns an HTTP 202 response. The change takes effect only after every session is approved.</p> <p>To enable multi-party approval, the new team must approve. To change the team, both the new team and the currently associated team must approve.</p> <p>Each approval session lasts 24 hours. If a session is rejected or expires, the configuration doesn't change. The account can have only one pending configuration request at a time.</p> <p>When multi-party approval isn't yet enabled, the request must come from the root user of the management account.</p>

        Args:
            mpa_approval_team_arn (str): <p>The Amazon Resource Name (ARN) of the multi-party approval team to associate with the account. The team must be an <code>AWS::MPA::ApprovalTeam</code> in the calling account, must be active, and must not be pending deletion. It must be different from the team that is currently associated with the account.</p>
            protected_actions_version (str): <p>The version of protected actions to apply to the account. When you enable multi-party approval, including when you re-enable it after removing it, you must specify the newest version (<code>V1</code>). When you change an existing configuration, you can keep the current version or move to a newer version. You can't move to an older version.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and the same parameters, the operation returns the result of the original request without an error and doesn't start new approval sessions. If you use the same client token with different parameters, the operation returns a <code>ConflictException</code>. Amazon Web Services SDKs generate a client token for you if you don't specify one.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters, that the approvers see with the approval request. Use it to explain why you're making the change.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.put_mpa_configuration_response.PutMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.put_mpa_configuration

            (
                output,
                http_response,
            ) = await capo_account._operations.account.put_mpa_configuration.async_put_mpa_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_account.types.put_mpa_configuration_request

            return capo_account.types.put_mpa_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutMpaConfiguration", redact_input=_redact_input),
        )
        input_: capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest = {
            "mpa_approval_team_arn": mpa_approval_team_arn,
            "protected_actions_version": protected_actions_version,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
