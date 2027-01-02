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
    import capo_agent_registry_control.types.client_token
    import capo_agent_registry_control.types.create_publisher_request
    import capo_agent_registry_control.types.create_publisher_response
    import capo_agent_registry_control.types.delete_publisher_request
    import capo_agent_registry_control.types.get_publisher_request
    import capo_agent_registry_control.types.identifier
    import capo_agent_registry_control.types.list_publishers_request
    import capo_agent_registry_control.types.list_publishers_response
    import capo_agent_registry_control.types.max_results
    import capo_agent_registry_control.types.next_token
    import capo_agent_registry_control.types.publisher
    import capo_agent_registry_control.types.publisher_identifier_arn
    import capo_agent_registry_control.types.publisher_summary
    import capo_agent_registry_control.types.tag_map
    import capo_agent_registry_control.types.validate_publisher_request
    import capo_agent_registry_control.types.validate_publisher_response
    from capo_agent_registry_control._services.agent_registry_control import (
        AgentRegistryControlClient,
        AgentRegistryControlClientConfig,
    )
    from capo_agent_registry_control._services.async_agent_registry_control import (
        AsyncAgentRegistryControlClient,
        AsyncAgentRegistryControlClientConfig,
    )


class PublisherResource:
    def __init__(self, service: AgentRegistryControlClient) -> None:
        self._service = service

    def create(
        self,
        *,
        value: "capo_agent_registry_control.types.identifier.Identifier",
        config_overrides: Optional[AgentRegistryControlClientConfig] = None,
        tags: Optional["capo_agent_registry_control.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_agent_registry_control.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse":
        """<p>Creates a publisher for a domain that you control. With a publisher, you can assign public identifiers under your domain to registry records. The publisher starts in <code>ACTION_REQUIRED</code> and becomes <code>ACTIVE</code> after you complete the <code>domainChallenge</code> in the response.</p> <p>Your account can have one publisher for each domain. Creating a second publisher for the same domain fails with <code>ConflictException</code>, unless the request repeats the original <code>clientToken</code>, which returns the existing publisher. The request also fails with <code>ConflictException</code> if another account has already verified the domain. If your account has reached its publisher quota, the request fails with <code>ServiceQuotaExceededException</code>. You can delete an unused publisher or request a quota increase.</p>

        Args:
            value (capo_agent_registry_control.types.identifier.Identifier): <p>The domain that the publisher represents.</p>
            tags (dict[str, str], optional): <p>The tags to attach to the publisher. Each tag is a key-value pair. You can attach up to 50 tags.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the service returns the existing publisher instead of creating a new one.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_agent_registry_control.types.create_publisher_request.CreatePublisherRequest]",
        ) -> OperationResponse[
            "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.create_publisher

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.create_publisher.create_publisher(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.create_publisher_response

            return capo_agent_registry_control.types.create_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.create_publisher_request.CreatePublisherRequest = {
            "value": value
        }
        if tags is not None:
            input_["tags"] = tags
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
        *,
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.publisher.Publisher":
        """<p>Gets a publisher, including its domain verification status and the Domain Name System (DNS) challenge for its domain. If the publisher ARN is in your account and the publisher doesn't exist, the request fails with <code>ResourceNotFoundException</code>.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to get.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_agent_registry_control.types.get_publisher_request.GetPublisherRequest]",
        ) -> OperationResponse["capo_agent_registry_control.types.publisher.Publisher"]:
            import capo_agent_registry_control._operations.agent_registry_control.get_publisher

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.get_publisher.get_publisher(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.publisher.Publisher",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.publisher

            return capo_agent_registry_control.types.publisher._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetPublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.get_publisher_request.GetPublisherRequest = {
            "publisher_arn": publisher_arn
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
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AgentRegistryControlClientConfig] = None,
    ) -> None:
        """<p>Deletes a publisher. You can't delete a publisher that has registry record associations. Call <code>DisassociatePublisher</code> for each associated registry record first. The request fails with <code>ConflictException</code> while the publisher has associations or while another delete of the publisher is in progress. Association removals can take a few seconds to take effect, so a delete that follows a disassociation can briefly fail with <code>ConflictException</code>. Retry after a short wait. If the publisher ARN is in your account and the publisher doesn't exist, the request fails with <code>ResourceNotFoundException</code>.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to delete.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_agent_registry_control.types.delete_publisher_request.DeletePublisherRequest]",
        ) -> OperationResponse[None]:
            import capo_agent_registry_control._operations.agent_registry_control.delete_publisher

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.delete_publisher.delete_publisher(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeletePublisher")
        )
        input_: capo_agent_registry_control.types.delete_publisher_request.DeletePublisherRequest = {
            "publisher_arn": publisher_arn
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
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.list_publishers_response.ListPublishersResponse":
        """<p>Lists the publishers that your account owns, followed by the <code>ACTIVE</code> publishers that are shared with your account.</p>

        Args:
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
            req: "OperationRequest[capo_agent_registry_control.types.list_publishers_request.ListPublishersRequest]",
        ) -> OperationResponse[
            "capo_agent_registry_control.types.list_publishers_response.ListPublishersResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_publishers

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.list_publishers.list_publishers(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListPublishers")
        )
        input_: capo_agent_registry_control.types.list_publishers_request.ListPublishersRequest = {}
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

    def validate_publisher(
        self,
        *,
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse":
        """<p>Restarts domain verification for a publisher that is <code>FAILED</code> or <code>SUSPENDED</code>. The publisher returns to <code>ACTION_REQUIRED</code> with a new <code>domainChallenge</code>, which the response includes. Update the Domain Name System (DNS) TXT record with the new <code>recordValue</code>. The previous value no longer verifies the domain. The request fails with <code>ConflictException</code> if the publisher is <code>ACTIVE</code>, verification is already in progress (<code>ACTION_REQUIRED</code>), or the publisher is being deleted.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to verify again.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_agent_registry_control.types.validate_publisher_request.ValidatePublisherRequest]",
        ) -> OperationResponse[
            "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.validate_publisher

            output, http_response = (
                capo_agent_registry_control._operations.agent_registry_control.validate_publisher.validate_publisher(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.validate_publisher_response

            return capo_agent_registry_control.types.validate_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ValidatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.validate_publisher_request.ValidatePublisherRequest = {
            "publisher_arn": publisher_arn
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncPublisherResource:
    def __init__(self, service: AsyncAgentRegistryControlClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        value: "capo_agent_registry_control.types.identifier.Identifier",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
        tags: Optional["capo_agent_registry_control.types.tag_map.TagMap"] = None,
        client_token: Optional[
            "capo_agent_registry_control.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse":
        """<p>Creates a publisher for a domain that you control. With a publisher, you can assign public identifiers under your domain to registry records. The publisher starts in <code>ACTION_REQUIRED</code> and becomes <code>ACTIVE</code> after you complete the <code>domainChallenge</code> in the response.</p> <p>Your account can have one publisher for each domain. Creating a second publisher for the same domain fails with <code>ConflictException</code>, unless the request repeats the original <code>clientToken</code>, which returns the existing publisher. The request also fails with <code>ConflictException</code> if another account has already verified the domain. If your account has reached its publisher quota, the request fails with <code>ServiceQuotaExceededException</code>. You can delete an unused publisher or request a quota increase.</p>

        Args:
            value (capo_agent_registry_control.types.identifier.Identifier): <p>The domain that the publisher represents.</p>
            tags (dict[str, str], optional): <p>The tags to attach to the publisher. Each tag is a key-value pair. You can attach up to 50 tags.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the service returns the existing publisher instead of creating a new one.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.create_publisher_request.CreatePublisherRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.create_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.create_publisher.async_create_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.create_publisher_response.CreatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.create_publisher_response

            return capo_agent_registry_control.types.create_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.create_publisher_request.CreatePublisherRequest = {
            "value": value
        }
        if tags is not None:
            input_["tags"] = tags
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
        *,
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.publisher.Publisher":
        """<p>Gets a publisher, including its domain verification status and the Domain Name System (DNS) challenge for its domain. If the publisher ARN is in your account and the publisher doesn't exist, the request fails with <code>ResourceNotFoundException</code>.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to get.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.get_publisher_request.GetPublisherRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.publisher.Publisher"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.get_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.get_publisher.async_get_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.publisher.Publisher",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.publisher

            return capo_agent_registry_control.types.publisher._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetPublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.get_publisher_request.GetPublisherRequest = {
            "publisher_arn": publisher_arn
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
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> None:
        """<p>Deletes a publisher. You can't delete a publisher that has registry record associations. Call <code>DisassociatePublisher</code> for each associated registry record first. The request fails with <code>ConflictException</code> while the publisher has associations or while another delete of the publisher is in progress. Association removals can take a few seconds to take effect, so a delete that follows a disassociation can briefly fail with <code>ConflictException</code>. Retry after a short wait. If the publisher ARN is in your account and the publisher doesn't exist, the request fails with <code>ResourceNotFoundException</code>.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to delete.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.delete_publisher_request.DeletePublisherRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_agent_registry_control._operations.agent_registry_control.delete_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.delete_publisher.async_delete_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeletePublisher")
        )
        input_: capo_agent_registry_control.types.delete_publisher_request.DeletePublisherRequest = {
            "publisher_arn": publisher_arn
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
        max_results: Optional[
            "capo_agent_registry_control.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_agent_registry_control.types.next_token.NextToken"
        ] = None,
    ) -> "capo_agent_registry_control.types.list_publishers_response.ListPublishersResponse":
        """<p>Lists the publishers that your account owns, followed by the <code>ACTIVE</code> publishers that are shared with your account.</p>

        Args:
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
            req: "AsyncOperationRequest[capo_agent_registry_control.types.list_publishers_request.ListPublishersRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.list_publishers_response.ListPublishersResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.list_publishers

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.list_publishers.async_list_publishers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListPublishers")
        )
        input_: capo_agent_registry_control.types.list_publishers_request.ListPublishersRequest = {}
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

    async def validate_publisher(
        self,
        *,
        publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn",
        config_overrides: Optional[AsyncAgentRegistryControlClientConfig] = None,
    ) -> "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse":
        """<p>Restarts domain verification for a publisher that is <code>FAILED</code> or <code>SUSPENDED</code>. The publisher returns to <code>ACTION_REQUIRED</code> with a new <code>domainChallenge</code>, which the response includes. Update the Domain Name System (DNS) TXT record with the new <code>recordValue</code>. The previous value no longer verifies the domain. The request fails with <code>ConflictException</code> if the publisher is <code>ACTIVE</code>, verification is already in progress (<code>ACTION_REQUIRED</code>), or the publisher is being deleted.</p>

        Args:
            publisher_arn (str): <p>The Amazon Resource Name (ARN) of the publisher to verify again.</p>

        Raises:
            capo_agent_registry_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_agent_registry_control.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry_control.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry_control.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry_control.types.validate_publisher_request.ValidatePublisherRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse"
        ]:
            import capo_agent_registry_control._operations.agent_registry_control.validate_publisher

            (
                output,
                http_response,
            ) = await capo_agent_registry_control._operations.agent_registry_control.validate_publisher.async_validate_publisher(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry_control.types.validate_publisher_response.ValidatePublisherResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry_control.types.validate_publisher_response

            return capo_agent_registry_control.types.validate_publisher_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ValidatePublisher", redact_output=_redact_output),
        )
        input_: capo_agent_registry_control.types.validate_publisher_request.ValidatePublisherRequest = {
            "publisher_arn": publisher_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
