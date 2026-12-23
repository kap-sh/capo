from __future__ import annotations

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
    import capo_account.types.accept_primary_email_update_request
    import capo_account.types.accept_primary_email_update_response
    import capo_account.types.account_id
    import capo_account.types.get_primary_email_request
    import capo_account.types.get_primary_email_response
    import capo_account.types.get_primary_email_update_status_request
    import capo_account.types.get_primary_email_update_status_response
    import capo_account.types.otp
    import capo_account.types.primary_email_address
    import capo_account.types.requester_comment
    import capo_account.types.start_primary_email_update_request
    import capo_account.types.start_primary_email_update_response
    from capo_account._services.account import AccountClient, AccountClientConfig
    from capo_account._services.async_account import (
        AsyncAccountClient,
        AsyncAccountClientConfig,
    )


class PrimaryEmailResource:
    def __init__(self, service: AccountClient) -> None:
        self._service = service

    def accept_primary_email_update(
        self,
        primary_email: "capo_account.types.primary_email_address.PrimaryEmailAddress",
        otp: "capo_account.types.otp.Otp",
        *,
        config_overrides: Optional[AccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> "capo_account.types.accept_primary_email_update_response.AcceptPrimaryEmailUpdateResponse":
        """<p>Accepts the request that originated from <a>StartPrimaryEmailUpdate</a> to update the primary email address (also known as the root user email address) for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation applies to the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>
            primary_email (str): <p>The new primary email address for use with the specified account. This must match the <code>PrimaryEmail</code> from the <code>StartPrimaryEmailUpdate</code> API call.</p>
            otp (str): <p>The OTP code sent to the <code>PrimaryEmail</code> specified on the <code>StartPrimaryEmailUpdate</code> API call.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters. When multi-party approval protects the account, accepting the update starts an approval session for the associated team, and the approvers see this comment with the approval request.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest]",
        ) -> OperationResponse[
            "capo_account.types.accept_primary_email_update_response.AcceptPrimaryEmailUpdateResponse"
        ]:
            import capo_account._operations.account.accept_primary_email_update

            output, http_response = (
                capo_account._operations.account.accept_primary_email_update.accept_primary_email_update(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest",
        ) -> dict[str, Any]:
            import capo_account.types.accept_primary_email_update_request

            return (
                capo_account.types.accept_primary_email_update_request.redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("AcceptPrimaryEmailUpdate", redact_input=_redact_input),
        )
        input_: capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest = {
            "primary_email": primary_email,
            "otp": otp,
        }
        if account_id is not None:
            input_["account_id"] = account_id
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_primary_email(
        self,
        *,
        config_overrides: Optional[AccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse":
        """<p>Retrieves the primary email address for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation returns the primary email address of the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_account.types.get_primary_email_request.GetPrimaryEmailRequest]",
        ) -> OperationResponse[
            "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse"
        ]:
            import capo_account._operations.account.get_primary_email

            output, http_response = (
                capo_account._operations.account.get_primary_email.get_primary_email(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse",
        ) -> dict[str, Any]:
            import capo_account.types.get_primary_email_response

            return capo_account.types.get_primary_email_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("GetPrimaryEmail", redact_output=_redact_output),
        )
        input_: capo_account.types.get_primary_email_request.GetPrimaryEmailRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_primary_email_update_status(
        self,
        *,
        config_overrides: Optional[AccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_primary_email_update_status_response.GetPrimaryEmailUpdateStatusResponse":
        """<p>Retrieves the status of the most recent primary email update for the specified account. For more information about updating the primary email address, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-root-user-email.html">Update the primary email address for your AWS account</a>.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation returns the status of the most recent primary email update request for the calling account.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_account.types.get_primary_email_update_status_request.GetPrimaryEmailUpdateStatusRequest]",
        ) -> OperationResponse[
            "capo_account.types.get_primary_email_update_status_response.GetPrimaryEmailUpdateStatusResponse"
        ]:
            import capo_account._operations.account.get_primary_email_update_status

            output, http_response = (
                capo_account._operations.account.get_primary_email_update_status.get_primary_email_update_status(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("GetPrimaryEmailUpdateStatus")
        )
        input_: capo_account.types.get_primary_email_update_status_request.GetPrimaryEmailUpdateStatusRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_primary_email_update(
        self,
        primary_email: "capo_account.types.primary_email_address.PrimaryEmailAddress",
        *,
        config_overrides: Optional[AccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.start_primary_email_update_response.StartPrimaryEmailUpdateResponse":
        """<p>Starts the process to update the primary email address for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation applies to the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>
            primary_email (str): <p>The new primary email address (also known as the root user email address) to use in the specified account.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest]",
        ) -> OperationResponse[
            "capo_account.types.start_primary_email_update_response.StartPrimaryEmailUpdateResponse"
        ]:
            import capo_account._operations.account.start_primary_email_update

            output, http_response = (
                capo_account._operations.account.start_primary_email_update.start_primary_email_update(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest",
        ) -> dict[str, Any]:
            import capo_account.types.start_primary_email_update_request

            return (
                capo_account.types.start_primary_email_update_request.redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("StartPrimaryEmailUpdate", redact_input=_redact_input),
        )
        input_: capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest = {
            "primary_email": primary_email
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncPrimaryEmailResource:
    def __init__(self, service: AsyncAccountClient) -> None:
        self._service = service

    async def accept_primary_email_update(
        self,
        primary_email: "capo_account.types.primary_email_address.PrimaryEmailAddress",
        otp: "capo_account.types.otp.Otp",
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> "capo_account.types.accept_primary_email_update_response.AcceptPrimaryEmailUpdateResponse":
        """<p>Accepts the request that originated from <a>StartPrimaryEmailUpdate</a> to update the primary email address (also known as the root user email address) for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation applies to the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>
            primary_email (str): <p>The new primary email address for use with the specified account. This must match the <code>PrimaryEmail</code> from the <code>StartPrimaryEmailUpdate</code> API call.</p>
            otp (str): <p>The OTP code sent to the <code>PrimaryEmail</code> specified on the <code>StartPrimaryEmailUpdate</code> API call.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters. When multi-party approval protects the account, accepting the update starts an approval session for the associated team, and the approvers see this comment with the approval request.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.accept_primary_email_update_response.AcceptPrimaryEmailUpdateResponse"
        ]:
            import capo_account._operations.account.accept_primary_email_update

            (
                output,
                http_response,
            ) = await capo_account._operations.account.accept_primary_email_update.async_accept_primary_email_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest",
        ) -> dict[str, Any]:
            import capo_account.types.accept_primary_email_update_request

            return (
                capo_account.types.accept_primary_email_update_request.redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("AcceptPrimaryEmailUpdate", redact_input=_redact_input),
        )
        input_: capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest = {
            "primary_email": primary_email,
            "otp": otp,
        }
        if account_id is not None:
            input_["account_id"] = account_id
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_primary_email(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse":
        """<p>Retrieves the primary email address for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation returns the primary email address of the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_primary_email_request.GetPrimaryEmailRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse"
        ]:
            import capo_account._operations.account.get_primary_email

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_primary_email.async_get_primary_email(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse",
        ) -> dict[str, Any]:
            import capo_account.types.get_primary_email_response

            return capo_account.types.get_primary_email_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("GetPrimaryEmail", redact_output=_redact_output),
        )
        input_: capo_account.types.get_primary_email_request.GetPrimaryEmailRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_primary_email_update_status(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_primary_email_update_status_response.GetPrimaryEmailUpdateStatusResponse":
        """<p>Retrieves the status of the most recent primary email update for the specified account. For more information about updating the primary email address, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-root-user-email.html">Update the primary email address for your AWS account</a>.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation returns the status of the most recent primary email update request for the calling account.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_primary_email_update_status_request.GetPrimaryEmailUpdateStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_primary_email_update_status_response.GetPrimaryEmailUpdateStatusResponse"
        ]:
            import capo_account._operations.account.get_primary_email_update_status

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_primary_email_update_status.async_get_primary_email_update_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("GetPrimaryEmailUpdateStatus")
        )
        input_: capo_account.types.get_primary_email_update_status_request.GetPrimaryEmailUpdateStatusRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_primary_email_update(
        self,
        primary_email: "capo_account.types.primary_email_address.PrimaryEmailAddress",
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.start_primary_email_update_response.StartPrimaryEmailUpdateResponse":
        """<p>Starts the process to update the primary email address for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation applies to the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>
            primary_email (str): <p>The new primary email address (also known as the root user email address) to use in the specified account.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.start_primary_email_update_response.StartPrimaryEmailUpdateResponse"
        ]:
            import capo_account._operations.account.start_primary_email_update

            (
                output,
                http_response,
            ) = await capo_account._operations.account.start_primary_email_update.async_start_primary_email_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest",
        ) -> dict[str, Any]:
            import capo_account.types.start_primary_email_update_request

            return (
                capo_account.types.start_primary_email_update_request.redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("StartPrimaryEmailUpdate", redact_input=_redact_input),
        )
        input_: capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest = {
            "primary_email": primary_email
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
