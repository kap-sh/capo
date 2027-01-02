from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

import capo_bedrock._auth._signers
import capo_bedrock._auth._sigv4
from capo_bedrock._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_bedrock.types.get_trusted_access_program_account_enrollment_request
    import capo_bedrock.types.get_trusted_access_program_account_enrollment_response
    import capo_bedrock.types.get_trusted_access_program_organization_enrollment_request
    import capo_bedrock.types.get_trusted_access_program_organization_enrollment_response
    import capo_bedrock.types.get_trusted_access_program_project_enrollment_request
    import capo_bedrock.types.get_trusted_access_program_project_enrollment_response
    import capo_bedrock.types.get_trusted_access_program_request
    import capo_bedrock.types.get_trusted_access_program_response
    import capo_bedrock.types.list_trusted_access_programs_request
    import capo_bedrock.types.list_trusted_access_programs_response
    import capo_bedrock.types.max_results
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.project_identifier
    import capo_bedrock.types.put_trusted_access_program_account_enrollment_request
    import capo_bedrock.types.put_trusted_access_program_account_enrollment_response
    import capo_bedrock.types.put_trusted_access_program_organization_enrollment_request
    import capo_bedrock.types.put_trusted_access_program_organization_enrollment_response
    import capo_bedrock.types.put_trusted_access_program_project_enrollment_request
    import capo_bedrock.types.put_trusted_access_program_project_enrollment_response
    import capo_bedrock.types.start_trusted_access_program_account_application_request
    import capo_bedrock.types.start_trusted_access_program_account_application_response
    import capo_bedrock.types.start_trusted_access_program_organization_application_request
    import capo_bedrock.types.start_trusted_access_program_organization_application_response
    import capo_bedrock.types.start_trusted_access_program_project_application_request
    import capo_bedrock.types.start_trusted_access_program_project_application_response
    import capo_bedrock.types.trusted_access_program_identifier
    import capo_bedrock.types.trusted_access_program_opt_in
    import capo_bedrock.types.trusted_access_program_summary
    from capo_bedrock._services.async_bedrock import (
        AsyncBedrockClient,
        AsyncBedrockClientConfig,
    )
    from capo_bedrock._services.bedrock import BedrockClient, BedrockClientConfig


