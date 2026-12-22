from __future__ import annotations

import uuid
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
    import capo_endusermessaging.types.brand_profile_attribute_category
    import capo_endusermessaging.types.brand_profile_attribute_description
    import capo_endusermessaging.types.brand_profile_attribute_input_list
    import capo_endusermessaging.types.brand_profile_attribute_name
    import capo_endusermessaging.types.brand_profile_attribute_summary
    import capo_endusermessaging.types.brand_profile_attribute_value
    import capo_endusermessaging.types.brand_profile_id_or_arn
    import capo_endusermessaging.types.brand_profile_info
    import capo_endusermessaging.types.brand_profile_name
    import capo_endusermessaging.types.client_token
    import capo_endusermessaging.types.create_brand_profile_attributes_input
    import capo_endusermessaging.types.create_brand_profile_attributes_output
    import capo_endusermessaging.types.create_brand_profile_from_registration_input
    import capo_endusermessaging.types.create_brand_profile_from_registration_output
    import capo_endusermessaging.types.create_brand_profile_input
    import capo_endusermessaging.types.create_brand_profile_output
    import capo_endusermessaging.types.create_registrations_from_brand_profile_input
    import capo_endusermessaging.types.create_registrations_from_brand_profile_output
    import capo_endusermessaging.types.delete_brand_profile_attribute_input
    import capo_endusermessaging.types.delete_brand_profile_attribute_output
    import capo_endusermessaging.types.delete_brand_profile_input
    import capo_endusermessaging.types.delete_brand_profile_output
    import capo_endusermessaging.types.get_brand_profile_attribute_input
    import capo_endusermessaging.types.get_brand_profile_attribute_output
    import capo_endusermessaging.types.get_brand_profile_input
    import capo_endusermessaging.types.get_brand_profile_output
    import capo_endusermessaging.types.list_brand_profile_attributes_input
    import capo_endusermessaging.types.list_brand_profile_attributes_output
    import capo_endusermessaging.types.list_brand_profiles_input
    import capo_endusermessaging.types.list_brand_profiles_output
    import capo_endusermessaging.types.list_registrations_from_brand_profile_input
    import capo_endusermessaging.types.list_registrations_from_brand_profile_output
    import capo_endusermessaging.types.max_results
    import capo_endusermessaging.types.next_token
    import capo_endusermessaging.types.on_attribute_conflict
    import capo_endusermessaging.types.registration_association_summary
    import capo_endusermessaging.types.registration_id_list
    import capo_endusermessaging.types.registration_id_or_arn
    import capo_endusermessaging.types.registration_type_list
    import capo_endusermessaging.types.tag_list
    import capo_endusermessaging.types.update_brand_profile_attribute_input
    import capo_endusermessaging.types.update_brand_profile_attribute_output
    import capo_endusermessaging.types.update_brand_profile_from_registration_input
    import capo_endusermessaging.types.update_brand_profile_from_registration_output
    import capo_endusermessaging.types.update_brand_profile_input
    import capo_endusermessaging.types.update_brand_profile_output
    import capo_endusermessaging.types.update_registrations_from_brand_profile_input
    import capo_endusermessaging.types.update_registrations_from_brand_profile_output
    from capo_endusermessaging._services.async_end_user_messaging import (
        AsyncEndUserMessagingClient,
        AsyncEndUserMessagingClientConfig,
    )
    from capo_endusermessaging._services.end_user_messaging import (
        EndUserMessagingClient,
        EndUserMessagingClientConfig,
    )


