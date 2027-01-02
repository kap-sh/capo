from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_cloudextensions._auth._signers
import capo_cloudextensions._auth._sigv4
from capo_cloudextensions._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_cloudextensions.types.extension_id
    import capo_cloudextensions.types.extension_summary
    import capo_cloudextensions.types.get_extension_input
    import capo_cloudextensions.types.get_extension_output
    import capo_cloudextensions.types.list_extension_versions_input
    import capo_cloudextensions.types.list_extension_versions_output
    import capo_cloudextensions.types.list_extensions_input
    import capo_cloudextensions.types.list_extensions_output
    import capo_cloudextensions.types.max_results
    import capo_cloudextensions.types.next_token
    import capo_cloudextensions.types.semantic_version
    import capo_cloudextensions.types.semantic_version_selector
    from capo_cloudextensions._services.async_cloud_extensions import (
        AsyncCloudExtensionsClient,
        AsyncCloudExtensionsClientConfig,
    )
    from capo_cloudextensions._services.cloud_extensions import (
        CloudExtensionsClient,
        CloudExtensionsClientConfig,
    )


class Extension:
    def __init__(self, service: CloudExtensionsClient) -> None:
        self._service = service

    def read(
        self,
        *,
        identifier: "capo_cloudextensions.types.extension_id.ExtensionId",
        config_overrides: Optional[CloudExtensionsClientConfig] = None,
        extension_version: Optional[
            "capo_cloudextensions.types.semantic_version.SemanticVersion"
        ] = None,
    ) -> "capo_cloudextensions.types.get_extension_output.GetExtensionOutput":
        """Retrieves a released extension by its id. By default returns the latest version; use the version parameter to retrieve a specific release.

        Args:
            identifier (str): The id of the extension, such as aws:secretsmanager.
            extension_version (str, optional): The version to retrieve. Omit it to retrieve the latest release.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_cloudextensions.types.get_extension_input.GetExtensionInput]",
        ) -> OperationResponse[
            "capo_cloudextensions.types.get_extension_output.GetExtensionOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.get_extension

            output, http_response = (
                capo_cloudextensions._operations.control_plane.get_extension.get_extension(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetExtension")
        )
        input_: capo_cloudextensions.types.get_extension_input.GetExtensionInput = {
            "identifier": identifier
        }
        if extension_version is not None:
            input_["extension_version"] = extension_version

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
        config_overrides: Optional[CloudExtensionsClientConfig] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_extensions_output.ListExtensionsOutput":
        """Lists released extensions. Returns the latest version of each extension.

        Args:
            max_results (int, optional): The maximum number of extensions to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_cloudextensions.types.list_extensions_input.ListExtensionsInput]",
        ) -> OperationResponse[
            "capo_cloudextensions.types.list_extensions_output.ListExtensionsOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_extensions

            output, http_response = (
                capo_cloudextensions._operations.control_plane.list_extensions.list_extensions(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListExtensions")
        )
        input_: capo_cloudextensions.types.list_extensions_input.ListExtensionsInput = {}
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

    def list_extension_versions(
        self,
        *,
        identifier: "capo_cloudextensions.types.extension_id.ExtensionId",
        config_overrides: Optional[CloudExtensionsClientConfig] = None,
        version_selector: Optional[
            "capo_cloudextensions.types.semantic_version_selector.SemanticVersionSelector"
        ] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_extension_versions_output.ListExtensionVersionsOutput":
        """Lists the released versions of an extension, newest first, optionally filtered by a version selector.

        Args:
            identifier (str): The id of the extension whose versions to list.
            version_selector (str, optional): Optional selector that limits the results to matching versions, such as `1.x.x`.
            max_results (int, optional): The maximum number of versions to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_cloudextensions.types.list_extension_versions_input.ListExtensionVersionsInput]",
        ) -> OperationResponse[
            "capo_cloudextensions.types.list_extension_versions_output.ListExtensionVersionsOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_extension_versions

            output, http_response = (
                capo_cloudextensions._operations.control_plane.list_extension_versions.list_extension_versions(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListExtensionVersions")
        )
        input_: capo_cloudextensions.types.list_extension_versions_input.ListExtensionVersionsInput = {
            "identifier": identifier
        }
        if version_selector is not None:
            input_["version_selector"] = version_selector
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


class AsyncExtension:
    def __init__(self, service: AsyncCloudExtensionsClient) -> None:
        self._service = service

    async def read(
        self,
        *,
        identifier: "capo_cloudextensions.types.extension_id.ExtensionId",
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        extension_version: Optional[
            "capo_cloudextensions.types.semantic_version.SemanticVersion"
        ] = None,
    ) -> "capo_cloudextensions.types.get_extension_output.GetExtensionOutput":
        """Retrieves a released extension by its id. By default returns the latest version; use the version parameter to retrieve a specific release.

        Args:
            identifier (str): The id of the extension, such as aws:secretsmanager.
            extension_version (str, optional): The version to retrieve. Omit it to retrieve the latest release.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.get_extension_input.GetExtensionInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.get_extension_output.GetExtensionOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.get_extension

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.get_extension.async_get_extension(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetExtension")
        )
        input_: capo_cloudextensions.types.get_extension_input.GetExtensionInput = {
            "identifier": identifier
        }
        if extension_version is not None:
            input_["extension_version"] = extension_version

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
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_extensions_output.ListExtensionsOutput":
        """Lists released extensions. Returns the latest version of each extension.

        Args:
            max_results (int, optional): The maximum number of extensions to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.list_extensions_input.ListExtensionsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.list_extensions_output.ListExtensionsOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_extensions

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.list_extensions.async_list_extensions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListExtensions")
        )
        input_: capo_cloudextensions.types.list_extensions_input.ListExtensionsInput = {}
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

    async def list_extension_versions(
        self,
        *,
        identifier: "capo_cloudextensions.types.extension_id.ExtensionId",
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        version_selector: Optional[
            "capo_cloudextensions.types.semantic_version_selector.SemanticVersionSelector"
        ] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_extension_versions_output.ListExtensionVersionsOutput":
        """Lists the released versions of an extension, newest first, optionally filtered by a version selector.

        Args:
            identifier (str): The id of the extension whose versions to list.
            version_selector (str, optional): Optional selector that limits the results to matching versions, such as `1.x.x`.
            max_results (int, optional): The maximum number of versions to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.list_extension_versions_input.ListExtensionVersionsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.list_extension_versions_output.ListExtensionVersionsOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_extension_versions

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.list_extension_versions.async_list_extension_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListExtensionVersions")
        )
        input_: capo_cloudextensions.types.list_extension_versions_input.ListExtensionVersionsInput = {
            "identifier": identifier
        }
        if version_selector is not None:
            input_["version_selector"] = version_selector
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
