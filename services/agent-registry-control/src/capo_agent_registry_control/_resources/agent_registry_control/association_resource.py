from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

import capo_agent_registry_control._auth._signers
import capo_agent_registry_control._auth._sigv4
from capo_agent_registry_control._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_agent_registry_control.types.associate_publisher_request
    import capo_agent_registry_control.types.associate_publisher_response
    import capo_agent_registry_control.types.association_approval_status
    import capo_agent_registry_control.types.category_list
    import capo_agent_registry_control.types.client_token
    import capo_agent_registry_control.types.disassociate_publisher_request
    import capo_agent_registry_control.types.list_publisher_associations_request
    import capo_agent_registry_control.types.list_publisher_associations_response
    import capo_agent_registry_control.types.max_results
    import capo_agent_registry_control.types.next_token
    import capo_agent_registry_control.types.publisher_association
    import capo_agent_registry_control.types.publisher_identifier_arn
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.status_reason
    import capo_agent_registry_control.types.subdomain
    import capo_agent_registry_control.types.update_publisher_association_approval_status_request
    import capo_agent_registry_control.types.update_publisher_association_approval_status_response
    from capo_agent_registry_control._services.agent_registry_control import (
        AgentRegistryControlClient,
        AgentRegistryControlClientConfig,
    )
    from capo_agent_registry_control._services.async_agent_registry_control import (
        AsyncAgentRegistryControlClient,
        AsyncAgentRegistryControlClientConfig,
    )


