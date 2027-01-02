from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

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
    import capo_cloudextensions.types.clearable_description_256
    import capo_cloudextensions.types.client_token
    import capo_cloudextensions.types.create_profile_input
    import capo_cloudextensions.types.create_profile_output
    import capo_cloudextensions.types.delete_profile_input
    import capo_cloudextensions.types.description_256
    import capo_cloudextensions.types.extension_defaults
    import capo_cloudextensions.types.get_profile_input
    import capo_cloudextensions.types.get_profile_output
    import capo_cloudextensions.types.identifier
    import capo_cloudextensions.types.list_profiles_input
    import capo_cloudextensions.types.list_profiles_output
    import capo_cloudextensions.types.max_results
    import capo_cloudextensions.types.name
    import capo_cloudextensions.types.next_token
    import capo_cloudextensions.types.profile_summary
    import capo_cloudextensions.types.string_1_32
    import capo_cloudextensions.types.tag_map
    import capo_cloudextensions.types.update_profile_input
    import capo_cloudextensions.types.update_profile_output
    from capo_cloudextensions._services.async_cloud_extensions import (
        AsyncCloudExtensionsClient,
        AsyncCloudExtensionsClientConfig,
    )
    from capo_cloudextensions._services.cloud_extensions import (
        CloudExtensionsClient,
        CloudExtensionsClientConfig,
    )


