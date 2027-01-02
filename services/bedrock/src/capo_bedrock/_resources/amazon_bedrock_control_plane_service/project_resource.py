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
    import capo_bedrock.types.archive_project_request
    import capo_bedrock.types.archive_project_response
    import capo_bedrock.types.create_project_request
    import capo_bedrock.types.create_project_response
    import capo_bedrock.types.get_project_request
    import capo_bedrock.types.get_project_response
    import capo_bedrock.types.list_projects_request
    import capo_bedrock.types.list_projects_response
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.project_data_retention
    import capo_bedrock.types.project_identifier
    import capo_bedrock.types.project_max_results
    import capo_bedrock.types.project_name
    import capo_bedrock.types.project_status
    import capo_bedrock.types.project_summary
    import capo_bedrock.types.tag_list
    import capo_bedrock.types.update_project_request
    import capo_bedrock.types.update_project_response
    from capo_bedrock._services.async_bedrock import (
        AsyncBedrockClient,
        AsyncBedrockClientConfig,
    )
    from capo_bedrock._services.bedrock import BedrockClient, BedrockClientConfig


class ProjectResource:
    def __init__(self, service: BedrockClient) -> None:
        self._service = service

    def archive_project(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.archive_project_response.ArchiveProjectResponse":
        """<p>Archives a project. Archiving is terminal; there is no delete. Archiving an already-archived project succeeds without effect. The default project cannot be archived.</p>

        Args:
            project_identifier (str): <p>The id or ARN of the project to archive.</p>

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
            req: "OperationRequest[capo_bedrock.types.archive_project_request.ArchiveProjectRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.archive_project_response.ArchiveProjectResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.archive_project

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.archive_project.archive_project(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.archive_project_response.ArchiveProjectResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.archive_project_response

            return capo_bedrock.types.archive_project_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ArchiveProject", redact_output=_redact_output),
        )
        input_: capo_bedrock.types.archive_project_request.ArchiveProjectRequest = {
            "project_identifier": project_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def create_project(
        self,
        name: "capo_bedrock.types.project_name.ProjectName",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
        tags: Optional["capo_bedrock.types.tag_list.TagList"] = None,
        data_retention: Optional[
            "capo_bedrock.types.project_data_retention.ProjectDataRetention"
        ] = None,
    ) -> "capo_bedrock.types.create_project_response.CreateProjectResponse":
        """<p>Creates a project: a workload boundary within the account that inference requests can be associated with.</p>

        Args:
            name (str): <p>The display name for the project. Project names do not have to be unique.</p>
            tags (list[capo_bedrock.types.tag.Tag], optional): <p>The tags to associate with the project.</p>
            data_retention (capo_bedrock.types.project_data_retention.ProjectDataRetention, optional): <p>The project's data-retention mode. If you omit this field, Amazon Bedrock sets the mode to <code>inherit</code>. The project then uses the account setting or the model default.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.too_many_tags_exception.TooManyTagsException: <p>The request contains more tags than can be associated with a resource (50 tags per resource). The maximum number of tags includes both existing tags and those included in your current request. </p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.create_project_request.CreateProjectRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.create_project_response.CreateProjectResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.create_project

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.create_project.create_project(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock.types.create_project_request.CreateProjectRequest",
        ) -> dict[str, Any]:
            import capo_bedrock.types.create_project_request

            return capo_bedrock.types.create_project_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_bedrock.types.create_project_response.CreateProjectResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.create_project_response

            return capo_bedrock.types.create_project_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateProject",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.create_project_request.CreateProjectRequest = {
            "name": name
        }
        if tags is not None:
            input_["tags"] = tags
        if data_retention is not None:
            input_["data_retention"] = data_retention

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_project(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_project_response.GetProjectResponse":
        """<p>Retrieves a project.</p>

        Args:
            project_identifier (str): <p>The id or ARN of the project to retrieve.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.get_project_request.GetProjectRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.get_project_response.GetProjectResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_project

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.get_project.get_project(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.get_project_response.GetProjectResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.get_project_response

            return capo_bedrock.types.get_project_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetProject", redact_output=_redact_output),
        )
        input_: capo_bedrock.types.get_project_request.GetProjectRequest = {
            "project_identifier": project_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_projects(
        self,
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
        next_token: Optional[
            "capo_bedrock.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[
            "capo_bedrock.types.project_max_results.ProjectMaxResults"
        ] = None,
        status_filter: Optional[
            "capo_bedrock.types.project_status.ProjectStatus"
        ] = None,
    ) -> "capo_bedrock.types.list_projects_response.ListProjectsResponse":
        """<p>Lists the account's projects. Results are paginated: when the response includes <code>nextToken</code>, pass it in the next request to fetch the following page. Page size is 1-100, default 20. By default every project is returned regardless of status; set <code>statusFilter</code> to list only active or only archived projects.</p>

        Args:
            next_token (str, optional): <p>Continuation token from a previous ListProjects response.</p>
            max_results (int, optional): <p>The maximum number of projects to return in one response, from 1 to 100. The default is 20.</p>
            status_filter (capo_bedrock.types.project_status.ProjectStatus, optional): <p>Returns only the projects in this lifecycle status. When absent, no status filtering is applied and every project is returned. New lifecycle states extend the <code>ProjectStatus</code> enum, and with it this filter, compatibly.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_bedrock.types.list_projects_request.ListProjectsRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.list_projects_response.ListProjectsResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.list_projects

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.list_projects.list_projects(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.list_projects_response.ListProjectsResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.list_projects_response

            return capo_bedrock.types.list_projects_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListProjects", redact_output=_redact_output),
        )
        input_: capo_bedrock.types.list_projects_request.ListProjectsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if status_filter is not None:
            input_["status_filter"] = status_filter

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_project(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[BedrockClientConfig] = None,
        name: Optional["capo_bedrock.types.project_name.ProjectName"] = None,
        data_retention: Optional[
            "capo_bedrock.types.project_data_retention.ProjectDataRetention"
        ] = None,
    ) -> "capo_bedrock.types.update_project_response.UpdateProjectResponse":
        """<p>Updates one mutable project field per call: exactly one of <code>name</code> or <code>dataRetention</code> must be set. The default project and archived projects cannot be updated.</p>

        Args:
            project_identifier (str): <p>The id or ARN of the project to update.</p>
            name (str, optional): <p>The project's new display name. Specify this field only when <code>dataRetention</code> is omitted. Project names do not have to be unique.</p>
            data_retention (capo_bedrock.types.project_data_retention.ProjectDataRetention, optional): <p>The project's new data-retention mode. Must be set on its own.</p>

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
            req: "OperationRequest[capo_bedrock.types.update_project_request.UpdateProjectRequest]",
        ) -> OperationResponse[
            "capo_bedrock.types.update_project_response.UpdateProjectResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.update_project

            output, http_response = (
                capo_bedrock._operations.amazon_bedrock_control_plane_service.update_project.update_project(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock.types.update_project_request.UpdateProjectRequest",
        ) -> dict[str, Any]:
            import capo_bedrock.types.update_project_request

            return capo_bedrock.types.update_project_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_bedrock.types.update_project_response.UpdateProjectResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.update_project_response

            return capo_bedrock.types.update_project_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateProject",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.update_project_request.UpdateProjectRequest = {
            "project_identifier": project_identifier
        }
        if name is not None:
            input_["name"] = name
        if data_retention is not None:
            input_["data_retention"] = data_retention

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncProjectResource:
    def __init__(self, service: AsyncBedrockClient) -> None:
        self._service = service

    async def archive_project(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.archive_project_response.ArchiveProjectResponse":
        """<p>Archives a project. Archiving is terminal; there is no delete. Archiving an already-archived project succeeds without effect. The default project cannot be archived.</p>

        Args:
            project_identifier (str): <p>The id or ARN of the project to archive.</p>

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
            req: "AsyncOperationRequest[capo_bedrock.types.archive_project_request.ArchiveProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.archive_project_response.ArchiveProjectResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.archive_project

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.archive_project.async_archive_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.archive_project_response.ArchiveProjectResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.archive_project_response

            return capo_bedrock.types.archive_project_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ArchiveProject", redact_output=_redact_output),
        )
        input_: capo_bedrock.types.archive_project_request.ArchiveProjectRequest = {
            "project_identifier": project_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_project(
        self,
        name: "capo_bedrock.types.project_name.ProjectName",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
        tags: Optional["capo_bedrock.types.tag_list.TagList"] = None,
        data_retention: Optional[
            "capo_bedrock.types.project_data_retention.ProjectDataRetention"
        ] = None,
    ) -> "capo_bedrock.types.create_project_response.CreateProjectResponse":
        """<p>Creates a project: a workload boundary within the account that inference requests can be associated with.</p>

        Args:
            name (str): <p>The display name for the project. Project names do not have to be unique.</p>
            tags (list[capo_bedrock.types.tag.Tag], optional): <p>The tags to associate with the project.</p>
            data_retention (capo_bedrock.types.project_data_retention.ProjectDataRetention, optional): <p>The project's data-retention mode. If you omit this field, Amazon Bedrock sets the mode to <code>inherit</code>. The project then uses the account setting or the model default.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.conflict_exception.ConflictException: <p>Error occurred because of a conflict while performing an operation.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.too_many_tags_exception.TooManyTagsException: <p>The request contains more tags than can be associated with a resource (50 tags per resource). The maximum number of tags includes both existing tags and those included in your current request. </p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.create_project_request.CreateProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.create_project_response.CreateProjectResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.create_project

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.create_project.async_create_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock.types.create_project_request.CreateProjectRequest",
        ) -> dict[str, Any]:
            import capo_bedrock.types.create_project_request

            return capo_bedrock.types.create_project_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_bedrock.types.create_project_response.CreateProjectResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.create_project_response

            return capo_bedrock.types.create_project_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateProject",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.create_project_request.CreateProjectRequest = {
            "name": name
        }
        if tags is not None:
            input_["tags"] = tags
        if data_retention is not None:
            input_["data_retention"] = data_retention

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_project(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
    ) -> "capo_bedrock.types.get_project_response.GetProjectResponse":
        """<p>Retrieves a project.</p>

        Args:
            project_identifier (str): <p>The id or ARN of the project to retrieve.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.get_project_request.GetProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.get_project_response.GetProjectResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.get_project

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.get_project.async_get_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.get_project_response.GetProjectResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.get_project_response

            return capo_bedrock.types.get_project_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetProject", redact_output=_redact_output),
        )
        input_: capo_bedrock.types.get_project_request.GetProjectRequest = {
            "project_identifier": project_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_projects(
        self,
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
        next_token: Optional[
            "capo_bedrock.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[
            "capo_bedrock.types.project_max_results.ProjectMaxResults"
        ] = None,
        status_filter: Optional[
            "capo_bedrock.types.project_status.ProjectStatus"
        ] = None,
    ) -> "capo_bedrock.types.list_projects_response.ListProjectsResponse":
        """<p>Lists the account's projects. Results are paginated: when the response includes <code>nextToken</code>, pass it in the next request to fetch the following page. Page size is 1-100, default 20. By default every project is returned regardless of status; set <code>statusFilter</code> to list only active or only archived projects.</p>

        Args:
            next_token (str, optional): <p>Continuation token from a previous ListProjects response.</p>
            max_results (int, optional): <p>The maximum number of projects to return in one response, from 1 to 100. The default is 20.</p>
            status_filter (capo_bedrock.types.project_status.ProjectStatus, optional): <p>Returns only the projects in this lifecycle status. When absent, no status filtering is applied and every project is returned. New lifecycle states extend the <code>ProjectStatus</code> enum, and with it this filter, compatibly.</p>

        Raises:
            capo_bedrock.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock.types.list_projects_request.ListProjectsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.list_projects_response.ListProjectsResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.list_projects

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.list_projects.async_list_projects(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock.types.list_projects_response.ListProjectsResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.list_projects_response

            return capo_bedrock.types.list_projects_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListProjects", redact_output=_redact_output),
        )
        input_: capo_bedrock.types.list_projects_request.ListProjectsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if status_filter is not None:
            input_["status_filter"] = status_filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_project(
        self,
        project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockClientConfig] = None,
        name: Optional["capo_bedrock.types.project_name.ProjectName"] = None,
        data_retention: Optional[
            "capo_bedrock.types.project_data_retention.ProjectDataRetention"
        ] = None,
    ) -> "capo_bedrock.types.update_project_response.UpdateProjectResponse":
        """<p>Updates one mutable project field per call: exactly one of <code>name</code> or <code>dataRetention</code> must be set. The default project and archived projects cannot be updated.</p>

        Args:
            project_identifier (str): <p>The id or ARN of the project to update.</p>
            name (str, optional): <p>The project's new display name. Specify this field only when <code>dataRetention</code> is omitted. Project names do not have to be unique.</p>
            data_retention (capo_bedrock.types.project_data_retention.ProjectDataRetention, optional): <p>The project's new data-retention mode. Must be set on its own.</p>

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
            req: "AsyncOperationRequest[capo_bedrock.types.update_project_request.UpdateProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock.types.update_project_response.UpdateProjectResponse"
        ]:
            import capo_bedrock._operations.amazon_bedrock_control_plane_service.update_project

            (
                output,
                http_response,
            ) = await capo_bedrock._operations.amazon_bedrock_control_plane_service.update_project.async_update_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock.types.update_project_request.UpdateProjectRequest",
        ) -> dict[str, Any]:
            import capo_bedrock.types.update_project_request

            return capo_bedrock.types.update_project_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_bedrock.types.update_project_response.UpdateProjectResponse",
        ) -> dict[str, Any]:
            import capo_bedrock.types.update_project_response

            return capo_bedrock.types.update_project_response._redact_sensitive(output)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateProject",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock.types.update_project_request.UpdateProjectRequest = {
            "project_identifier": project_identifier
        }
        if name is not None:
            input_["name"] = name
        if data_retention is not None:
            input_["data_retention"] = data_retention

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