class AssociationResource:
    def __init__(self, service: AgentRegistryControlClient) -> None:
        self._service = service

    def update(
        self,
        *,
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        approval_status: "capo_agent_registry_control.types.association_approval_status.AssociationApprovalStatus",
        approval_status_reason: "capo_agent_registry_control.types.status_reason.StatusReason",
        config_overrides: Optional[AgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.update_publisher_association_approval_status_response.UpdatePublisherAssociationApprovalStatusResponse":
        """<p>Records a curator's decision, <code>APPROVED</code> or <code>REJECTED</code>, on the publisher association of a registry record. Repeating the decision that the association already has changes nothing. The same <code>approvalStatus</code> with a different <code>approvalStatusReason</code> updates the reason. If you have no access to a publisher association for the registry record, the request fails with <code>AccessDeniedException</code>. The request fails with <code>ConflictException</code> if the association isn't in a status that accepts the decision, such as <code>SUSPENDED</code>, or if it changed while the request was being applied. Get the association again before you decide whether to resubmit.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record whose publisher association you're deciding on.</p>
            approval_status (capo_agent_registry_control.types.association_approval_status.AssociationApprovalStatus): <p>The decision on the association: <code>APPROVED</code> or <code>REJECTED</code>.</p>
            approval_status_reason (str): <p>The reason for the decision. Can be an empty string, and can be up to 255 characters long.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest]",
        ) -> OperationResponse[
            "capo_agent_registry_control.types.update_publisher_association_approval_status_response.UpdatePublisherAssociationApprovalStatusResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.update_publisher_association_approval_status

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.update_publisher_association_approval_status.update_publisher_association_approval_status(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.update_publisher_association_approval_status_request

            return capo_agent_registry_control.types.update_publisher_association_approval_status_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdatePublisherAssociationApprovalStatus", redact_input=_redact_input
            ),
        )
        input_: capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest = {
            "record_arn": record_arn,
            "approval_status": approval_status,
            "approval_status_reason": approval_status_reason,
        }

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
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        config_overrides: Optional[AgentRegistryControlClientConfig] = None,
    ) -> None:
        """<p>Removes the publisher association from a registry record and releases the record's public identifier. Disassociating a registry record that has no association succeeds. If another account created the association, the request fails with <code>AccessDeniedException</code>.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record to disassociate from its publisher.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_agent_registry_control.types.disassociate_publisher_request.DisassociatePublisherRequest]",
        ) -> OperationResponse[None]:
            import capo_agent_registry_control._operations.agent_registry_control.disassociate_publisher

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.disassociate_publisher.disassociate_publisher(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DisassociatePublisher")
        )
        input_: capo_agent_registry_control.types.disassociate_publisher_request.DisassociatePublisherRequest = {
            "record_arn": record_arn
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
        config_overrides: Optional[AgentRegistryControlClientConfig] = None,
        publisher_arn: Optional[
            "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
        ] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse":
        """<p>Lists the registry record associations that your account created. Specify <code>publisherArn</code> to list only the associations for that publisher, or omit it to list associations across all of your publishers. Results are eventually consistent, so an association that you just created or removed can take a few seconds to appear in or disappear from the list.</p>

        Args:
            publisher_arn (str, optional): <p>The Amazon Resource Name (ARN) of a publisher. If you specify it, only the associations for this publisher are returned.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>The token for the next page of results. Use the value returned in the previous response.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_agent_registry_control.types.list_publisher_associations_request.ListPublisherAssociationsRequest]",
        ) -> OperationResponse[
            "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_publisher_associations

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.list_publisher_associations.list_publisher_associations(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.list_publisher_associations_response

            return capo_agent_registry_control.types.list_publisher_associations_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListPublisherAssociations", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.list_publisher_associations_request.ListPublisherAssociationsRequest = {}
        if publisher_arn is not None:
            input_["publisher_arn"] = publisher_arn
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

    def associate_publisher(
        self,
        *,
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AgentRegistryControlClientConfig] = None,
        subdomain: Optional[
            "capo_agent_registry_control.types.subdomain.Subdomain"
        ] = None,
        categories: Optional[
            "capo_agent_registry_control.types.category_list.CategoryList"
        ] = None,
        client_token: Optional[
            "capo_agent_registry_control.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse":
        """<p>Associates a registry record in Amazon Web Services Agent Registry with a publisher and assigns the record a public identifier under the publisher's verified domain. The registry record must be <code>APPROVED</code>, and the publisher must be <code>ACTIVE</code>. A registry record supports only one publisher association. The new association starts in <code>PENDING_APPROVAL</code>. A curator approves or rejects it by calling <code>UpdatePublisherAssociationApprovalStatus</code>.</p> <p>The request fails with <code>ConflictException</code> in these cases:</p> <ul> <li> <p>The publisher isn't <code>ACTIVE</code>. Call <code>GetPublisher</code> to check its status.</p> </li> <li> <p>The registry record already has an association. To change it, call <code>DisassociatePublisher</code> first.</p> </li> <li> <p>Another registry record already uses the same public identifier. Specify a different <code>subdomain</code> or different <code>categories</code>.</p> </li> </ul> <p>To retry safely, repeat the request with the same <code>clientToken</code>. A retry returns the original association instead of failing.</p> <p>If the publisher has reached its association quota, the request fails with <code>ServiceQuotaExceededException</code>. You can remove an unused association or request a quota increase.</p> <p>If your account doesn't own the registry record, the request fails with <code>AccessDeniedException</code>. Call the operation from the account that owns the registry record.</p> <p>If a service that the request depends on is temporarily unavailable, the request fails with <code>DependencyException</code>. Retry the request.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record to associate with the publisher. The registry record must be <code>APPROVED</code>.</p>
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to associate the registry record with. The publisher must be <code>ACTIVE</code>.</p>
            subdomain (str, optional): <p>An optional Domain Name System (DNS) label to place in front of the publisher's domain in the public identifier. For example, <code>agents</code> with the domain <code>example.com</code> produces the authority <code>agents.example.com</code>. If you omit it, the public identifier uses the publisher's domain. The label can contain letters, digits, and hyphens, can't start or end with a hyphen, and can be up to 63 characters long.</p>
            categories (list[str], optional): <p>An optional ordered list of categories to include in the public identifier, after the domain. You can specify up to 8 categories. Each category can be up to 64 characters long and can contain lowercase letters, digits, periods (.), underscores (_), and hyphens (-).</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the service returns the original association instead of creating a new one.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.dependency_exception.DependencyException: <p>A service that the request depends on returned an error or was unavailable. Retry the request.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_agent_registry_control.types.associate_publisher_request.AssociatePublisherRequest]",
        ) -> OperationResponse[
            "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.associate_publisher

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.associate_publisher.associate_publisher(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.associate_publisher_response

            return capo_agent_registry_control.types.associate_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("AssociatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.associate_publisher_request.AssociatePublisherRequest = {
            "record_arn": record_arn,
            "publisher_arn": publisher_arn,
        }
        if subdomain is not None:
            input_["subdomain"] = subdomain
        if categories is not None:
            input_["categories"] = categories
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


class AsyncAssociationResource:
    def __init__(self, service: AsyncAgentRegistryControlClient) -> None:
        self._service = service

    async def update(
        self,
        *,
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        approval_status: "capo_agent_registry_control.types.association_approval_status.AssociationApprovalStatus",
        approval_status_reason: "capo_agent_registry_control.types.status_reason.StatusReason",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.update_publisher_association_approval_status_response.UpdatePublisherAssociationApprovalStatusResponse":
        """<p>Records a curator's decision, <code>APPROVED</code> or <code>REJECTED</code>, on the publisher association of a registry record. Repeating the decision that the association already has changes nothing. The same <code>approvalStatus</code> with a different <code>approvalStatusReason</code> updates the reason. If you have no access to a publisher association for the registry record, the request fails with <code>AccessDeniedException</code>. The request fails with <code>ConflictException</code> if the association isn't in a status that accepts the decision, such as <code>SUSPENDED</code>, or if it changed while the request was being applied. Get the association again before you decide whether to resubmit.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record whose publisher association you're deciding on.</p>
            approval_status (capo_agent_registry_control.types.association_approval_status.AssociationApprovalStatus): <p>The decision on the association: <code>APPROVED</code> or <code>REJECTED</code>.</p>
            approval_status_reason (str): <p>The reason for the decision. Can be an empty string, and can be up to 255 characters long.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.update_publisher_association_approval_status_response.UpdatePublisherAssociationApprovalStatusResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.update_publisher_association_approval_status

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.update_publisher_association_approval_status.async_update_publisher_association_approval_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.update_publisher_association_approval_status_request

            return capo_agent_registry_control.types.update_publisher_association_approval_status_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdatePublisherAssociationApprovalStatus", redact_input=_redact_input
            ),
        )
        input_: capo_agent_registry_control.types.update_publisher_association_approval_status_request.UpdatePublisherAssociationApprovalStatusRequest = {
            "record_arn": record_arn,
            "approval_status": approval_status,
            "approval_status_reason": approval_status_reason,
        }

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
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> None:
        """<p>Removes the publisher association from a registry record and releases the record's public identifier. Disassociating a registry record that has no association succeeds. If another account created the association, the request fails with <code>AccessDeniedException</code>.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record to disassociate from its publisher.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.disassociate_publisher_request.DisassociatePublisherRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_agent_registry_control._operations.agent_registry_control.disassociate_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.disassociate_publisher.async_disassociate_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DisassociatePublisher")
        )
        input_: capo_agent_registry_control.types.disassociate_publisher_request.DisassociatePublisherRequest = {
            "record_arn": record_arn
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
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        publisher_arn: Optional[
            "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
        ] = None,
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse":
        """<p>Lists the registry record associations that your account created. Specify <code>publisherArn</code> to list only the associations for that publisher, or omit it to list associations across all of your publishers. Results are eventually consistent, so an association that you just created or removed can take a few seconds to appear in or disappear from the list.</p>

        Args:
            publisher_arn (str, optional): <p>The Amazon Resource Name (ARN) of a publisher. If you specify it, only the associations for this publisher are returned.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>The token for the next page of results. Use the value returned in the previous response.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.list_publisher_associations_request.ListPublisherAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_publisher_associations

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.list_publisher_associations.async_list_publisher_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.list_publisher_associations_response.ListPublisherAssociationsResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.list_publisher_associations_response

            return capo_agent_registry_control.types.list_publisher_associations_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListPublisherAssociations", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.list_publisher_associations_request.ListPublisherAssociationsRequest = {}
        if publisher_arn is not None:
            input_["publisher_arn"] = publisher_arn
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

    async def associate_publisher(
        self,
        *,
        record_arn: "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn",
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        subdomain: Optional[
            "capo_agent_registry_control.types.subdomain.Subdomain"
        ] = None,
        categories: Optional[
            "capo_agent_registry_control.types.category_list.CategoryList"
        ] = None,
        client_token: Optional[
            "capo_agent_registry_control.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse":
        """<p>Associates a registry record in Amazon Web Services Agent Registry with a publisher and assigns the record a public identifier under the publisher's verified domain. The registry record must be <code>APPROVED</code>, and the publisher must be <code>ACTIVE</code>. A registry record supports only one publisher association. The new association starts in <code>PENDING_APPROVAL</code>. A curator approves or rejects it by calling <code>UpdatePublisherAssociationApprovalStatus</code>.</p> <p>The request fails with <code>ConflictException</code> in these cases:</p> <ul> <li> <p>The publisher isn't <code>ACTIVE</code>. Call <code>GetPublisher</code> to check its status.</p> </li> <li> <p>The registry record already has an association. To change it, call <code>DisassociatePublisher</code> first.</p> </li> <li> <p>Another registry record already uses the same public identifier. Specify a different <code>subdomain</code> or different <code>categories</code>.</p> </li> </ul> <p>To retry safely, repeat the request with the same <code>clientToken</code>. A retry returns the original association instead of failing.</p> <p>If the publisher has reached its association quota, the request fails with <code>ServiceQuotaExceededException</code>. You can remove an unused association or request a quota increase.</p> <p>If your account doesn't own the registry record, the request fails with <code>AccessDeniedException</code>. Call the operation from the account that owns the registry record.</p> <p>If a service that the request depends on is temporarily unavailable, the request fails with <code>DependencyException</code>. Retry the request.</p>

        Args:
            record_arn (str): <p>The Amazon Resource Name (ARN) of the registry record to associate with the publisher. The registry record must be <code>APPROVED</code>.</p>
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to associate the registry record with. The publisher must be <code>ACTIVE</code>.</p>
            subdomain (str, optional): <p>An optional Domain Name System (DNS) label to place in front of the publisher's domain in the public identifier. For example, <code>agents</code> with the domain <code>example.com</code> produces the authority <code>agents.example.com</code>. If you omit it, the public identifier uses the publisher's domain. The label can contain letters, digits, and hyphens, can't start or end with a hyphen, and can be up to 63 characters long.</p>
            categories (list[str], optional): <p>An optional ordered list of categories to include in the public identifier, after the domain. You can specify up to 8 categories. Each category can be up to 64 characters long and can contain lowercase letters, digits, periods (.), underscores (_), and hyphens (-).</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the service returns the original association instead of creating a new one.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.dependency_exception.DependencyException: <p>A service that the request depends on returned an error or was unavailable. Retry the request.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.associate_publisher_request.AssociatePublisherRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.associate_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.associate_publisher.async_associate_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.associate_publisher_response.AssociatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.associate_publisher_response

            return capo_agent_registry_control.types.associate_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("AssociatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.associate_publisher_request.AssociatePublisherRequest = {
            "record_arn": record_arn,
            "publisher_arn": publisher_arn,
        }
        if subdomain is not None:
            input_["subdomain"] = subdomain
        if categories is not None:
            input_["categories"] = categories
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
