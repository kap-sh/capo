from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_amplifygen3._auth._signers
import capo_amplifygen3._auth._sigv4
from capo_amplifygen3._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_amplifygen3.types.accept_fork_pull_request_deployment_request
    import capo_amplifygen3.types.accept_fork_pull_request_deployment_response
    import capo_amplifygen3.types.app_backend_request
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.app_source_config_request
    import capo_amplifygen3.types.app_summary
    import capo_amplifygen3.types.app_update_source_config_request
    import capo_amplifygen3.types.app_update_web_config_request
    import capo_amplifygen3.types.app_web_config_request
    import capo_amplifygen3.types.commit_sha
    import capo_amplifygen3.types.create_app_request
    import capo_amplifygen3.types.create_app_response
    import capo_amplifygen3.types.default_environments_configuration
    import capo_amplifygen3.types.delete_app_request
    import capo_amplifygen3.types.delete_app_response
    import capo_amplifygen3.types.delete_backend_from_app_request
    import capo_amplifygen3.types.delete_backend_from_app_response
    import capo_amplifygen3.types.deployment_summary
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.get_app_request
    import capo_amplifygen3.types.get_app_response
    import capo_amplifygen3.types.list_apps_request
    import capo_amplifygen3.types.list_apps_response
    import capo_amplifygen3.types.list_deployments_for_app_request
    import capo_amplifygen3.types.list_deployments_for_app_response
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.pull_request_number
    import capo_amplifygen3.types.resume_backend_request
    import capo_amplifygen3.types.resume_backend_response
    import capo_amplifygen3.types.tag_map
    import capo_amplifygen3.types.update_app_request
    import capo_amplifygen3.types.update_app_response
    from capo_amplifygen3._services.amplify_gen3 import (
        AmplifyGen3Client,
        AmplifyGen3ClientConfig,
    )
    from capo_amplifygen3._services.async_amplify_gen3 import (
        AsyncAmplifyGen3Client,
        AsyncAmplifyGen3ClientConfig,
    )


