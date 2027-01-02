from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

import capo_endusermessaging._auth._signers
import capo_endusermessaging._auth._sigv4
from capo_endusermessaging._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_endusermessaging.types.acceptance_id_or_arn
    import capo_endusermessaging.types.acceptance_status
    import capo_endusermessaging.types.agreement_acceptance
    import capo_endusermessaging.types.agreement_name
    import capo_endusermessaging.types.agreement_version
    import capo_endusermessaging.types.create_agreement_acceptance_input
    import capo_endusermessaging.types.create_agreement_acceptance_output
    import capo_endusermessaging.types.delete_agreement_acceptance_input
    import capo_endusermessaging.types.delete_agreement_acceptance_output
    import capo_endusermessaging.types.filter_list
    import capo_endusermessaging.types.get_agreement_acceptance_input
    import capo_endusermessaging.types.get_agreement_acceptance_output
    import capo_endusermessaging.types.list_agreement_acceptances_input
    import capo_endusermessaging.types.list_agreement_acceptances_output
    import capo_endusermessaging.types.max_results
    import capo_endusermessaging.types.next_token
    import capo_endusermessaging.types.tag_list
    import capo_endusermessaging.types.update_agreement_acceptance_input
    import capo_endusermessaging.types.update_agreement_acceptance_output
    from capo_endusermessaging._services.async_end_user_messaging import (
        AsyncEndUserMessagingClient,
        AsyncEndUserMessagingClientConfig,
    )
    from capo_endusermessaging._services.end_user_messaging import (
        EndUserMessagingClient,
        EndUserMessagingClientConfig,
    )