class BrandProfileResource:
    def __init__(self, service: EndUserMessagingClient) -> None:
        self._service = service

    def create(
        self,
        brand_profile_name: "capo_endusermessaging.types.brand_profile_name.BrandProfileName",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_output.CreateBrandProfileOutput":
        """<p>Creates a brand profile. A brand profile is a lightweight container that holds your brand identity information as flexible attributes. After you create a brand profile, use the CreateBrandProfileAttributes operation to add company information, addresses, compliance documents, and logos.</p>

        Args:
            brand_profile_name (str): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a brand profile

            >>> client.create(brand_profile_name='AcmeCorp', deletion_protection_enabled=True)
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.create_brand_profile_output.CreateBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.create_brand_profile.create_brand_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_input

            return (
                capo_endusermessaging.types.create_brand_profile_input.redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("CreateBrandProfile", redact_input=_redact_input),
        )
        input_: capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput = {
            "brand_profile_name": brand_profile_name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled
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
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_brand_profile_output.GetBrandProfileOutput":
        """<p>Retrieves the metadata for a brand profile, including its name, status, deletion protection setting, and timestamps. To retrieve the attributes of the profile, use the ListBrandProfileAttributes operation.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a brand profile

            >>> client.read(brand_profile_id='bp-abc12345678901234')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.get_brand_profile_input.GetBrandProfileInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.get_brand_profile_output.GetBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_brand_profile

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.get_brand_profile.get_brand_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("GetBrandProfile")
        )
        input_: capo_endusermessaging.types.get_brand_profile_input.GetBrandProfileInput = {
            "brand_profile_id": brand_profile_id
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
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        brand_profile_name: Optional[
            "capo_endusermessaging.types.brand_profile_name.BrandProfileName"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_output.UpdateBrandProfileOutput":
        """<p>Updates the name or the deletion protection setting of a brand profile. To change the information that is stored in the profile, use the brand profile attribute operations.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            brand_profile_name (str, optional): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile name

            >>> client.update(brand_profile_id='bp-abc12345678901234', brand_profile_name='AcmeCorpUpdated', deletion_protection_enabled=False)
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.update_brand_profile_input.UpdateBrandProfileInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.update_brand_profile_output.UpdateBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.update_brand_profile.update_brand_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("UpdateBrandProfile")
        )
        input_: capo_endusermessaging.types.update_brand_profile_input.UpdateBrandProfileInput = {
            "brand_profile_id": brand_profile_id
        }
        if brand_profile_name is not None:
            input_["brand_profile_name"] = brand_profile_name
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_brand_profile_output.DeleteBrandProfileOutput":
        """<p>Deletes a brand profile. This operation also deletes the attributes of the profile and any associated media. The request fails if deletion protection is enabled for the profile.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a brand profile

            >>> client.delete(brand_profile_id='bp-abc12345678901234')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.delete_brand_profile_input.DeleteBrandProfileInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.delete_brand_profile_output.DeleteBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_brand_profile

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.delete_brand_profile.delete_brand_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("DeleteBrandProfile")
        )
        input_: capo_endusermessaging.types.delete_brand_profile_input.DeleteBrandProfileInput = {
            "brand_profile_id": brand_profile_id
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
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
    ) -> (
        "capo_endusermessaging.types.list_brand_profiles_output.ListBrandProfilesOutput"
    ):
        """<p>Retrieves a paginated list of the brand profiles in your account. Use the nextToken parameter to retrieve additional results.</p>

        Args:
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List brand profiles

            >>> client.list(max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.list_brand_profiles_input.ListBrandProfilesInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.list_brand_profiles_output.ListBrandProfilesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_brand_profiles

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.list_brand_profiles.list_brand_profiles(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("ListBrandProfiles")
        )
        input_: capo_endusermessaging.types.list_brand_profiles_input.ListBrandProfilesInput = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def create_brand_profile_attributes(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attributes: "capo_endusermessaging.types.brand_profile_attribute_input_list.BrandProfileAttributeInputList",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput":
        """<p>Creates up to 10 attributes for a brand profile in a single request. For attributes of type IMAGE or DOCUMENT, the response includes a presigned Amazon S3 URL that you use to upload the media. This operation is atomic: either all of the attributes are created, or none of them are.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attributes (list[capo_endusermessaging.types.brand_profile_attribute_input.BrandProfileAttributeInput]): <p>The brand profile attributes.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a text attribute on a brand profile

            >>> client.create_brand_profile_attributes(brand_profile_id='bp-abc12345678901234', attributes=[{'attributeName': 'SupportEmail', 'attributeType': 'TEXT', 'attributeValue': 'support@example.com', 'category': 'CONTACT'}])
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile_attributes

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.create_brand_profile_attributes.create_brand_profile_attributes(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_attributes_input

            return capo_endusermessaging.types.create_brand_profile_attributes_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_attributes_output

            return capo_endusermessaging.types.create_brand_profile_attributes_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "CreateBrandProfileAttributes",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput = {
            "brand_profile_id": brand_profile_id,
            "attributes": attributes,
        }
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

    def create_registrations_from_brand_profile(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_types: "capo_endusermessaging.types.registration_type_list.RegistrationTypeList",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_registrations_from_brand_profile_output.CreateRegistrationsFromBrandProfileOutput":
        """<p>Creates one or more registrations in the DRAFT state and prefills their fields from the attributes of a brand profile. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_types (list[str]): <p>The registration types to create, for example US_TOLL_FREE_REGISTRATION or SENDER_ID.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create draft registrations from a brand profile

            >>> client.create_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', registration_types=['US_TOLL_FREE_REGISTRATION'], smart_match=True)
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.create_registrations_from_brand_profile_output.CreateRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_registrations_from_brand_profile

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.create_registrations_from_brand_profile.create_registrations_from_brand_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_registrations_from_brand_profile_input

            return capo_endusermessaging.types.create_registrations_from_brand_profile_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "CreateRegistrationsFromBrandProfile", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id,
            "registration_types": registration_types,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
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

    def delete_brand_profile_attribute(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput":
        """<p>Deletes a brand profile attribute. If the attribute stores media, this operation also deletes the associated media.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a brand profile attribute

            >>> client.delete_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_brand_profile_attribute

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.delete_brand_profile_attribute.delete_brand_profile_attribute(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.delete_brand_profile_attribute_input

            return capo_endusermessaging.types.delete_brand_profile_attribute_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.delete_brand_profile_attribute_output

            return capo_endusermessaging.types.delete_brand_profile_attribute_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "DeleteBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_brand_profile_attribute(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput":
        """<p>Retrieves a single brand profile attribute.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a brand profile attribute

            >>> client.get_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_brand_profile_attribute

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.get_brand_profile_attribute.get_brand_profile_attribute(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_brand_profile_attribute_input

            return capo_endusermessaging.types.get_brand_profile_attribute_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_brand_profile_attribute_output

            return capo_endusermessaging.types.get_brand_profile_attribute_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "GetBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_brand_profile_attributes(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput":
        """<p>Retrieves a paginated list of the attributes for a brand profile.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List brand profile attributes

            >>> client.list_brand_profile_attributes(brand_profile_id='bp-abc12345678901234', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.list_brand_profile_attributes_input.ListBrandProfileAttributesInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_brand_profile_attributes

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.list_brand_profile_attributes.list_brand_profile_attributes(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_brand_profile_attributes_output

            return capo_endusermessaging.types.list_brand_profile_attributes_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "ListBrandProfileAttributes", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.list_brand_profile_attributes_input.ListBrandProfileAttributesInput = {
            "brand_profile_id": brand_profile_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_registrations_from_brand_profile(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
    ) -> "capo_endusermessaging.types.list_registrations_from_brand_profile_output.ListRegistrationsFromBrandProfileOutput":
        """<p>Retrieves a paginated list of the registrations that were created from a brand profile through the synchronization operations.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List registrations created from a brand profile

            >>> client.list_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.list_registrations_from_brand_profile_input.ListRegistrationsFromBrandProfileInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.list_registrations_from_brand_profile_output.ListRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_registrations_from_brand_profile

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.list_registrations_from_brand_profile.list_registrations_from_brand_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("ListRegistrationsFromBrandProfile")
        )
        input_: capo_endusermessaging.types.list_registrations_from_brand_profile_input.ListRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id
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

    def update_brand_profile_attribute(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        attribute_value: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_value.BrandProfileAttributeValue"
        ] = None,
        attachment_body: Optional[bytes] = None,
        description: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_description.BrandProfileAttributeDescription"
        ] = None,
        category: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_category.BrandProfileAttributeCategory"
        ] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput":
        """<p>Updates the value, description, or category of an existing brand profile attribute.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>
            attribute_value (str, optional): <p>The text value of the attribute. This value applies to attributes of type TEXT.</p>
            attachment_body (bytes, optional): <p>The binary content for an attribute of type IMAGE or DOCUMENT. The content is base64-encoded when it is sent over the wire.</p>
            description (str, optional): <p>A description of the attribute.</p>
            category (str, optional): <p>The category of the attribute.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile attribute value

            >>> client.update_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail', attribute_value='help@example.com', category='CONTACT')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile_attribute

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.update_brand_profile_attribute.update_brand_profile_attribute(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_attribute_input

            return capo_endusermessaging.types.update_brand_profile_attribute_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_attribute_output

            return capo_endusermessaging.types.update_brand_profile_attribute_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }
        if attribute_value is not None:
            input_["attribute_value"] = attribute_value
        if attachment_body is not None:
            input_["attachment_body"] = attachment_body
        if description is not None:
            input_["description"] = description
        if category is not None:
            input_["category"] = category

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_brand_profile_from_registration(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_id: "capo_endusermessaging.types.registration_id_or_arn.RegistrationIdOrArn",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        on_attribute_conflict: Optional[
            "capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict"
        ] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_from_registration_output.UpdateBrandProfileFromRegistrationOutput":
        """<p>Imports or refreshes the attributes of an existing brand profile from an existing registration. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_id (str): <p>The identifier or Amazon Resource Name (ARN) of the registration to import attributes from.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            on_attribute_conflict (capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict, optional): <p>Specifies how the service resolves an attribute that already exists. REPLACE overwrites the existing value with the incoming value. PRESERVE keeps the existing value.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile from a registration

            >>> client.update_brand_profile_from_registration(brand_profile_id='bp-abc12345678901234', registration_id='reg-abc12345678901234', smart_match=True, on_attribute_conflict='REPLACE')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.update_brand_profile_from_registration_output.UpdateBrandProfileFromRegistrationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile_from_registration

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.update_brand_profile_from_registration.update_brand_profile_from_registration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_from_registration_input

            return capo_endusermessaging.types.update_brand_profile_from_registration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBrandProfileFromRegistration", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput = {
            "brand_profile_id": brand_profile_id,
            "registration_id": registration_id,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
        if on_attribute_conflict is not None:
            input_["on_attribute_conflict"] = on_attribute_conflict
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

    def update_registrations_from_brand_profile(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_ids: "capo_endusermessaging.types.registration_id_list.RegistrationIdList",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        on_attribute_conflict: Optional[
            "capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict"
        ] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.update_registrations_from_brand_profile_output.UpdateRegistrationsFromBrandProfileOutput":
        """<p>Repushes the attributes of a brand profile into existing DRAFT registrations. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_ids (list[str]): <p>The identifiers of the registrations.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            on_attribute_conflict (capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict, optional): <p>Specifies how the service resolves an attribute that already exists. REPLACE overwrites the existing value with the incoming value. PRESERVE keeps the existing value.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update registrations from a brand profile

            >>> client.update_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', registration_ids=['reg-abc12345678901234'], smart_match=True, on_attribute_conflict='PRESERVE')
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.update_registrations_from_brand_profile_output.UpdateRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_registrations_from_brand_profile

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.update_registrations_from_brand_profile.update_registrations_from_brand_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_registrations_from_brand_profile_input

            return capo_endusermessaging.types.update_registrations_from_brand_profile_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateRegistrationsFromBrandProfile", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id,
            "registration_ids": registration_ids,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
        if on_attribute_conflict is not None:
            input_["on_attribute_conflict"] = on_attribute_conflict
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

    def create_brand_profile_from_registration(
        self,
        registration_id: "capo_endusermessaging.types.registration_id_or_arn.RegistrationIdOrArn",
        brand_profile_name: "capo_endusermessaging.types.brand_profile_name.BrandProfileName",
        *,
        config_overrides: Optional[EndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_from_registration_output.CreateBrandProfileFromRegistrationOutput":
        """<p>Creates a brand profile and populates its attributes from an existing registration. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            registration_id (str): <p>The identifier or Amazon Resource Name (ARN) of the registration to populate the brand profile from.</p>
            brand_profile_name (str): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a brand profile from a registration

            >>> client.create_brand_profile_from_registration(registration_id='reg-abc12345678901234', brand_profile_name='AcmeCorp', smart_match=True)
        """

        def _handler(
            req: "OperationRequest[capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput]",
        ) -> OperationResponse[
            "capo_endusermessaging.types.create_brand_profile_from_registration_output.CreateBrandProfileFromRegistrationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile_from_registration

            output, http_response = (
                capo_endusermessaging._operations.end_user_messaging.create_brand_profile_from_registration.create_brand_profile_from_registration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_from_registration_input

            return capo_endusermessaging.types.create_brand_profile_from_registration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "CreateBrandProfileFromRegistration", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput = {
            "registration_id": registration_id,
            "brand_profile_name": brand_profile_name,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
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


class AsyncBrandProfileResource:
    def __init__(self, service: AsyncEndUserMessagingClient) -> None:
        self._service = service

    async def create(
        self,
        brand_profile_name: "capo_endusermessaging.types.brand_profile_name.BrandProfileName",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_output.CreateBrandProfileOutput":
        """<p>Creates a brand profile. A brand profile is a lightweight container that holds your brand identity information as flexible attributes. After you create a brand profile, use the CreateBrandProfileAttributes operation to add company information, addresses, compliance documents, and logos.</p>

        Args:
            brand_profile_name (str): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a brand profile

            >>> await client.create(brand_profile_name='AcmeCorp', deletion_protection_enabled=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_brand_profile_output.CreateBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_brand_profile.async_create_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_input

            return (
                capo_endusermessaging.types.create_brand_profile_input.redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging("CreateBrandProfile", redact_input=_redact_input),
        )
        input_: capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput = {
            "brand_profile_name": brand_profile_name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled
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
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_brand_profile_output.GetBrandProfileOutput":
        """<p>Retrieves the metadata for a brand profile, including its name, status, deletion protection setting, and timestamps. To retrieve the attributes of the profile, use the ListBrandProfileAttributes operation.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a brand profile

            >>> await client.read(brand_profile_id='bp-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_brand_profile_input.GetBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_brand_profile_output.GetBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_brand_profile.async_get_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("GetBrandProfile")
        )
        input_: capo_endusermessaging.types.get_brand_profile_input.GetBrandProfileInput = {
            "brand_profile_id": brand_profile_id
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
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        brand_profile_name: Optional[
            "capo_endusermessaging.types.brand_profile_name.BrandProfileName"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_output.UpdateBrandProfileOutput":
        """<p>Updates the name or the deletion protection setting of a brand profile. To change the information that is stored in the profile, use the brand profile attribute operations.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            brand_profile_name (str, optional): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile name

            >>> await client.update(brand_profile_id='bp-abc12345678901234', brand_profile_name='AcmeCorpUpdated', deletion_protection_enabled=False)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_brand_profile_input.UpdateBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_brand_profile_output.UpdateBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_brand_profile.async_update_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("UpdateBrandProfile")
        )
        input_: capo_endusermessaging.types.update_brand_profile_input.UpdateBrandProfileInput = {
            "brand_profile_id": brand_profile_id
        }
        if brand_profile_name is not None:
            input_["brand_profile_name"] = brand_profile_name
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_brand_profile_output.DeleteBrandProfileOutput":
        """<p>Deletes a brand profile. This operation also deletes the attributes of the profile and any associated media. The request fails if deletion protection is enabled for the profile.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a brand profile

            >>> await client.delete(brand_profile_id='bp-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.delete_brand_profile_input.DeleteBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.delete_brand_profile_output.DeleteBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.delete_brand_profile.async_delete_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("DeleteBrandProfile")
        )
        input_: capo_endusermessaging.types.delete_brand_profile_input.DeleteBrandProfileInput = {
            "brand_profile_id": brand_profile_id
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
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
    ) -> (
        "capo_endusermessaging.types.list_brand_profiles_output.ListBrandProfilesOutput"
    ):
        """<p>Retrieves a paginated list of the brand profiles in your account. Use the nextToken parameter to retrieve additional results.</p>

        Args:
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List brand profiles

            >>> await client.list(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_brand_profiles_input.ListBrandProfilesInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_brand_profiles_output.ListBrandProfilesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_brand_profiles

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_brand_profiles.async_list_brand_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("ListBrandProfiles")
        )
        input_: capo_endusermessaging.types.list_brand_profiles_input.ListBrandProfilesInput = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_brand_profile_attributes(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attributes: "capo_endusermessaging.types.brand_profile_attribute_input_list.BrandProfileAttributeInputList",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput":
        """<p>Creates up to 10 attributes for a brand profile in a single request. For attributes of type IMAGE or DOCUMENT, the response includes a presigned Amazon S3 URL that you use to upload the media. This operation is atomic: either all of the attributes are created, or none of them are.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attributes (list[capo_endusermessaging.types.brand_profile_attribute_input.BrandProfileAttributeInput]): <p>The brand profile attributes.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a text attribute on a brand profile

            >>> await client.create_brand_profile_attributes(brand_profile_id='bp-abc12345678901234', attributes=[{'attributeName': 'SupportEmail', 'attributeType': 'TEXT', 'attributeValue': 'support@example.com', 'category': 'CONTACT'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile_attributes

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_brand_profile_attributes.async_create_brand_profile_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_attributes_input

            return capo_endusermessaging.types.create_brand_profile_attributes_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_attributes_output

            return capo_endusermessaging.types.create_brand_profile_attributes_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "CreateBrandProfileAttributes",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput = {
            "brand_profile_id": brand_profile_id,
            "attributes": attributes,
        }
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

    async def create_registrations_from_brand_profile(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_types: "capo_endusermessaging.types.registration_type_list.RegistrationTypeList",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_registrations_from_brand_profile_output.CreateRegistrationsFromBrandProfileOutput":
        """<p>Creates one or more registrations in the DRAFT state and prefills their fields from the attributes of a brand profile. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_types (list[str]): <p>The registration types to create, for example US_TOLL_FREE_REGISTRATION or SENDER_ID.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create draft registrations from a brand profile

            >>> await client.create_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', registration_types=['US_TOLL_FREE_REGISTRATION'], smart_match=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_registrations_from_brand_profile_output.CreateRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_registrations_from_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_registrations_from_brand_profile.async_create_registrations_from_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_registrations_from_brand_profile_input

            return capo_endusermessaging.types.create_registrations_from_brand_profile_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "CreateRegistrationsFromBrandProfile", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id,
            "registration_types": registration_types,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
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

    async def delete_brand_profile_attribute(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput":
        """<p>Deletes a brand profile attribute. If the attribute stores media, this operation also deletes the associated media.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a brand profile attribute

            >>> await client.delete_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_brand_profile_attribute

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.delete_brand_profile_attribute.async_delete_brand_profile_attribute(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.delete_brand_profile_attribute_input

            return capo_endusermessaging.types.delete_brand_profile_attribute_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.delete_brand_profile_attribute_output

            return capo_endusermessaging.types.delete_brand_profile_attribute_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "DeleteBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_brand_profile_attribute(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput":
        """<p>Retrieves a single brand profile attribute.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a brand profile attribute

            >>> await client.get_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_brand_profile_attribute

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_brand_profile_attribute.async_get_brand_profile_attribute(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_brand_profile_attribute_input

            return capo_endusermessaging.types.get_brand_profile_attribute_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_brand_profile_attribute_output

            return capo_endusermessaging.types.get_brand_profile_attribute_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "GetBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_brand_profile_attributes(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput":
        """<p>Retrieves a paginated list of the attributes for a brand profile.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List brand profile attributes

            >>> await client.list_brand_profile_attributes(brand_profile_id='bp-abc12345678901234', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_brand_profile_attributes_input.ListBrandProfileAttributesInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_brand_profile_attributes

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_brand_profile_attributes.async_list_brand_profile_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_brand_profile_attributes_output

            return capo_endusermessaging.types.list_brand_profile_attributes_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "ListBrandProfileAttributes", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.list_brand_profile_attributes_input.ListBrandProfileAttributesInput = {
            "brand_profile_id": brand_profile_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_registrations_from_brand_profile(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
    ) -> "capo_endusermessaging.types.list_registrations_from_brand_profile_output.ListRegistrationsFromBrandProfileOutput":
        """<p>Retrieves a paginated list of the registrations that were created from a brand profile through the synchronization operations.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List registrations created from a brand profile

            >>> await client.list_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_registrations_from_brand_profile_input.ListRegistrationsFromBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_registrations_from_brand_profile_output.ListRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_registrations_from_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_registrations_from_brand_profile.async_list_registrations_from_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service.operation_options(
            config_overrides, OperationLogging("ListRegistrationsFromBrandProfile")
        )
        input_: capo_endusermessaging.types.list_registrations_from_brand_profile_input.ListRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id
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

    async def update_brand_profile_attribute(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        attribute_value: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_value.BrandProfileAttributeValue"
        ] = None,
        attachment_body: Optional[bytes] = None,
        description: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_description.BrandProfileAttributeDescription"
        ] = None,
        category: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_category.BrandProfileAttributeCategory"
        ] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput":
        """<p>Updates the value, description, or category of an existing brand profile attribute.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>
            attribute_value (str, optional): <p>The text value of the attribute. This value applies to attributes of type TEXT.</p>
            attachment_body (bytes, optional): <p>The binary content for an attribute of type IMAGE or DOCUMENT. The content is base64-encoded when it is sent over the wire.</p>
            description (str, optional): <p>A description of the attribute.</p>
            category (str, optional): <p>The category of the attribute.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile attribute value

            >>> await client.update_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail', attribute_value='help@example.com', category='CONTACT')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile_attribute

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_brand_profile_attribute.async_update_brand_profile_attribute(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_attribute_input

            return capo_endusermessaging.types.update_brand_profile_attribute_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_attribute_output

            return capo_endusermessaging.types.update_brand_profile_attribute_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }
        if attribute_value is not None:
            input_["attribute_value"] = attribute_value
        if attachment_body is not None:
            input_["attachment_body"] = attachment_body
        if description is not None:
            input_["description"] = description
        if category is not None:
            input_["category"] = category

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_brand_profile_from_registration(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_id: "capo_endusermessaging.types.registration_id_or_arn.RegistrationIdOrArn",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        on_attribute_conflict: Optional[
            "capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict"
        ] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_from_registration_output.UpdateBrandProfileFromRegistrationOutput":
        """<p>Imports or refreshes the attributes of an existing brand profile from an existing registration. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_id (str): <p>The identifier or Amazon Resource Name (ARN) of the registration to import attributes from.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            on_attribute_conflict (capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict, optional): <p>Specifies how the service resolves an attribute that already exists. REPLACE overwrites the existing value with the incoming value. PRESERVE keeps the existing value.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile from a registration

            >>> await client.update_brand_profile_from_registration(brand_profile_id='bp-abc12345678901234', registration_id='reg-abc12345678901234', smart_match=True, on_attribute_conflict='REPLACE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_brand_profile_from_registration_output.UpdateBrandProfileFromRegistrationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile_from_registration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_brand_profile_from_registration.async_update_brand_profile_from_registration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_from_registration_input

            return capo_endusermessaging.types.update_brand_profile_from_registration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBrandProfileFromRegistration", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput = {
            "brand_profile_id": brand_profile_id,
            "registration_id": registration_id,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
        if on_attribute_conflict is not None:
            input_["on_attribute_conflict"] = on_attribute_conflict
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

    async def update_registrations_from_brand_profile(
        self,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_ids: "capo_endusermessaging.types.registration_id_list.RegistrationIdList",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        on_attribute_conflict: Optional[
            "capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict"
        ] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.update_registrations_from_brand_profile_output.UpdateRegistrationsFromBrandProfileOutput":
        """<p>Repushes the attributes of a brand profile into existing DRAFT registrations. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_ids (list[str]): <p>The identifiers of the registrations.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            on_attribute_conflict (capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict, optional): <p>Specifies how the service resolves an attribute that already exists. REPLACE overwrites the existing value with the incoming value. PRESERVE keeps the existing value.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update registrations from a brand profile

            >>> await client.update_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', registration_ids=['reg-abc12345678901234'], smart_match=True, on_attribute_conflict='PRESERVE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_registrations_from_brand_profile_output.UpdateRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_registrations_from_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_registrations_from_brand_profile.async_update_registrations_from_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_registrations_from_brand_profile_input

            return capo_endusermessaging.types.update_registrations_from_brand_profile_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateRegistrationsFromBrandProfile", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id,
            "registration_ids": registration_ids,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
        if on_attribute_conflict is not None:
            input_["on_attribute_conflict"] = on_attribute_conflict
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

    async def create_brand_profile_from_registration(
        self,
        registration_id: "capo_endusermessaging.types.registration_id_or_arn.RegistrationIdOrArn",
        brand_profile_name: "capo_endusermessaging.types.brand_profile_name.BrandProfileName",
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_from_registration_output.CreateBrandProfileFromRegistrationOutput":
        """<p>Creates a brand profile and populates its attributes from an existing registration. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            registration_id (str): <p>The identifier or Amazon Resource Name (ARN) of the registration to populate the brand profile from.</p>
            brand_profile_name (str): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a brand profile from a registration

            >>> await client.create_brand_profile_from_registration(registration_id='reg-abc12345678901234', brand_profile_name='AcmeCorp', smart_match=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_brand_profile_from_registration_output.CreateBrandProfileFromRegistrationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile_from_registration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_brand_profile_from_registration.async_create_brand_profile_from_registration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_from_registration_input

            return capo_endusermessaging.types.create_brand_profile_from_registration_input.redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service.operation_options(
            config_overrides,
            OperationLogging(
                "CreateBrandProfileFromRegistration", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput = {
            "registration_id": registration_id,
            "brand_profile_name": brand_profile_name,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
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