class TrustedAccessProgramResource:
    def __init__(self, service: BedrockClient) -> None:
        self._service = service

    def get_trusted_access_program(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
        project_identifier: Optional[
            "capo_bedrock.types.project_identifier.ProjectIdentifier"
        ] = None,
    ) -> "capo_bedrock.types.get_trusted_access_program_response.GetTrustedAccessProgramResponse":
        """<p>Gets trusted access program details and resolves participation for your account and its current organization. If you specify a project, Amazon Bedrock resolves participation for the project, including inheritance from the account and organization. Archived projects remain readable until they expire. Returns the same flat summary as a ListTrustedAccessPrograms item. An absent or invisible program returns ResourceNotFoundException.</p>

        Args:
            program_identifier (str): <p>Identifier of the trusted access program.</p>
            project_identifier (str, optional): <p>The ID or ARN of a named Bedrock project owned by the calling account in this Region. When omitted, resolves participation for the calling account, including participation inherited from its current organization. When specified, resolves participation for the project, including participation inherited from the account and its current organization. You cannot specify the default project. Omit this field to resolve its inherited participation. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.get_trusted_access_program_request.GetTrustedAccessProgramRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.get_trusted_access_program_response.GetTrustedAccessProgramResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program.get_trusted_access_program(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetTrustedAccessProgram")
        )
        input_: capo_bedrock.types.get_trusted_access_program_request.GetTrustedAccessProgramRequest = {
            "program_identifier": program_identifier
        }
        if project_identifier is not None:
            input_["project_identifier"] = project_identifier

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_trusted_access_program_account_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_trusted_access_program_account_enrollment_response.GetTrustedAccessProgramAccountEnrollmentResponse":
        """<p>Gets the calling account's stored enrollment setting for a trusted access program. The account is derived from the authenticated caller. Use GetTrustedAccessProgram to retrieve the resolved participation status, including organization inheritance. If no enrollment is stored, returns inherit without timestamps.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.get_trusted_access_program_account_enrollment_request.GetTrustedAccessProgramAccountEnrollmentRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.get_trusted_access_program_account_enrollment_response.GetTrustedAccessProgramAccountEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_account_enrollment

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_account_enrollment.get_trusted_access_program_account_enrollment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetTrustedAccessProgramAccountEnrollment"),
        )
        input_: capo_bedrock.types.get_trusted_access_program_account_enrollment_request.GetTrustedAccessProgramAccountEnrollmentRequest = {
            "program_identifier": program_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_trusted_access_program_organization_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_trusted_access_program_organization_enrollment_response.GetTrustedAccessProgramOrganizationEnrollmentResponse":
        """<p>Gets the current organization's stored enrollment setting for a trusted access program. The organization and payer account are derived from the authenticated context. Requires operation permission and management-account or Bedrock-specific delegated-administrator authority. The setting can differ from the caller's resolved status returned by GetTrustedAccessProgram. If no enrollment is stored, returns inherit without timestamps.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.get_trusted_access_program_organization_enrollment_request.GetTrustedAccessProgramOrganizationEnrollmentRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.get_trusted_access_program_organization_enrollment_response.GetTrustedAccessProgramOrganizationEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_organization_enrollment

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_organization_enrollment.get_trusted_access_program_organization_enrollment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetTrustedAccessProgramOrganizationEnrollment"),
        )
        input_: capo_bedrock.types.get_trusted_access_program_organization_enrollment_request.GetTrustedAccessProgramOrganizationEnrollmentRequest = {
            "program_identifier": program_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_trusted_access_program_project_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_trusted_access_program_project_enrollment_response.GetTrustedAccessProgramProjectEnrollmentResponse":
        """<p>Gets a named project's stored enrollment setting for a trusted access program. The project must exist in this Region and be owned by the calling account. Archived projects remain readable until they expire. Use GetTrustedAccessProgram with projectIdentifier to retrieve resolved participation, including account and organization inheritance. If no enrollment is stored, returns inherit without timestamps.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>
            project_identifier (str): <p>The id or ARN of the named Bedrock project. The default project is not supported; use GetTrustedAccessProgramAccountEnrollment for account-level enrollment. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.get_trusted_access_program_project_enrollment_request.GetTrustedAccessProgramProjectEnrollmentRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.get_trusted_access_program_project_enrollment_response.GetTrustedAccessProgramProjectEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_project_enrollment

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_project_enrollment.get_trusted_access_program_project_enrollment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetTrustedAccessProgramProjectEnrollment"),
        )
        input_: capo_bedrock.types.get_trusted_access_program_project_enrollment_request.GetTrustedAccessProgramProjectEnrollmentRequest = {
            "program_identifier": program_identifier,
            "project_identifier": project_identifier,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_trusted_access_programs(
        self,
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
        project_identifier: Optional[
            "capo_bedrock.types.project_identifier.ProjectIdentifier"
        ] = None,
        max_results: Optional["capo_bedrock.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_bedrock.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_bedrock.types.list_trusted_access_programs_response.ListTrustedAccessProgramsResponse":
        """<p>Lists all trusted access programs visible to your account, ordered by program ID. Amazon Bedrock resolves participation for your account and its current organization. If you specify a project, Amazon Bedrock resolves participation for the project, including inheritance from the account and organization. Archived projects remain readable until they expire. Amazon Bedrock returns all visible programs in one response.</p>

        Args:
            project_identifier (str, optional): <p>The ID or ARN of a named Bedrock project owned by the calling account in this Region. When omitted, resolves participation for the calling account, including participation inherited from its current organization. When specified, resolves participation for the project, including participation inherited from the account and its current organization. You cannot specify the default project. Omit this field to resolve its inherited participation. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>
            max_results (int, optional): <p>Reserved for future pagination support. Currently ignored; the response includes all visible programs.</p>
            next_token (str, optional): <p>Reserved for future pagination support. Omit this field.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.list_trusted_access_programs_request.ListTrustedAccessProgramsRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.list_trusted_access_programs_response.ListTrustedAccessProgramsResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.list_trusted_access_programs

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.list_trusted_access_programs.list_trusted_access_programs(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListTrustedAccessPrograms")
        )
        input_: capo_bedrock.types.list_trusted_access_programs_request.ListTrustedAccessProgramsRequest = {}
        if project_identifier is not None:
            input_["project_identifier"] = project_identifier
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_trusted_access_program_account_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.put_trusted_access_program_account_enrollment_response.PutTrustedAccessProgramAccountEnrollmentResponse":
        """<p>Sets your account's enrollment preference for a trusted access program. Amazon Bedrock identifies the account from your authenticated request. To enable enrollment, your account needs applicable approval and no applicable revocation, including when you repeat an enabled setting. Otherwise, Amazon Bedrock returns <code>ConflictException</code> and preserves the stored setting. With the required permissions, you can set <code>disabled</code> or <code>inherit</code> even if your account is ineligible or its eligibility is revoked.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>
            opt_in (capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn): <p>The enrollment preference to store. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.put_trusted_access_program_account_enrollment_request.PutTrustedAccessProgramAccountEnrollmentRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.put_trusted_access_program_account_enrollment_response.PutTrustedAccessProgramAccountEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_account_enrollment

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_account_enrollment.put_trusted_access_program_account_enrollment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutTrustedAccessProgramAccountEnrollment"),
        )
        input_: capo_bedrock.types.put_trusted_access_program_account_enrollment_request.PutTrustedAccessProgramAccountEnrollmentRequest = {
            "program_identifier": program_identifier,
            "opt_in": opt_in,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_trusted_access_program_organization_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.put_trusted_access_program_organization_enrollment_response.PutTrustedAccessProgramOrganizationEnrollmentResponse":
        """<p>Sets the current organization's enrollment preference for a trusted access program. The organization and payer account are derived from the authenticated context. Every write requires operation permission and management-account or Bedrock-specific delegated-administrator authority. Enabling requires approval and no revocation for the organization, including when repeating an enabled setting; otherwise returns ConflictException and preserves the stored setting. Account approval alone is insufficient. If you have the required permissions, you can set the enrollment preference to <code>disabled</code> or <code>inherit</code> even if your organization is ineligible or its eligibility is revoked.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>
            opt_in (capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn): <p>The enrollment preference to store for the organization. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.put_trusted_access_program_organization_enrollment_request.PutTrustedAccessProgramOrganizationEnrollmentRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.put_trusted_access_program_organization_enrollment_response.PutTrustedAccessProgramOrganizationEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_organization_enrollment

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_organization_enrollment.put_trusted_access_program_organization_enrollment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutTrustedAccessProgramOrganizationEnrollment"),
        )
        input_: capo_bedrock.types.put_trusted_access_program_organization_enrollment_request.PutTrustedAccessProgramOrganizationEnrollmentRequest = {
            "program_identifier": program_identifier,
            "opt_in": opt_in,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_trusted_access_program_project_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn",
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.put_trusted_access_program_project_enrollment_response.PutTrustedAccessProgramProjectEnrollmentResponse":
        """<p>Sets a named project's enrollment preference for a trusted access program. The project must be active in this Region and owned by the calling account. Enabling requires applicable project, account, or organization approval and no applicable revocation, including when repeating an enabled setting; otherwise returns ConflictException and preserves the stored setting. Authorized disable and inherit writes are allowed while ineligible or revoked. Archived projects reject all writes with ValidationException.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>
            project_identifier (str): <p>The id or ARN of the named Bedrock project. The default project is not supported; use PutTrustedAccessProgramAccountEnrollment for account-level enrollment. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>
            opt_in (capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn): <p>The enrollment preference to store. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.put_trusted_access_program_project_enrollment_request.PutTrustedAccessProgramProjectEnrollmentRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.put_trusted_access_program_project_enrollment_response.PutTrustedAccessProgramProjectEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_project_enrollment

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_project_enrollment.put_trusted_access_program_project_enrollment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutTrustedAccessProgramProjectEnrollment"),
        )
        input_: capo_bedrock.types.put_trusted_access_program_project_enrollment_request.PutTrustedAccessProgramProjectEnrollmentRequest = {
            "program_identifier": program_identifier,
            "project_identifier": project_identifier,
            "opt_in": opt_in,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_trusted_access_program_account_application(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.start_trusted_access_program_account_application_response.StartTrustedAccessProgramAccountApplicationResponse":
        """<p>Prepare a provider application handoff for the calling account. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.</p>

        Args:
            program_identifier (str): <p>Identifier of the trusted access program.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.start_trusted_access_program_account_application_request.StartTrustedAccessProgramAccountApplicationRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.start_trusted_access_program_account_application_response.StartTrustedAccessProgramAccountApplicationResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_account_application

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_account_application.start_trusted_access_program_account_application(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.start_trusted_access_program_account_application_response.StartTrustedAccessProgramAccountApplicationResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.start_trusted_access_program_account_application_response

            return capo_bedrock.types.start_trusted_access_program_account_application_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StartTrustedAccessProgramAccountApplication",
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.start_trusted_access_program_account_application_request.StartTrustedAccessProgramAccountApplicationRequest = {
            "program_identifier": program_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_trusted_access_program_organization_application(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.start_trusted_access_program_organization_application_response.StartTrustedAccessProgramOrganizationApplicationResponse":
        """<p>Prepare a provider application handoff for the calling account's current organization. Requires operation permission and management-account or Bedrock-specific delegated-administrator authority. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.</p>

        Args:
            program_identifier (str): <p>Identifier of the trusted access program.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.start_trusted_access_program_organization_application_request.StartTrustedAccessProgramOrganizationApplicationRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.start_trusted_access_program_organization_application_response.StartTrustedAccessProgramOrganizationApplicationResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_organization_application

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_organization_application.start_trusted_access_program_organization_application(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.start_trusted_access_program_organization_application_response.StartTrustedAccessProgramOrganizationApplicationResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.start_trusted_access_program_organization_application_response

            return capo_bedrock.types.start_trusted_access_program_organization_application_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StartTrustedAccessProgramOrganizationApplication",
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.start_trusted_access_program_organization_application_request.StartTrustedAccessProgramOrganizationApplicationRequest = {
            "program_identifier": program_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_trusted_access_program_project_application(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.start_trusted_access_program_project_application_response.StartTrustedAccessProgramProjectApplicationResponse":
        """<p>Prepare a provider application handoff for a named project. The project must be active in this Region and owned by the calling account. Archived projects return ValidationException. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.</p>

        Args:
            program_identifier (str): <p>Identifier of the trusted access program.</p>
            project_identifier (str): <p>The id or ARN of the named Bedrock project. The default project is not supported; use StartTrustedAccessProgramAccountApplication for an account-level application. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.start_trusted_access_program_project_application_request.StartTrustedAccessProgramProjectApplicationRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.start_trusted_access_program_project_application_response.StartTrustedAccessProgramProjectApplicationResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_project_application

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_project_application.start_trusted_access_program_project_application(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.start_trusted_access_program_project_application_response.StartTrustedAccessProgramProjectApplicationResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.start_trusted_access_program_project_application_response

            return capo_bedrock.types.start_trusted_access_program_project_application_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StartTrustedAccessProgramProjectApplication",
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.start_trusted_access_program_project_application_request.StartTrustedAccessProgramProjectApplicationRequest = {
            "program_identifier": program_identifier,
            "project_identifier": project_identifier,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncTrustedAccessProgramResource:
    def __init__(self, service: AsyncBedrockClient) -> None:
        self._service = service

    async def get_trusted_access_program(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
        project_identifier: Optional[
            "capo_bedrock.types.project_identifier.ProjectIdentifier"
        ] = None,
    ) -> "capo_bedrock.types.get_trusted_access_program_response.GetTrustedAccessProgramResponse":
        """<p>Gets trusted access program details and resolves participation for your account and its current organization. If you specify a project, Amazon Bedrock resolves participation for the project, including inheritance from the account and organization. Archived projects remain readable until they expire. Returns the same flat summary as a ListTrustedAccessPrograms item. An absent or invisible program returns ResourceNotFoundException.</p>

        Args:
            program_identifier (str): <p>Identifier of the trusted access program.</p>
            project_identifier (str, optional): <p>The ID or ARN of a named Bedrock project owned by the calling account in this Region. When omitted, resolves participation for the calling account, including participation inherited from its current organization. When specified, resolves participation for the project, including participation inherited from the account and its current organization. You cannot specify the default project. Omit this field to resolve its inherited participation. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.get_trusted_access_program_request.GetTrustedAccessProgramRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.get_trusted_access_program_response.GetTrustedAccessProgramResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program.async_get_trusted_access_program(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetTrustedAccessProgram")
        )
        input_: capo_bedrock.types.get_trusted_access_program_request.GetTrustedAccessProgramRequest = {
            "program_identifier": program_identifier
        }
        if project_identifier is not None:
            input_["project_identifier"] = project_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_trusted_access_program_account_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_trusted_access_program_account_enrollment_response.GetTrustedAccessProgramAccountEnrollmentResponse":
        """<p>Gets the calling account's stored enrollment setting for a trusted access program. The account is derived from the authenticated caller. Use GetTrustedAccessProgram to retrieve the resolved participation status, including organization inheritance. If no enrollment is stored, returns inherit without timestamps.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.get_trusted_access_program_account_enrollment_request.GetTrustedAccessProgramAccountEnrollmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.get_trusted_access_program_account_enrollment_response.GetTrustedAccessProgramAccountEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_account_enrollment

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_account_enrollment.async_get_trusted_access_program_account_enrollment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetTrustedAccessProgramAccountEnrollment"),
        )
        input_: capo_bedrock.types.get_trusted_access_program_account_enrollment_request.GetTrustedAccessProgramAccountEnrollmentRequest = {
            "program_identifier": program_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_trusted_access_program_organization_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_trusted_access_program_organization_enrollment_response.GetTrustedAccessProgramOrganizationEnrollmentResponse":
        """<p>Gets the current organization's stored enrollment setting for a trusted access program. The organization and payer account are derived from the authenticated context. Requires operation permission and management-account or Bedrock-specific delegated-administrator authority. The setting can differ from the caller's resolved status returned by GetTrustedAccessProgram. If no enrollment is stored, returns inherit without timestamps.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.get_trusted_access_program_organization_enrollment_request.GetTrustedAccessProgramOrganizationEnrollmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.get_trusted_access_program_organization_enrollment_response.GetTrustedAccessProgramOrganizationEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_organization_enrollment

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_organization_enrollment.async_get_trusted_access_program_organization_enrollment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetTrustedAccessProgramOrganizationEnrollment"),
        )
        input_: capo_bedrock.types.get_trusted_access_program_organization_enrollment_request.GetTrustedAccessProgramOrganizationEnrollmentRequest = {
            "program_identifier": program_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_trusted_access_program_project_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_trusted_access_program_project_enrollment_response.GetTrustedAccessProgramProjectEnrollmentResponse":
        """<p>Gets a named project's stored enrollment setting for a trusted access program. The project must exist in this Region and be owned by the calling account. Archived projects remain readable until they expire. Use GetTrustedAccessProgram with projectIdentifier to retrieve resolved participation, including account and organization inheritance. If no enrollment is stored, returns inherit without timestamps.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>
            project_identifier (str): <p>The id or ARN of the named Bedrock project. The default project is not supported; use GetTrustedAccessProgramAccountEnrollment for account-level enrollment. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.get_trusted_access_program_project_enrollment_request.GetTrustedAccessProgramProjectEnrollmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.get_trusted_access_program_project_enrollment_response.GetTrustedAccessProgramProjectEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_project_enrollment

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.get_trusted_access_program_project_enrollment.async_get_trusted_access_program_project_enrollment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetTrustedAccessProgramProjectEnrollment"),
        )
        input_: capo_bedrock.types.get_trusted_access_program_project_enrollment_request.GetTrustedAccessProgramProjectEnrollmentRequest = {
            "program_identifier": program_identifier,
            "project_identifier": project_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_trusted_access_programs(
        self,
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
        project_identifier: Optional[
            "capo_bedrock.types.project_identifier.ProjectIdentifier"
        ] = None,
        max_results: Optional["capo_bedrock.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_bedrock.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_bedrock.types.list_trusted_access_programs_response.ListTrustedAccessProgramsResponse":
        """<p>Lists all trusted access programs visible to your account, ordered by program ID. Amazon Bedrock resolves participation for your account and its current organization. If you specify a project, Amazon Bedrock resolves participation for the project, including inheritance from the account and organization. Archived projects remain readable until they expire. Amazon Bedrock returns all visible programs in one response.</p>

        Args:
            project_identifier (str, optional): <p>The ID or ARN of a named Bedrock project owned by the calling account in this Region. When omitted, resolves participation for the calling account, including participation inherited from its current organization. When specified, resolves participation for the project, including participation inherited from the account and its current organization. You cannot specify the default project. Omit this field to resolve its inherited participation. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>
            max_results (int, optional): <p>Reserved for future pagination support. Currently ignored; the response includes all visible programs.</p>
            next_token (str, optional): <p>Reserved for future pagination support. Omit this field.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.list_trusted_access_programs_request.ListTrustedAccessProgramsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.list_trusted_access_programs_response.ListTrustedAccessProgramsResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.list_trusted_access_programs

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.list_trusted_access_programs.async_list_trusted_access_programs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListTrustedAccessPrograms")
        )
        input_: capo_bedrock.types.list_trusted_access_programs_request.ListTrustedAccessProgramsRequest = {}
        if project_identifier is not None:
            input_["project_identifier"] = project_identifier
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

    async def put_trusted_access_program_account_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.put_trusted_access_program_account_enrollment_response.PutTrustedAccessProgramAccountEnrollmentResponse":
        """<p>Sets your account's enrollment preference for a trusted access program. Amazon Bedrock identifies the account from your authenticated request. To enable enrollment, your account needs applicable approval and no applicable revocation, including when you repeat an enabled setting. Otherwise, Amazon Bedrock returns <code>ConflictException</code> and preserves the stored setting. With the required permissions, you can set <code>disabled</code> or <code>inherit</code> even if your account is ineligible or its eligibility is revoked.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>
            opt_in (capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn): <p>The enrollment preference to store. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.put_trusted_access_program_account_enrollment_request.PutTrustedAccessProgramAccountEnrollmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.put_trusted_access_program_account_enrollment_response.PutTrustedAccessProgramAccountEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_account_enrollment

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_account_enrollment.async_put_trusted_access_program_account_enrollment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutTrustedAccessProgramAccountEnrollment"),
        )
        input_: capo_bedrock.types.put_trusted_access_program_account_enrollment_request.PutTrustedAccessProgramAccountEnrollmentRequest = {
            "program_identifier": program_identifier,
            "opt_in": opt_in,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_trusted_access_program_organization_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.put_trusted_access_program_organization_enrollment_response.PutTrustedAccessProgramOrganizationEnrollmentResponse":
        """<p>Sets the current organization's enrollment preference for a trusted access program. The organization and payer account are derived from the authenticated context. Every write requires operation permission and management-account or Bedrock-specific delegated-administrator authority. Enabling requires approval and no revocation for the organization, including when repeating an enabled setting; otherwise returns ConflictException and preserves the stored setting. Account approval alone is insufficient. If you have the required permissions, you can set the enrollment preference to <code>disabled</code> or <code>inherit</code> even if your organization is ineligible or its eligibility is revoked.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>
            opt_in (capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn): <p>The enrollment preference to store for the organization. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.put_trusted_access_program_organization_enrollment_request.PutTrustedAccessProgramOrganizationEnrollmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.put_trusted_access_program_organization_enrollment_response.PutTrustedAccessProgramOrganizationEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_organization_enrollment

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_organization_enrollment.async_put_trusted_access_program_organization_enrollment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutTrustedAccessProgramOrganizationEnrollment"),
        )
        input_: capo_bedrock.types.put_trusted_access_program_organization_enrollment_request.PutTrustedAccessProgramOrganizationEnrollmentRequest = {
            "program_identifier": program_identifier,
            "opt_in": opt_in,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_trusted_access_program_project_enrollment(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn",
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.put_trusted_access_program_project_enrollment_response.PutTrustedAccessProgramProjectEnrollmentResponse":
        """<p>Sets a named project's enrollment preference for a trusted access program. The project must be active in this Region and owned by the calling account. Enabling requires applicable project, account, or organization approval and no applicable revocation, including when repeating an enabled setting; otherwise returns ConflictException and preserves the stored setting. Authorized disable and inherit writes are allowed while ineligible or revoked. Archived projects reject all writes with ValidationException.</p>

        Args:
            program_identifier (str): <p>The identifier of the trusted access program.</p>
            project_identifier (str): <p>The id or ARN of the named Bedrock project. The default project is not supported; use PutTrustedAccessProgramAccountEnrollment for account-level enrollment. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>
            opt_in (capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn): <p>The enrollment preference to store. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.put_trusted_access_program_project_enrollment_request.PutTrustedAccessProgramProjectEnrollmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.put_trusted_access_program_project_enrollment_response.PutTrustedAccessProgramProjectEnrollmentResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_project_enrollment

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.put_trusted_access_program_project_enrollment.async_put_trusted_access_program_project_enrollment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutTrustedAccessProgramProjectEnrollment"),
        )
        input_: capo_bedrock.types.put_trusted_access_program_project_enrollment_request.PutTrustedAccessProgramProjectEnrollmentRequest = {
            "program_identifier": program_identifier,
            "project_identifier": project_identifier,
            "opt_in": opt_in,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_trusted_access_program_account_application(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.start_trusted_access_program_account_application_response.StartTrustedAccessProgramAccountApplicationResponse":
        """<p>Prepare a provider application handoff for the calling account. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.</p>

        Args:
            program_identifier (str): <p>Identifier of the trusted access program.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.start_trusted_access_program_account_application_request.StartTrustedAccessProgramAccountApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.start_trusted_access_program_account_application_response.StartTrustedAccessProgramAccountApplicationResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_account_application

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_account_application.async_start_trusted_access_program_account_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.start_trusted_access_program_account_application_response.StartTrustedAccessProgramAccountApplicationResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.start_trusted_access_program_account_application_response

            return capo_bedrock.types.start_trusted_access_program_account_application_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StartTrustedAccessProgramAccountApplication",
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.start_trusted_access_program_account_application_request.StartTrustedAccessProgramAccountApplicationRequest = {
            "program_identifier": program_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_trusted_access_program_organization_application(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.start_trusted_access_program_organization_application_response.StartTrustedAccessProgramOrganizationApplicationResponse":
        """<p>Prepare a provider application handoff for the calling account's current organization. Requires operation permission and management-account or Bedrock-specific delegated-administrator authority. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.</p>

        Args:
            program_identifier (str): <p>Identifier of the trusted access program.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.start_trusted_access_program_organization_application_request.StartTrustedAccessProgramOrganizationApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.start_trusted_access_program_organization_application_response.StartTrustedAccessProgramOrganizationApplicationResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_organization_application

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_organization_application.async_start_trusted_access_program_organization_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.start_trusted_access_program_organization_application_response.StartTrustedAccessProgramOrganizationApplicationResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.start_trusted_access_program_organization_application_response

            return capo_bedrock.types.start_trusted_access_program_organization_application_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StartTrustedAccessProgramOrganizationApplication",
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.start_trusted_access_program_organization_application_request.StartTrustedAccessProgramOrganizationApplicationRequest = {
            "program_identifier": program_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_trusted_access_program_project_application(
        self,
        program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier",
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.start_trusted_access_program_project_application_response.StartTrustedAccessProgramProjectApplicationResponse":
        """<p>Prepare a provider application handoff for a named project. The project must be active in this Region and owned by the calling account. Archived projects return ValidationException. This does not submit an application, grant eligibility, or change enrollment. Programs without self-service applications return ValidationException with guidance to contact the AWS account team. Repeated calls can issue fresh tokens. Successful responses use Cache-Control: no-store.</p>

        Args:
            program_identifier (str): <p>Identifier of the trusted access program.</p>
            project_identifier (str): <p>The id or ARN of the named Bedrock project. The default project is not supported; use StartTrustedAccessProgramAccountApplication for an account-level application. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.start_trusted_access_program_project_application_request.StartTrustedAccessProgramProjectApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.start_trusted_access_program_project_application_response.StartTrustedAccessProgramProjectApplicationResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_project_application

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.start_trusted_access_program_project_application.async_start_trusted_access_program_project_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.start_trusted_access_program_project_application_response.StartTrustedAccessProgramProjectApplicationResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.start_trusted_access_program_project_application_response

            return capo_bedrock.types.start_trusted_access_program_project_application_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StartTrustedAccessProgramProjectApplication",
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.start_trusted_access_program_project_application_request.StartTrustedAccessProgramProjectApplicationRequest = {
            "program_identifier": program_identifier,
            "project_identifier": project_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