class AgreementAcceptanceResource:
    def __init__(self, service: EndUserMessagingClient) -> None:
        self._service = service

    def create(
        self,
        *,
        agreement_name: "capo_endusermessaging.types.agreement_name.AgreementName",
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput":
        """<p>Accepts an agreement for your account. An account has at most one agreement acceptance for each agreement, in any status. If you withdrew an acceptance, use UpdateAgreementAcceptance to accept again. If AWS revoked your acceptance, you can't create a new one.</p>

        Args:
            agreement_name (str): <p>The name of the agreement to accept.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that you associate with the agreement acceptance.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.create_agreement_acceptance_input.CreateAgreementAcceptanceInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_agreement_acceptance

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.create_agreement_acceptance.create_agreement_acceptance(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_agreement_acceptance_output

            return capo_endusermessaging.types.create_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.create_agreement_acceptance_input.CreateAgreementAcceptanceInput = {
            "agreement_name": agreement_name
        }
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def read(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        include_agreement: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput":
        """<p>Retrieves an agreement acceptance.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>
            include_agreement (bool, optional): <p>Specifies whether to include the agreement, with a presigned URL for its document, in the response. The default is false.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.get_agreement_acceptance_input.GetAgreementAcceptanceInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_agreement_acceptance

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.get_agreement_acceptance.get_agreement_acceptance(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_agreement_acceptance_output

            return capo_endusermessaging.types.get_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.get_agreement_acceptance_input.GetAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }
        if include_agreement is not None:
            input_["include_agreement"] = include_agreement

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        acceptance_status: Optional[
            "capo_endusermessaging.types.acceptance_status.AcceptanceStatus"
        ] = None,
        accepted_agreement_version: Optional[
            "capo_endusermessaging.types.agreement_version.AgreementVersion"
        ] = None,
    ) -> "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput":
        """<p>Withdraws an agreement acceptance, accepts again after a withdrawal, or accepts the latest version of the agreement. You can't update an agreement acceptance while its status is REVOKED.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>
            acceptance_status (capo_endusermessaging.types.acceptance_status.AcceptanceStatus, optional): <p>The new status of the agreement acceptance: WITHDRAWN or ACCEPTED. You can't specify REVOKED, because only AWS revokes agreement acceptances. To change the status from WITHDRAWN to ACCEPTED, you must also specify acceptedAgreementVersion.</p>
            accepted_agreement_version (str, optional): <p>The version of the agreement to accept. It must be the latest version of the agreement. Don't specify it together with an acceptanceStatus of WITHDRAWN.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.update_agreement_acceptance_input.UpdateAgreementAcceptanceInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_agreement_acceptance

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.update_agreement_acceptance.update_agreement_acceptance(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_agreement_acceptance_output

            return capo_endusermessaging.types.update_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("UpdateAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.update_agreement_acceptance_input.UpdateAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }
        if acceptance_status is not None:
            input_["acceptance_status"] = acceptance_status
        if accepted_agreement_version is not None:
            input_["accepted_agreement_version"] = accepted_agreement_version

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_agreement_acceptance_output.DeleteAgreementAcceptanceOutput":
        """<p>Deletes an agreement acceptance. A later CreateAgreementAcceptance returns a new ID. You can't delete an agreement acceptance while its status is REVOKED. To withdraw your acceptance but keep the record visible, use UpdateAgreementAcceptance with an acceptanceStatus of WITHDRAWN.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.delete_agreement_acceptance_input.DeleteAgreementAcceptanceInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.delete_agreement_acceptance_output.DeleteAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_agreement_acceptance

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.delete_agreement_acceptance.delete_agreement_acceptance(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteAgreementAcceptance")
        )
        input_: capo_endusermessaging.types.delete_agreement_acceptance_input.DeleteAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list(
        self,
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        filters: Optional["capo_endusermessaging.types.filter_list.FilterList"] = None,
    ) -> "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput":
        """<p>Retrieves a paginated list of the agreement acceptances in your account. The response doesn't include the agreements. Use the nextToken parameter to retrieve additional results. You can filter by the agreementName and acceptanceStatus names.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return for each page. The default and the maximum are 100.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. Specify the nextToken value that a previous response returned.</p>
            filters (list[capo_endusermessaging.types.filter.Filter], optional): <p>The filters to apply to the list. The supported filter names are agreementName and acceptanceStatus.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.list_agreement_acceptances_input.ListAgreementAcceptancesInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_agreement_acceptances

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.list_agreement_acceptances.list_agreement_acceptances(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_agreement_acceptances_output

            return capo_endusermessaging.types.list_agreement_acceptances_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListAgreementAcceptances", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.list_agreement_acceptances_input.ListAgreementAcceptancesInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filters is not None:
            input_["filters"] = filters

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncAgreementAcceptanceResource:
    def __init__(self, service: AsyncEndUserMessagingClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        agreement_name: "capo_endusermessaging.types.agreement_name.AgreementName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput":
        """<p>Accepts an agreement for your account. An account has at most one agreement acceptance for each agreement, in any status. If you withdrew an acceptance, use UpdateAgreementAcceptance to accept again. If AWS revoked your acceptance, you can't create a new one.</p>

        Args:
            agreement_name (str): <p>The name of the agreement to accept.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that you associate with the agreement acceptance.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_agreement_acceptance_input.CreateAgreementAcceptanceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_agreement_acceptance

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_agreement_acceptance.async_create_agreement_acceptance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_agreement_acceptance_output

            return capo_endusermessaging.types.create_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.create_agreement_acceptance_input.CreateAgreementAcceptanceInput = {
            "agreement_name": agreement_name
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def read(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        include_agreement: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput":
        """<p>Retrieves an agreement acceptance.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>
            include_agreement (bool, optional): <p>Specifies whether to include the agreement, with a presigned URL for its document, in the response. The default is false.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_agreement_acceptance_input.GetAgreementAcceptanceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_agreement_acceptance

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_agreement_acceptance.async_get_agreement_acceptance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_agreement_acceptance_output

            return capo_endusermessaging.types.get_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.get_agreement_acceptance_input.GetAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }
        if include_agreement is not None:
            input_["include_agreement"] = include_agreement

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        acceptance_status: Optional[
            "capo_endusermessaging.types.acceptance_status.AcceptanceStatus"
        ] = None,
        accepted_agreement_version: Optional[
            "capo_endusermessaging.types.agreement_version.AgreementVersion"
        ] = None,
    ) -> "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput":
        """<p>Withdraws an agreement acceptance, accepts again after a withdrawal, or accepts the latest version of the agreement. You can't update an agreement acceptance while its status is REVOKED.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>
            acceptance_status (capo_endusermessaging.types.acceptance_status.AcceptanceStatus, optional): <p>The new status of the agreement acceptance: WITHDRAWN or ACCEPTED. You can't specify REVOKED, because only AWS revokes agreement acceptances. To change the status from WITHDRAWN to ACCEPTED, you must also specify acceptedAgreementVersion.</p>
            accepted_agreement_version (str, optional): <p>The version of the agreement to accept. It must be the latest version of the agreement. Don't specify it together with an acceptanceStatus of WITHDRAWN.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_agreement_acceptance_input.UpdateAgreementAcceptanceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_agreement_acceptance

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_agreement_acceptance.async_update_agreement_acceptance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_agreement_acceptance_output

            return capo_endusermessaging.types.update_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("UpdateAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.update_agreement_acceptance_input.UpdateAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }
        if acceptance_status is not None:
            input_["acceptance_status"] = acceptance_status
        if accepted_agreement_version is not None:
            input_["accepted_agreement_version"] = accepted_agreement_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_agreement_acceptance_output.DeleteAgreementAcceptanceOutput":
        """<p>Deletes an agreement acceptance. A later CreateAgreementAcceptance returns a new ID. You can't delete an agreement acceptance while its status is REVOKED. To withdraw your acceptance but keep the record visible, use UpdateAgreementAcceptance with an acceptanceStatus of WITHDRAWN.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.delete_agreement_acceptance_input.DeleteAgreementAcceptanceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.delete_agreement_acceptance_output.DeleteAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_agreement_acceptance

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.delete_agreement_acceptance.async_delete_agreement_acceptance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteAgreementAcceptance")
        )
        input_: capo_endusermessaging.types.delete_agreement_acceptance_input.DeleteAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        filters: Optional["capo_endusermessaging.types.filter_list.FilterList"] = None,
    ) -> "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput":
        """<p>Retrieves a paginated list of the agreement acceptances in your account. The response doesn't include the agreements. Use the nextToken parameter to retrieve additional results. You can filter by the agreementName and acceptanceStatus names.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return for each page. The default and the maximum are 100.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. Specify the nextToken value that a previous response returned.</p>
            filters (list[capo_endusermessaging.types.filter.Filter], optional): <p>The filters to apply to the list. The supported filter names are agreementName and acceptanceStatus.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_agreement_acceptances_input.ListAgreementAcceptancesInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_agreement_acceptances

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_agreement_acceptances.async_list_agreement_acceptances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_agreement_acceptances_output

            return capo_endusermessaging.types.list_agreement_acceptances_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListAgreementAcceptances", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.list_agreement_acceptances_input.ListAgreementAcceptancesInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