class Profile:
    def __init__(self, service: CloudExtensionsClient) -> None:
        self._service = service

    def create(
        self,
        *,
        name: "capo_cloudextensions.types.name.Name",
        config_overrides: Optional[CloudExtensionsClientConfig] = None,
        client_token: Optional[
            "capo_cloudextensions.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_cloudextensions.types.description_256.Description_256"
        ] = None,
        extension_defaults: Optional[
            "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
        ] = None,
        tags: Optional["capo_cloudextensions.types.tag_map.TagMap"] = None,
    ) -> "capo_cloudextensions.types.create_profile_output.CreateProfileOutput":
        """Creates a new profile. The profile name must be unique within the account.

        Args:
            name (str): The name of the profile. Must be unique within the account.
            description (str, optional): A human-readable description of the profile's purpose or target environment.
            extension_defaults (capo_cloudextensions.types.extension_defaults.ExtensionDefaults, optional): Default values used by the extensions in this profile. These can be overridden at the profile entry level.
            tags (dict[str, str], optional): Tags to assign to the profile.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would exceed a service quota for the account.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_cloudextensions.types.create_profile_input.CreateProfileInput]",
        ) -> OperationResponse[
            "capo_cloudextensions.types.create_profile_output.CreateProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.create_profile

            output, http_response = (
                capo_cloudextensions._operations.control_plane.create_profile.create_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudextensions.types.create_profile_input.CreateProfileInput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.create_profile_input

            return capo_cloudextensions.types.create_profile_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudextensions.types.create_profile_output.CreateProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.create_profile_output

            return capo_cloudextensions.types.create_profile_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateProfile",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudextensions.types.create_profile_input.CreateProfileInput = {
            "name": name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if extension_defaults is not None:
            input_["extension_defaults"] = extension_defaults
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
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        config_overrides: Optional[CloudExtensionsClientConfig] = None,
    ) -> "capo_cloudextensions.types.get_profile_output.GetProfileOutput":
        """Retrieves a profile by its identifier (id or name).

        Args:
            identifier (str): The identifier (id or name) of the profile.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_cloudextensions.types.get_profile_input.GetProfileInput]",
        ) -> OperationResponse[
            "capo_cloudextensions.types.get_profile_output.GetProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.get_profile

            output, http_response = (
                capo_cloudextensions._operations.control_plane.get_profile.get_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudextensions.types.get_profile_output.GetProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.get_profile_output

            return capo_cloudextensions.types.get_profile_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetProfile", redact_output=_redact_output),
        )
        input_: capo_cloudextensions.types.get_profile_input.GetProfileInput = {
            "identifier": identifier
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
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        config_overrides: Optional[CloudExtensionsClientConfig] = None,
        name: Optional["capo_cloudextensions.types.name.Name"] = None,
        description: Optional[
            "capo_cloudextensions.types.clearable_description_256.ClearableDescription_256"
        ] = None,
        extension_defaults: Optional[
            "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
        ] = None,
    ) -> "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput":
        """Updates a profile's mutable properties. Only provided fields are changed; omitted fields remain unchanged.

        Args:
            identifier (str): The identifier (id or name) of the profile to update.
            name (str, optional): The new name of the profile. Must be unique within the account.
            description (str, optional): A human-readable description of the profile's purpose or target environment. An empty string removes the description.
            extension_defaults (capo_cloudextensions.types.extension_defaults.ExtensionDefaults, optional): Default values used by the extensions in this profile. These can be overridden at the profile entry level.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_cloudextensions.types.update_profile_input.UpdateProfileInput]",
        ) -> OperationResponse[
            "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.update_profile

            output, http_response = (
                capo_cloudextensions._operations.control_plane.update_profile.update_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudextensions.types.update_profile_input.UpdateProfileInput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.update_profile_input

            return capo_cloudextensions.types.update_profile_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.update_profile_output

            return capo_cloudextensions.types.update_profile_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateProfile",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudextensions.types.update_profile_input.UpdateProfileInput = {
            "identifier": identifier
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if extension_defaults is not None:
            input_["extension_defaults"] = extension_defaults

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
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        config_overrides: Optional[CloudExtensionsClientConfig] = None,
    ) -> None:
        """Deletes a profile and its profile entries.

        Args:
            identifier (str): The identifier (id or name) of the profile to delete.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_cloudextensions.types.delete_profile_input.DeleteProfileInput]",
        ) -> OperationResponse[None]:
            import capo_cloudextensions._operations.control_plane.delete_profile

            output, http_response = (
                capo_cloudextensions._operations.control_plane.delete_profile.delete_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProfile")
        )
        input_: capo_cloudextensions.types.delete_profile_input.DeleteProfileInput = {
            "identifier": identifier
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
        config_overrides: Optional[CloudExtensionsClientConfig] = None,
        name: Optional["capo_cloudextensions.types.string_1_32.String_1_32"] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_profiles_output.ListProfilesOutput":
        """Lists profiles in the account, optionally filtered by name.

        Args:
            name (str, optional): Optional filter to match profiles by name.
            max_results (int, optional): The maximum number of profiles to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_cloudextensions.types.list_profiles_input.ListProfilesInput]",
        ) -> OperationResponse[
            "capo_cloudextensions.types.list_profiles_output.ListProfilesOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_profiles

            output, http_response = (
                capo_cloudextensions._operations.control_plane.list_profiles.list_profiles(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProfiles")
        )
        input_: capo_cloudextensions.types.list_profiles_input.ListProfilesInput = {}
        if name is not None:
            input_["name"] = name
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


class AsyncProfile:
    def __init__(self, service: AsyncCloudExtensionsClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        name: "capo_cloudextensions.types.name.Name",
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        client_token: Optional[
            "capo_cloudextensions.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_cloudextensions.types.description_256.Description_256"
        ] = None,
        extension_defaults: Optional[
            "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
        ] = None,
        tags: Optional["capo_cloudextensions.types.tag_map.TagMap"] = None,
    ) -> "capo_cloudextensions.types.create_profile_output.CreateProfileOutput":
        """Creates a new profile. The profile name must be unique within the account.

        Args:
            name (str): The name of the profile. Must be unique within the account.
            description (str, optional): A human-readable description of the profile's purpose or target environment.
            extension_defaults (capo_cloudextensions.types.extension_defaults.ExtensionDefaults, optional): Default values used by the extensions in this profile. These can be overridden at the profile entry level.
            tags (dict[str, str], optional): Tags to assign to the profile.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would exceed a service quota for the account.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.create_profile_input.CreateProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.create_profile_output.CreateProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.create_profile

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.create_profile.async_create_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudextensions.types.create_profile_input.CreateProfileInput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.create_profile_input

            return capo_cloudextensions.types.create_profile_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudextensions.types.create_profile_output.CreateProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.create_profile_output

            return capo_cloudextensions.types.create_profile_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateProfile",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudextensions.types.create_profile_input.CreateProfileInput = {
            "name": name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if extension_defaults is not None:
            input_["extension_defaults"] = extension_defaults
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
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> "capo_cloudextensions.types.get_profile_output.GetProfileOutput":
        """Retrieves a profile by its identifier (id or name).

        Args:
            identifier (str): The identifier (id or name) of the profile.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.get_profile_input.GetProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.get_profile_output.GetProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.get_profile

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.get_profile.async_get_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudextensions.types.get_profile_output.GetProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.get_profile_output

            return capo_cloudextensions.types.get_profile_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetProfile", redact_output=_redact_output),
        )
        input_: capo_cloudextensions.types.get_profile_input.GetProfileInput = {
            "identifier": identifier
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
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        name: Optional["capo_cloudextensions.types.name.Name"] = None,
        description: Optional[
            "capo_cloudextensions.types.clearable_description_256.ClearableDescription_256"
        ] = None,
        extension_defaults: Optional[
            "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
        ] = None,
    ) -> "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput":
        """Updates a profile's mutable properties. Only provided fields are changed; omitted fields remain unchanged.

        Args:
            identifier (str): The identifier (id or name) of the profile to update.
            name (str, optional): The new name of the profile. Must be unique within the account.
            description (str, optional): A human-readable description of the profile's purpose or target environment. An empty string removes the description.
            extension_defaults (capo_cloudextensions.types.extension_defaults.ExtensionDefaults, optional): Default values used by the extensions in this profile. These can be overridden at the profile entry level.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.update_profile_input.UpdateProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.update_profile

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.update_profile.async_update_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudextensions.types.update_profile_input.UpdateProfileInput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.update_profile_input

            return capo_cloudextensions.types.update_profile_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.update_profile_output

            return capo_cloudextensions.types.update_profile_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateProfile",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudextensions.types.update_profile_input.UpdateProfileInput = {
            "identifier": identifier
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if extension_defaults is not None:
            input_["extension_defaults"] = extension_defaults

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
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> None:
        """Deletes a profile and its profile entries.

        Args:
            identifier (str): The identifier (id or name) of the profile to delete.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.delete_profile_input.DeleteProfileInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_cloudextensions._operations.control_plane.delete_profile

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.delete_profile.async_delete_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProfile")
        )
        input_: capo_cloudextensions.types.delete_profile_input.DeleteProfileInput = {
            "identifier": identifier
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
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        name: Optional["capo_cloudextensions.types.string_1_32.String_1_32"] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_profiles_output.ListProfilesOutput":
        """Lists profiles in the account, optionally filtered by name.

        Args:
            name (str, optional): Optional filter to match profiles by name.
            max_results (int, optional): The maximum number of profiles to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.list_profiles_input.ListProfilesInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.list_profiles_output.ListProfilesOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_profiles

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.list_profiles.async_list_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProfiles")
        )
        input_: capo_cloudextensions.types.list_profiles_input.ListProfilesInput = {}
        if name is not None:
            input_["name"] = name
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
