from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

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
    import capo_amplifygen3.types.create_source_upload_request
    import capo_amplifygen3.types.create_source_upload_response
    import capo_amplifygen3.types.delete_source_upload_request
    import capo_amplifygen3.types.get_source_upload_request
    import capo_amplifygen3.types.get_source_upload_response
    import capo_amplifygen3.types.list_source_uploads_request
    import capo_amplifygen3.types.list_source_uploads_response
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.source_upload_id
    import capo_amplifygen3.types.source_upload_summary
    import capo_amplifygen3.types.zip_upload_request
    from capo_amplifygen3._services.amplify_gen3 import (
        AmplifyGen3Client,
        AmplifyGen3ClientConfig,
    )
    from capo_amplifygen3._services.async_amplify_gen3 import (
        AsyncAmplifyGen3Client,
        AsyncAmplifyGen3ClientConfig,
    )


class SourceUpload:
    def __init__(self, service: AmplifyGen3Client) -> None:
        self._service = service

    def create(
        self,
        *,
        zip_upload: "capo_amplifygen3.types.zip_upload_request.ZipUploadRequest",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse":
        """<p>Creates a source upload and returns a presigned URL for uploading application source artifacts from .zip files.</p>

        Args:
            zip_upload (capo_amplifygen3.types.zip_upload_request.ZipUploadRequest): <p>The .zip file to upload as the source.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.create_source_upload_request.CreateSourceUploadRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_source_upload

            output, http_response = (
                capo_amplifygen3._operations.omega.create_source_upload.create_source_upload(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.create_source_upload_response

            return (
                capo_amplifygen3.types.create_source_upload_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateSourceUpload", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.create_source_upload_request.CreateSourceUploadRequest = {
            "zip_upload": zip_upload
        }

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
        source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse":
        """<p>Retrieves a source upload.</p>

        Args:
            source_upload_id (str): <p>The ID of the source upload.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.get_source_upload_request.GetSourceUploadRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_source_upload

            output, http_response = (
                capo_amplifygen3._operations.omega.get_source_upload.get_source_upload(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.get_source_upload_response

            return capo_amplifygen3.types.get_source_upload_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetSourceUpload", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.get_source_upload_request.GetSourceUploadRequest = {
            "source_upload_id": source_upload_id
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
        source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId",
        config_overrides: Optional[AmplifyGen3ClientConfig] = None,
    ) -> None:
        """<p>Deletes a source upload.</p>

        Args:
            source_upload_id (str): <p>The ID of the source upload.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_amplifygen3.types.delete_source_upload_request.DeleteSourceUploadRequest]",
        ) -> OperationResponse[None]:
            import capo_amplifygen3._operations.omega.delete_source_upload

            output, http_response = (
                capo_amplifygen3._operations.omega.delete_source_upload.delete_source_upload(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteSourceUpload")
        )
        input_: capo_amplifygen3.types.delete_source_upload_request.DeleteSourceUploadRequest = {
            "source_upload_id": source_upload_id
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
    ) -> (
        "capo_amplifygen3.types.list_source_uploads_response.ListSourceUploadsResponse"
    ):
        """<p>Returns a list of the source uploads in the account.</p>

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
            req: "OperationRequest[capo_amplifygen3.types.list_source_uploads_request.ListSourceUploadsRequest]",
        ) -> OperationResponse[
            "capo_amplifygen3.types.list_source_uploads_response.ListSourceUploadsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_source_uploads

            output, http_response = (
                capo_amplifygen3._operations.omega.list_source_uploads.list_source_uploads(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListSourceUploads")
        )
        input_: capo_amplifygen3.types.list_source_uploads_request.ListSourceUploadsRequest = {}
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


class AsyncSourceUpload:
    def __init__(self, service: AsyncAmplifyGen3Client) -> None:
        self._service = service

    async def create(
        self,
        *,
        zip_upload: "capo_amplifygen3.types.zip_upload_request.ZipUploadRequest",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse":
        """<p>Creates a source upload and returns a presigned URL for uploading application source artifacts from .zip files.</p>

        Args:
            zip_upload (capo_amplifygen3.types.zip_upload_request.ZipUploadRequest): <p>The .zip file to upload as the source.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_source_upload_request.CreateSourceUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_source_upload

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_source_upload.async_create_source_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.create_source_upload_response

            return (
                capo_amplifygen3.types.create_source_upload_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateSourceUpload", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.create_source_upload_request.CreateSourceUploadRequest = {
            "zip_upload": zip_upload
        }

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
        source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse":
        """<p>Retrieves a source upload.</p>

        Args:
            source_upload_id (str): <p>The ID of the source upload.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_source_upload_request.GetSourceUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_source_upload

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_source_upload.async_get_source_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.get_source_upload_response

            return capo_amplifygen3.types.get_source_upload_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetSourceUpload", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.get_source_upload_request.GetSourceUploadRequest = {
            "source_upload_id": source_upload_id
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
        source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> None:
        """<p>Deletes a source upload.</p>

        Args:
            source_upload_id (str): <p>The ID of the source upload.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_source_upload_request.DeleteSourceUploadRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_amplifygen3._operations.omega.delete_source_upload

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_source_upload.async_delete_source_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteSourceUpload")
        )
        input_: capo_amplifygen3.types.delete_source_upload_request.DeleteSourceUploadRequest = {
            "source_upload_id": source_upload_id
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
    ) -> (
        "capo_amplifygen3.types.list_source_uploads_response.ListSourceUploadsResponse"
    ):
        """<p>Returns a list of the source uploads in the account.</p>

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
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_source_uploads_request.ListSourceUploadsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_source_uploads_response.ListSourceUploadsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_source_uploads

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_source_uploads.async_list_source_uploads(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListSourceUploads")
        )
        input_: capo_amplifygen3.types.list_source_uploads_request.ListSourceUploadsRequest = {}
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