class App:
    def __init__(self, service: AmplifyGen3Client) -> None:
        self._service = service

    def read(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_app_response.GetAppResponse":
        """<p>Retrieves a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.get_app_request.GetAppRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.get_app_response.GetAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_app

            output, http_response = capo_amplifygen3._operations.omega.get_app.get_app(
                req.options, req.input
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetApp")
        )
        input_: capo_amplifygen3.types.get_app_request.GetAppRequest = {
            "app_name": app_name
        }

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
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        source_config: Optional[
            "capo_amplifygen3.types.app_update_source_config_request.AppUpdateSourceConfigRequest"
        ] = None,
        web: Optional[
            "capo_amplifygen3.types.app_update_web_config_request.AppUpdateWebConfigRequest"
        ] = None,
        backend: Optional[
            "capo_amplifygen3.types.app_backend_request.AppBackendRequest"
        ] = None,
    ) -> "capo_amplifygen3.types.update_app_response.UpdateAppResponse":
        """<p>Updates a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            source_config (capo_amplifygen3.types.app_update_source_config_request.AppUpdateSourceConfigRequest, optional): <p>The source configuration for the app.</p>
            web (capo_amplifygen3.types.app_update_web_config_request.AppUpdateWebConfigRequest, optional): <p>The web hosting settings for the app.</p>
            backend (capo_amplifygen3.types.app_backend_request.AppBackendRequest, optional): <p>The backend settings for the app. Specify this to add a backend to an app that doesn't have one. For an app that already has a backend, you can change only the migrations directory. Omit this to leave the backend unchanged.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.update_app_request.UpdateAppRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.update_app_response.UpdateAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_app

            output, http_response = (
                capo_amplifygen3._operations.omega.update_app.update_app(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateApp")
        )
        input_: capo_amplifygen3.types.update_app_request.UpdateAppRequest = {
            "app_name": app_name
        }
        if source_config is not None:
            input_["source_config"] = source_config
        if web is not None:
            input_["web"] = web
        if backend is not None:
            input_["backend"] = backend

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
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_app_response.DeleteAppResponse":
        """<p>Deletes a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.delete_app_request.DeleteAppRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.delete_app_response.DeleteAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_app

            output, http_response = (
                capo_amplifygen3._operations.omega.delete_app.delete_app(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteApp")
        )
        input_: capo_amplifygen3.types.delete_app_request.DeleteAppRequest = {
            "app_name": app_name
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
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_apps_response.ListAppsResponse":
        """<p>Returns a list of the existing Gen 3 apps.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.list_apps_request.ListAppsRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.list_apps_response.ListAppsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_apps

            output, http_response = (
                capo_amplifygen3._operations.omega.list_apps.list_apps(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListApps")
        )
        input_: capo_amplifygen3.types.list_apps_request.ListAppsRequest = {}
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

    def accept_fork_pull_request_deployment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        commit_sha: "capo_amplifygen3.types.commit_sha.CommitSha",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        pull_request_number: Optional[
            "capo_amplifygen3.types.pull_request_number.PullRequestNumber"
        ] = None,
    ) -> "capo_amplifygen3.types.accept_fork_pull_request_deployment_response.AcceptForkPullRequestDeploymentResponse":
        """<p>Accepts a deployment for a specific commit from a forked-repository pull request. Each commit must be accepted before it can be deployed to a preview environment.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            commit_sha (str): <p>The full commit SHA in the forked-repository pull request to accept.</p>
            pull_request_number (str, optional): <p>The number of the forked-repository pull request.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.accept_fork_pull_request_deployment_request.AcceptForkPullRequestDeploymentRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.accept_fork_pull_request_deployment_response.AcceptForkPullRequestDeploymentResponse"
        ]:
            import capo_amplifygen3._operations.omega.accept_fork_pull_request_deployment

            output, http_response = (
                capo_amplifygen3._operations.omega.accept_fork_pull_request_deployment.accept_fork_pull_request_deployment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("AcceptForkPullRequestDeployment")
        )
        input_: capo_amplifygen3.types.accept_fork_pull_request_deployment_request.AcceptForkPullRequestDeploymentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "commit_sha": commit_sha,
        }
        if pull_request_number is not None:
            input_["pull_request_number"] = pull_request_number

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def create_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        default_environments_configuration: "capo_amplifygen3.types.default_environments_configuration.DefaultEnvironmentsConfiguration",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        source_config: Optional[
            "capo_amplifygen3.types.app_source_config_request.AppSourceConfigRequest"
        ] = None,
        web: Optional[
            "capo_amplifygen3.types.app_web_config_request.AppWebConfigRequest"
        ] = None,
        backend: Optional[
            "capo_amplifygen3.types.app_backend_request.AppBackendRequest"
        ] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
    ) -> "capo_amplifygen3.types.create_app_response.CreateAppResponse":
        """<p>Creates a new Amplify Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            source_config (capo_amplifygen3.types.app_source_config_request.AppSourceConfigRequest, optional): <p>The source repository configuration for the app.</p>
            web (capo_amplifygen3.types.app_web_config_request.AppWebConfigRequest, optional): <p>The web hosting settings for the app.</p>
            backend (capo_amplifygen3.types.app_backend_request.AppBackendRequest, optional): <p>The backend settings for the app. Omit this for a frontend-only app.</p>
            default_environments_configuration (list[capo_amplifygen3.types.default_environment_configuration.DefaultEnvironmentConfiguration]): <p>The settings for the Production and Preview environments that Amplify creates for the app. Specify one entry for each environment.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.create_app_request.CreateAppRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.create_app_response.CreateAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_app

            output, http_response = (
                capo_amplifygen3._operations.omega.create_app.create_app(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateApp")
        )
        input_: capo_amplifygen3.types.create_app_request.CreateAppRequest = {
            "app_name": app_name,
            "default_environments_configuration": default_environments_configuration,
        }
        if source_config is not None:
            input_["source_config"] = source_config
        if web is not None:
            input_["web"] = web
        if backend is not None:
            input_["backend"] = backend
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_backend_from_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_backend_from_app_response.DeleteBackendFromAppResponse":
        """<p>Removes the backend from an app. The app remains as a frontend-only app. The request returns after the backend is detached from the app, and the backend and its branches are deleted asynchronously. This permanently deletes the backend's data. If the app has no backend, the request succeeds.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.delete_backend_from_app_request.DeleteBackendFromAppRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.delete_backend_from_app_response.DeleteBackendFromAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_backend_from_app

            output, http_response = (
                capo_amplifygen3._operations.omega.delete_backend_from_app.delete_backend_from_app(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteBackendFromApp")
        )
        input_: capo_amplifygen3.types.delete_backend_from_app_request.DeleteBackendFromAppRequest = {
            "app_name": app_name
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_deployments_for_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_deployments_for_app_response.ListDeploymentsForAppResponse":
        """<p>Returns a list of the deployments for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.list_deployments_for_app_request.ListDeploymentsForAppRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.list_deployments_for_app_response.ListDeploymentsForAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_deployments_for_app

            output, http_response = (
                capo_amplifygen3._operations.omega.list_deployments_for_app.list_deployments_for_app(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListDeploymentsForApp")
        )
        input_: capo_amplifygen3.types.list_deployments_for_app_request.ListDeploymentsForAppRequest = {
            "app_name": app_name
        }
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

    def resume_backend(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.resume_backend_response.ResumeBackendResponse":
        """<p>Resumes the paused backend of an app by restoring its database from a snapshot. The resume runs asynchronously. Call GetApp until the backend status is READY. You can resume only a backend that is PAUSED or PAUSING. For any other status, the request fails with a ConflictException. The operation isn't idempotent: repeating the request after the backend is RESUMING or READY fails with a ConflictException. A backend that was paused because a database reached its storage limit can't be resumed until the plan covers the size of the database or the database is deleted. A backend that used its plan's monthly allowance can't be resumed until the plan is upgraded or the allowance resets at the start of the next month (UTC). In both cases, the request fails with a ConflictException. If the account already has the maximum number of backends and the resume needs a new backend, the request fails with a ServiceQuotaExceededException.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.resume_backend_request.ResumeBackendRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.resume_backend_response.ResumeBackendResponse"
        ]:
            import capo_amplifygen3._operations.omega.resume_backend

            output, http_response = (
                capo_amplifygen3._operations.omega.resume_backend.resume_backend(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ResumeBackend")
        )
        input_: capo_amplifygen3.types.resume_backend_request.ResumeBackendRequest = {
            "app_name": app_name
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncApp:
    def __init__(self, service: AsyncAmplifyGen3Client) -> None:
        self._service = service

    async def read(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_app_response.GetAppResponse":
        """<p>Retrieves a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_app_request.GetAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_app_response.GetAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_app.async_get_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetApp")
        )
        input_: capo_amplifygen3.types.get_app_request.GetAppRequest = {
            "app_name": app_name
        }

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
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        source_config: Optional[
            "capo_amplifygen3.types.app_update_source_config_request.AppUpdateSourceConfigRequest"
        ] = None,
        web: Optional[
            "capo_amplifygen3.types.app_update_web_config_request.AppUpdateWebConfigRequest"
        ] = None,
        backend: Optional[
            "capo_amplifygen3.types.app_backend_request.AppBackendRequest"
        ] = None,
    ) -> "capo_amplifygen3.types.update_app_response.UpdateAppResponse":
        """<p>Updates a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            source_config (capo_amplifygen3.types.app_update_source_config_request.AppUpdateSourceConfigRequest, optional): <p>The source configuration for the app.</p>
            web (capo_amplifygen3.types.app_update_web_config_request.AppUpdateWebConfigRequest, optional): <p>The web hosting settings for the app.</p>
            backend (capo_amplifygen3.types.app_backend_request.AppBackendRequest, optional): <p>The backend settings for the app. Specify this to add a backend to an app that doesn't have one. For an app that already has a backend, you can change only the migrations directory. Omit this to leave the backend unchanged.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_app_request.UpdateAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_app_response.UpdateAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_app.async_update_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateApp")
        )
        input_: capo_amplifygen3.types.update_app_request.UpdateAppRequest = {
            "app_name": app_name
        }
        if source_config is not None:
            input_["source_config"] = source_config
        if web is not None:
            input_["web"] = web
        if backend is not None:
            input_["backend"] = backend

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
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_app_response.DeleteAppResponse":
        """<p>Deletes a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_app_request.DeleteAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_app_response.DeleteAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_app.async_delete_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteApp")
        )
        input_: capo_amplifygen3.types.delete_app_request.DeleteAppRequest = {
            "app_name": app_name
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
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_apps_response.ListAppsResponse":
        """<p>Returns a list of the existing Gen 3 apps.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_apps_request.ListAppsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_apps_response.ListAppsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_apps

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_apps.async_list_apps(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListApps")
        )
        input_: capo_amplifygen3.types.list_apps_request.ListAppsRequest = {}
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

    async def accept_fork_pull_request_deployment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        commit_sha: "capo_amplifygen3.types.commit_sha.CommitSha",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        pull_request_number: Optional[
            "capo_amplifygen3.types.pull_request_number.PullRequestNumber"
        ] = None,
    ) -> "capo_amplifygen3.types.accept_fork_pull_request_deployment_response.AcceptForkPullRequestDeploymentResponse":
        """<p>Accepts a deployment for a specific commit from a forked-repository pull request. Each commit must be accepted before it can be deployed to a preview environment.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            commit_sha (str): <p>The full commit SHA in the forked-repository pull request to accept.</p>
            pull_request_number (str, optional): <p>The number of the forked-repository pull request.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.accept_fork_pull_request_deployment_request.AcceptForkPullRequestDeploymentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.accept_fork_pull_request_deployment_response.AcceptForkPullRequestDeploymentResponse"
        ]:
            import capo_amplifygen3._operations.omega.accept_fork_pull_request_deployment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.accept_fork_pull_request_deployment.async_accept_fork_pull_request_deployment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("AcceptForkPullRequestDeployment")
        )
        input_: capo_amplifygen3.types.accept_fork_pull_request_deployment_request.AcceptForkPullRequestDeploymentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "commit_sha": commit_sha,
        }
        if pull_request_number is not None:
            input_["pull_request_number"] = pull_request_number

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        default_environments_configuration: "capo_amplifygen3.types.default_environments_configuration.DefaultEnvironmentsConfiguration",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        source_config: Optional[
            "capo_amplifygen3.types.app_source_config_request.AppSourceConfigRequest"
        ] = None,
        web: Optional[
            "capo_amplifygen3.types.app_web_config_request.AppWebConfigRequest"
        ] = None,
        backend: Optional[
            "capo_amplifygen3.types.app_backend_request.AppBackendRequest"
        ] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
    ) -> "capo_amplifygen3.types.create_app_response.CreateAppResponse":
        """<p>Creates a new Amplify Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            source_config (capo_amplifygen3.types.app_source_config_request.AppSourceConfigRequest, optional): <p>The source repository configuration for the app.</p>
            web (capo_amplifygen3.types.app_web_config_request.AppWebConfigRequest, optional): <p>The web hosting settings for the app.</p>
            backend (capo_amplifygen3.types.app_backend_request.AppBackendRequest, optional): <p>The backend settings for the app. Omit this for a frontend-only app.</p>
            default_environments_configuration (list[capo_amplifygen3.types.default_environment_configuration.DefaultEnvironmentConfiguration]): <p>The settings for the Production and Preview environments that Amplify creates for the app. Specify one entry for each environment.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_app_request.CreateAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_app_response.CreateAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_app.async_create_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateApp")
        )
        input_: capo_amplifygen3.types.create_app_request.CreateAppRequest = {
            "app_name": app_name,
            "default_environments_configuration": default_environments_configuration,
        }
        if source_config is not None:
            input_["source_config"] = source_config
        if web is not None:
            input_["web"] = web
        if backend is not None:
            input_["backend"] = backend
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_backend_from_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_backend_from_app_response.DeleteBackendFromAppResponse":
        """<p>Removes the backend from an app. The app remains as a frontend-only app. The request returns after the backend is detached from the app, and the backend and its branches are deleted asynchronously. This permanently deletes the backend's data. If the app has no backend, the request succeeds.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_backend_from_app_request.DeleteBackendFromAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_backend_from_app_response.DeleteBackendFromAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_backend_from_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_backend_from_app.async_delete_backend_from_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteBackendFromApp")
        )
        input_: capo_amplifygen3.types.delete_backend_from_app_request.DeleteBackendFromAppRequest = {
            "app_name": app_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_deployments_for_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_deployments_for_app_response.ListDeploymentsForAppResponse":
        """<p>Returns a list of the deployments for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_deployments_for_app_request.ListDeploymentsForAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_deployments_for_app_response.ListDeploymentsForAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_deployments_for_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_deployments_for_app.async_list_deployments_for_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListDeploymentsForApp")
        )
        input_: capo_amplifygen3.types.list_deployments_for_app_request.ListDeploymentsForAppRequest = {
            "app_name": app_name
        }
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

    async def resume_backend(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.resume_backend_response.ResumeBackendResponse":
        """<p>Resumes the paused backend of an app by restoring its database from a snapshot. The resume runs asynchronously. Call GetApp until the backend status is READY. You can resume only a backend that is PAUSED or PAUSING. For any other status, the request fails with a ConflictException. The operation isn't idempotent: repeating the request after the backend is RESUMING or READY fails with a ConflictException. A backend that was paused because a database reached its storage limit can't be resumed until the plan covers the size of the database or the database is deleted. A backend that used its plan's monthly allowance can't be resumed until the plan is upgraded or the allowance resets at the start of the next month (UTC). In both cases, the request fails with a ConflictException. If the account already has the maximum number of backends and the resume needs a new backend, the request fails with a ServiceQuotaExceededException.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.resume_backend_request.ResumeBackendRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.resume_backend_response.ResumeBackendResponse"
        ]:
            import capo_amplifygen3._operations.omega.resume_backend

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.resume_backend.async_resume_backend(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ResumeBackend")
        )
        input_: capo_amplifygen3.types.resume_backend_request.ResumeBackendRequest = {
            "app_name": app_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
