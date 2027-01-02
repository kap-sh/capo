from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

import capo_rolesanywhere._auth._signers
import capo_rolesanywhere._auth._sigv4
from capo_rolesanywhere._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_rolesanywhere.types.alias_name
    import capo_rolesanywhere.types.certificate_field
    import capo_rolesanywhere.types.create_profile_request
    import capo_rolesanywhere.types.delete_attribute_mapping_request
    import capo_rolesanywhere.types.delete_attribute_mapping_response
    import capo_rolesanywhere.types.list_profiles_response
    import capo_rolesanywhere.types.list_request
    import capo_rolesanywhere.types.managed_policy_list
    import capo_rolesanywhere.types.mapping_rules
    import capo_rolesanywhere.types.profile_detail
    import capo_rolesanywhere.types.profile_detail_response
    import capo_rolesanywhere.types.profile_identifier
    import capo_rolesanywhere.types.put_attribute_mapping_request
    import capo_rolesanywhere.types.put_attribute_mapping_response
    import capo_rolesanywhere.types.resource_name
    import capo_rolesanywhere.types.role_arn_list
    import capo_rolesanywhere.types.scalar_profile_request
    import capo_rolesanywhere.types.specifier_list
    import capo_rolesanywhere.types.tag_list
    import capo_rolesanywhere.types.tip_configuration
    import capo_rolesanywhere.types.update_profile_request
    from capo_rolesanywhere._services.async_roles_anywhere import (
        AsyncRolesAnywhereClient,
        AsyncRolesAnywhereClientConfig,
    )
    from capo_rolesanywhere._services.roles_anywhere import (
        RolesAnywhereClient,
        RolesAnywhereClientConfig,
    )


class Profile:
    def __init__(self, service: RolesAnywhereClient) -> None:
        self._service = service

    def create(
        self,
        *,
        name: "capo_rolesanywhere.types.resource_name.ResourceName",
        role_arns: "capo_rolesanywhere.types.role_arn_list.RoleArnList",
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
        require_instance_properties: Optional[bool] = None,
        session_policy: Optional[str] = None,
        managed_policy_arns: Optional[
            "capo_rolesanywhere.types.managed_policy_list.ManagedPolicyList"
        ] = None,
        duration_seconds: Optional[int] = None,
        enabled: Optional[bool] = None,
        tags: Optional["capo_rolesanywhere.types.tag_list.TagList"] = None,
        accept_role_session_name: Optional[bool] = None,
        alias_name: Optional["capo_rolesanywhere.types.alias_name.AliasName"] = None,
        tip_configuration: Optional[
            "capo_rolesanywhere.types.tip_configuration.TipConfiguration"
        ] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Creates a <i>profile</i>, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:CreateProfile</code>. </p>

        Args:
            name (str): <p>The name of the profile.</p>
            require_instance_properties (bool, optional): <p>Unused, saved for future use. Will likely specify whether instance properties are required in temporary credential requests with this profile. </p>
            session_policy (str, optional): <p>A session policy that applies to the trust boundary of the vended session credentials. </p>
            role_arns (list[str]): <p>A list of IAM roles that this profile can assume in a temporary credential request.</p>
            managed_policy_arns (list[str], optional): <p>A list of managed policy ARNs that apply to the vended session credentials. </p>
            duration_seconds (int, optional): <p> Used to determine how long sessions vended using this profile are valid for. See the <code>Expiration</code> section of the <a href="https://docs.aws.amazon.com/rolesanywhere/latest/userguide/authentication-create-session.html#credentials-object">CreateSession API documentation</a> page for more details. In requests, if this value is not provided, the default value will be 3600. </p>
            enabled (bool, optional): <p>Specifies whether the profile is enabled.</p>
            tags (list[capo_rolesanywhere.types.tag.Tag], optional): <p>The tags to attach to the profile.</p>
            accept_role_session_name (bool, optional): <p>Used to determine if a custom role session name will be accepted in a temporary credential request.</p>
            alias_name (str, optional): <p>An alias for the profile. When you set an alias, the response includes the alias ARN of the profile in <code>aliasArn</code>.</p> <p>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with <code>aws/</code>, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.</p> <p>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a <code>ValidationException</code>. An invalid or reserved alias name also causes a <code>ValidationException</code>.</p> <p>If you omit this parameter or specify an empty string, the resource is created without an alias.</p>
            tip_configuration (capo_rolesanywhere.types.tip_configuration.TipConfiguration, optional): <p>The trusted identity propagation (TIP) settings for the profile. When you enable TIP, sessions from the profile include the identity from the certificate in <code>aws:OriginIdentity</code> condition keys.</p> <p>If you omit this parameter, the profile doesn't use TIP.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.create_profile_request.CreateProfileRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.create_profile

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.create_profile.create_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_rolesanywhere.types.create_profile_request.CreateProfileRequest",
        ) -> dict[str, Any]:
            import capo_rolesanywhere.types.create_profile_request

            return capo_rolesanywhere.types.create_profile_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateProfile", redact_input=_redact_input),
        )
        input_: capo_rolesanywhere.types.create_profile_request.CreateProfileRequest = {
            "name": name,
            "role_arns": role_arns,
        }
        if require_instance_properties is not None:
            input_["require_instance_properties"] = require_instance_properties
        if session_policy is not None:
            input_["session_policy"] = session_policy
        if managed_policy_arns is not None:
            input_["managed_policy_arns"] = managed_policy_arns
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds
        if enabled is not None:
            input_["enabled"] = enabled
        if tags is not None:
            input_["tags"] = tags
        if accept_role_session_name is not None:
            input_["accept_role_session_name"] = accept_role_session_name
        if alias_name is not None:
            input_["alias_name"] = alias_name
        if tip_configuration is not None:
            input_["tip_configuration"] = tip_configuration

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
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Gets a profile.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:GetProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.get_profile

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.get_profile.get_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProfile")
        )
        input_: capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest = {
            "profile_id": profile_id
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
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
        name: Optional["capo_rolesanywhere.types.resource_name.ResourceName"] = None,
        session_policy: Optional[str] = None,
        role_arns: Optional[
            "capo_rolesanywhere.types.role_arn_list.RoleArnList"
        ] = None,
        managed_policy_arns: Optional[
            "capo_rolesanywhere.types.managed_policy_list.ManagedPolicyList"
        ] = None,
        duration_seconds: Optional[int] = None,
        accept_role_session_name: Optional[bool] = None,
        alias_name: Optional["capo_rolesanywhere.types.alias_name.AliasName"] = None,
        tip_configuration: Optional[
            "capo_rolesanywhere.types.tip_configuration.TipConfiguration"
        ] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Updates a <i>profile</i>, a list of the roles that IAM Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:UpdateProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>
            name (str, optional): <p>The name of the profile.</p>
            session_policy (str, optional): <p>A session policy that applies to the trust boundary of the vended session credentials. </p>
            role_arns (list[str], optional): <p>A list of IAM roles that this profile can assume in a temporary credential request.</p>
            managed_policy_arns (list[str], optional): <p>A list of managed policy ARNs that apply to the vended session credentials. </p>
            duration_seconds (int, optional): <p> Used to determine how long sessions vended using this profile are valid for. See the <code>Expiration</code> section of the <a href="https://docs.aws.amazon.com/rolesanywhere/latest/userguide/authentication-create-session.html#credentials-object">CreateSession API documentation</a> page for more details. In requests, if this value is not provided, the default value will be 3600. </p>
            accept_role_session_name (bool, optional): <p>Used to determine if a custom role session name will be accepted in a temporary credential request.</p>
            alias_name (str, optional): <p>The alias for the profile.</p> <p>You can use this parameter in the following ways:</p> <ul> <li> <p>To set or change the alias, specify the new alias name. After the change, the previous alias ARN no longer identifies the resource. You can then assign the previous alias to another resource of the same type. A change can take a short time to take effect for requests that use an alias ARN.</p> </li> <li> <p>To remove the alias, specify an empty string.</p> </li> <li> <p>To keep the current alias, omit this parameter.</p> </li> </ul> <p>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with <code>aws/</code>, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.</p> <p>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a <code>ValidationException</code>. An invalid or reserved alias name also causes a <code>ValidationException</code>.</p>
            tip_configuration (capo_rolesanywhere.types.tip_configuration.TipConfiguration, optional): <p>The trusted identity propagation (TIP) settings for the profile. The settings that you specify replace the current settings, and a field that you omit returns to its default. If you omit this parameter, the TIP settings don't change.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.update_profile_request.UpdateProfileRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.update_profile

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.update_profile.update_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateProfile")
        )
        input_: capo_rolesanywhere.types.update_profile_request.UpdateProfileRequest = {
            "profile_id": profile_id
        }
        if name is not None:
            input_["name"] = name
        if session_policy is not None:
            input_["session_policy"] = session_policy
        if role_arns is not None:
            input_["role_arns"] = role_arns
        if managed_policy_arns is not None:
            input_["managed_policy_arns"] = managed_policy_arns
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds
        if accept_role_session_name is not None:
            input_["accept_role_session_name"] = accept_role_session_name
        if alias_name is not None:
            input_["alias_name"] = alias_name
        if tip_configuration is not None:
            input_["tip_configuration"] = tip_configuration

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
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Deletes a profile.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:DeleteProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.delete_profile

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.delete_profile.delete_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProfile")
        )
        input_: capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest = {
            "profile_id": profile_id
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
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
        next_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> "capo_rolesanywhere.types.list_profiles_response.ListProfilesResponse":
        """<p>Lists all profiles in the authenticated account and Amazon Web Services Region.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:ListProfiles</code>. </p>

        Args:
            next_token (str, optional): <p>A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.</p>
            page_size (int, optional): <p>The number of resources in the paginated list. </p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.list_request.ListRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.list_profiles_response.ListProfilesResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.list_profiles

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.list_profiles.list_profiles(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProfiles")
        )
        input_: capo_rolesanywhere.types.list_request.ListRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_attribute_mapping(
        self,
        *,
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        certificate_field: "capo_rolesanywhere.types.certificate_field.CertificateField",
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
        specifiers: Optional[
            "capo_rolesanywhere.types.specifier_list.SpecifierList"
        ] = None,
    ) -> "capo_rolesanywhere.types.delete_attribute_mapping_response.DeleteAttributeMappingResponse":
        """<p>Delete an entry from the attribute mapping rules enforced by a given profile.</p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>
            certificate_field (str): <p>Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates.</p>
            specifiers (list[str], optional): <p>A list of specifiers of a certificate field; for example, CN, OU, UID from a Subject.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            DeleteAttributeMapping - Deletes a custom attribute mapping rule

            >>> client.delete_attribute_mapping(profile_id='00000000-0000-0000-0000-000000000000', specifiers=['OU'], certificate_field='x509Subject')
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.delete_attribute_mapping_request.DeleteAttributeMappingRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.delete_attribute_mapping_response.DeleteAttributeMappingResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.delete_attribute_mapping

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.delete_attribute_mapping.delete_attribute_mapping(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteAttributeMapping")
        )
        input_: capo_rolesanywhere.types.delete_attribute_mapping_request.DeleteAttributeMappingRequest = {
            "profile_id": profile_id,
            "certificate_field": certificate_field,
        }
        if specifiers is not None:
            input_["specifiers"] = specifiers

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def disable_profile(
        self,
        *,
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Disables a profile. When disabled, temporary credential requests with this profile fail.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:DisableProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.disable_profile

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.disable_profile.disable_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DisableProfile")
        )
        input_: capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest = {
            "profile_id": profile_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def enable_profile(
        self,
        *,
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Enables temporary credential requests for a profile. </p> <p> <b>Required permissions: </b> <code>rolesanywhere:EnableProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.enable_profile

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.enable_profile.enable_profile(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("EnableProfile")
        )
        input_: capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest = {
            "profile_id": profile_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_attribute_mapping(
        self,
        *,
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        certificate_field: "capo_rolesanywhere.types.certificate_field.CertificateField",
        mapping_rules: "capo_rolesanywhere.types.mapping_rules.MappingRules",
        config_overrides: Optional[RolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.put_attribute_mapping_response.PutAttributeMappingResponse":
        """<p>Put an entry in the attribute mapping rules that will be enforced by a given profile. A mapping specifies a certificate field and one or more specifiers that have contextual meanings.</p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>
            certificate_field (str): <p>Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates.</p>
            mapping_rules (list[capo_rolesanywhere.types.mapping_rule.MappingRule]): <p>A list of mapping entries for every supported specifier or sub-field.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            PutAttributeMapping - Adds a custom attribute mapping rule

            >>> client.put_attribute_mapping(profile_id='00000000-0000-0000-0000-000000000000', mapping_rules=[{'specifier': 'CN'}], certificate_field='x509Subject')
        """

        def _handler(
            req: "OperationRequest[capo_rolesanywhere.types.put_attribute_mapping_request.PutAttributeMappingRequest]",
        ) -> OperationResponse[
            "capo_rolesanywhere.types.put_attribute_mapping_response.PutAttributeMappingResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.put_attribute_mapping

            output, http_response = (
                capo_rolesanywhere._operations.roles_anywhere.put_attribute_mapping.put_attribute_mapping(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutAttributeMapping")
        )
        input_: capo_rolesanywhere.types.put_attribute_mapping_request.PutAttributeMappingRequest = {
            "profile_id": profile_id,
            "certificate_field": certificate_field,
            "mapping_rules": mapping_rules,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncProfile:
    def __init__(self, service: AsyncRolesAnywhereClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        name: "capo_rolesanywhere.types.resource_name.ResourceName",
        role_arns: "capo_rolesanywhere.types.role_arn_list.RoleArnList",
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
        require_instance_properties: Optional[bool] = None,
        session_policy: Optional[str] = None,
        managed_policy_arns: Optional[
            "capo_rolesanywhere.types.managed_policy_list.ManagedPolicyList"
        ] = None,
        duration_seconds: Optional[int] = None,
        enabled: Optional[bool] = None,
        tags: Optional["capo_rolesanywhere.types.tag_list.TagList"] = None,
        accept_role_session_name: Optional[bool] = None,
        alias_name: Optional["capo_rolesanywhere.types.alias_name.AliasName"] = None,
        tip_configuration: Optional[
            "capo_rolesanywhere.types.tip_configuration.TipConfiguration"
        ] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Creates a <i>profile</i>, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:CreateProfile</code>. </p>

        Args:
            name (str): <p>The name of the profile.</p>
            require_instance_properties (bool, optional): <p>Unused, saved for future use. Will likely specify whether instance properties are required in temporary credential requests with this profile. </p>
            session_policy (str, optional): <p>A session policy that applies to the trust boundary of the vended session credentials. </p>
            role_arns (list[str]): <p>A list of IAM roles that this profile can assume in a temporary credential request.</p>
            managed_policy_arns (list[str], optional): <p>A list of managed policy ARNs that apply to the vended session credentials. </p>
            duration_seconds (int, optional): <p> Used to determine how long sessions vended using this profile are valid for. See the <code>Expiration</code> section of the <a href="https://docs.aws.amazon.com/rolesanywhere/latest/userguide/authentication-create-session.html#credentials-object">CreateSession API documentation</a> page for more details. In requests, if this value is not provided, the default value will be 3600. </p>
            enabled (bool, optional): <p>Specifies whether the profile is enabled.</p>
            tags (list[capo_rolesanywhere.types.tag.Tag], optional): <p>The tags to attach to the profile.</p>
            accept_role_session_name (bool, optional): <p>Used to determine if a custom role session name will be accepted in a temporary credential request.</p>
            alias_name (str, optional): <p>An alias for the profile. When you set an alias, the response includes the alias ARN of the profile in <code>aliasArn</code>.</p> <p>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with <code>aws/</code>, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.</p> <p>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a <code>ValidationException</code>. An invalid or reserved alias name also causes a <code>ValidationException</code>.</p> <p>If you omit this parameter or specify an empty string, the resource is created without an alias.</p>
            tip_configuration (capo_rolesanywhere.types.tip_configuration.TipConfiguration, optional): <p>The trusted identity propagation (TIP) settings for the profile. When you enable TIP, sessions from the profile include the identity from the certificate in <code>aws:OriginIdentity</code> condition keys.</p> <p>If you omit this parameter, the profile doesn't use TIP.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.create_profile_request.CreateProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.create_profile

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.create_profile.async_create_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_rolesanywhere.types.create_profile_request.CreateProfileRequest",
        ) -> dict[str, Any]:
            import capo_rolesanywhere.types.create_profile_request

            return capo_rolesanywhere.types.create_profile_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateProfile", redact_input=_redact_input),
        )
        input_: capo_rolesanywhere.types.create_profile_request.CreateProfileRequest = {
            "name": name,
            "role_arns": role_arns,
        }
        if require_instance_properties is not None:
            input_["require_instance_properties"] = require_instance_properties
        if session_policy is not None:
            input_["session_policy"] = session_policy
        if managed_policy_arns is not None:
            input_["managed_policy_arns"] = managed_policy_arns
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds
        if enabled is not None:
            input_["enabled"] = enabled
        if tags is not None:
            input_["tags"] = tags
        if accept_role_session_name is not None:
            input_["accept_role_session_name"] = accept_role_session_name
        if alias_name is not None:
            input_["alias_name"] = alias_name
        if tip_configuration is not None:
            input_["tip_configuration"] = tip_configuration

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
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Gets a profile.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:GetProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.get_profile

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.get_profile.async_get_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProfile")
        )
        input_: capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest = {
            "profile_id": profile_id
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
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
        name: Optional["capo_rolesanywhere.types.resource_name.ResourceName"] = None,
        session_policy: Optional[str] = None,
        role_arns: Optional[
            "capo_rolesanywhere.types.role_arn_list.RoleArnList"
        ] = None,
        managed_policy_arns: Optional[
            "capo_rolesanywhere.types.managed_policy_list.ManagedPolicyList"
        ] = None,
        duration_seconds: Optional[int] = None,
        accept_role_session_name: Optional[bool] = None,
        alias_name: Optional["capo_rolesanywhere.types.alias_name.AliasName"] = None,
        tip_configuration: Optional[
            "capo_rolesanywhere.types.tip_configuration.TipConfiguration"
        ] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Updates a <i>profile</i>, a list of the roles that IAM Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:UpdateProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>
            name (str, optional): <p>The name of the profile.</p>
            session_policy (str, optional): <p>A session policy that applies to the trust boundary of the vended session credentials. </p>
            role_arns (list[str], optional): <p>A list of IAM roles that this profile can assume in a temporary credential request.</p>
            managed_policy_arns (list[str], optional): <p>A list of managed policy ARNs that apply to the vended session credentials. </p>
            duration_seconds (int, optional): <p> Used to determine how long sessions vended using this profile are valid for. See the <code>Expiration</code> section of the <a href="https://docs.aws.amazon.com/rolesanywhere/latest/userguide/authentication-create-session.html#credentials-object">CreateSession API documentation</a> page for more details. In requests, if this value is not provided, the default value will be 3600. </p>
            accept_role_session_name (bool, optional): <p>Used to determine if a custom role session name will be accepted in a temporary credential request.</p>
            alias_name (str, optional): <p>The alias for the profile.</p> <p>You can use this parameter in the following ways:</p> <ul> <li> <p>To set or change the alias, specify the new alias name. After the change, the previous alias ARN no longer identifies the resource. You can then assign the previous alias to another resource of the same type. A change can take a short time to take effect for requests that use an alias ARN.</p> </li> <li> <p>To remove the alias, specify an empty string.</p> </li> <li> <p>To keep the current alias, omit this parameter.</p> </li> </ul> <p>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with <code>aws/</code>, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.</p> <p>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a <code>ValidationException</code>. An invalid or reserved alias name also causes a <code>ValidationException</code>.</p>
            tip_configuration (capo_rolesanywhere.types.tip_configuration.TipConfiguration, optional): <p>The trusted identity propagation (TIP) settings for the profile. The settings that you specify replace the current settings, and a field that you omit returns to its default. If you omit this parameter, the TIP settings don't change.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.update_profile_request.UpdateProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.update_profile

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.update_profile.async_update_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateProfile")
        )
        input_: capo_rolesanywhere.types.update_profile_request.UpdateProfileRequest = {
            "profile_id": profile_id
        }
        if name is not None:
            input_["name"] = name
        if session_policy is not None:
            input_["session_policy"] = session_policy
        if role_arns is not None:
            input_["role_arns"] = role_arns
        if managed_policy_arns is not None:
            input_["managed_policy_arns"] = managed_policy_arns
        if duration_seconds is not None:
            input_["duration_seconds"] = duration_seconds
        if accept_role_session_name is not None:
            input_["accept_role_session_name"] = accept_role_session_name
        if alias_name is not None:
            input_["alias_name"] = alias_name
        if tip_configuration is not None:
            input_["tip_configuration"] = tip_configuration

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
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Deletes a profile.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:DeleteProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.delete_profile

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.delete_profile.async_delete_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProfile")
        )
        input_: capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest = {
            "profile_id": profile_id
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
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
        next_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> "capo_rolesanywhere.types.list_profiles_response.ListProfilesResponse":
        """<p>Lists all profiles in the authenticated account and Amazon Web Services Region.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:ListProfiles</code>. </p>

        Args:
            next_token (str, optional): <p>A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.</p>
            page_size (int, optional): <p>The number of resources in the paginated list. </p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.list_request.ListRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.list_profiles_response.ListProfilesResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.list_profiles

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.list_profiles.async_list_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProfiles")
        )
        input_: capo_rolesanywhere.types.list_request.ListRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_attribute_mapping(
        self,
        *,
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        certificate_field: "capo_rolesanywhere.types.certificate_field.CertificateField",
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
        specifiers: Optional[
            "capo_rolesanywhere.types.specifier_list.SpecifierList"
        ] = None,
    ) -> "capo_rolesanywhere.types.delete_attribute_mapping_response.DeleteAttributeMappingResponse":
        """<p>Delete an entry from the attribute mapping rules enforced by a given profile.</p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>
            certificate_field (str): <p>Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates.</p>
            specifiers (list[str], optional): <p>A list of specifiers of a certificate field; for example, CN, OU, UID from a Subject.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            DeleteAttributeMapping - Deletes a custom attribute mapping rule

            >>> await client.delete_attribute_mapping(profile_id='00000000-0000-0000-0000-000000000000', specifiers=['OU'], certificate_field='x509Subject')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.delete_attribute_mapping_request.DeleteAttributeMappingRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.delete_attribute_mapping_response.DeleteAttributeMappingResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.delete_attribute_mapping

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.delete_attribute_mapping.async_delete_attribute_mapping(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteAttributeMapping")
        )
        input_: capo_rolesanywhere.types.delete_attribute_mapping_request.DeleteAttributeMappingRequest = {
            "profile_id": profile_id,
            "certificate_field": certificate_field,
        }
        if specifiers is not None:
            input_["specifiers"] = specifiers

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_profile(
        self,
        *,
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Disables a profile. When disabled, temporary credential requests with this profile fail.</p> <p> <b>Required permissions: </b> <code>rolesanywhere:DisableProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.disable_profile

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.disable_profile.async_disable_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DisableProfile")
        )
        input_: capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest = {
            "profile_id": profile_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_profile(
        self,
        *,
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse":
        """<p>Enables temporary credential requests for a profile. </p> <p> <b>Required permissions: </b> <code>rolesanywhere:EnableProfile</code>. </p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.profile_detail_response.ProfileDetailResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.enable_profile

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.enable_profile.async_enable_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("EnableProfile")
        )
        input_: capo_rolesanywhere.types.scalar_profile_request.ScalarProfileRequest = {
            "profile_id": profile_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_attribute_mapping(
        self,
        *,
        profile_id: "capo_rolesanywhere.types.profile_identifier.ProfileIdentifier",
        certificate_field: "capo_rolesanywhere.types.certificate_field.CertificateField",
        mapping_rules: "capo_rolesanywhere.types.mapping_rules.MappingRules",
        config_overrides: Optional[AsyncRolesAnywhereClientConfig] = None,
    ) -> "capo_rolesanywhere.types.put_attribute_mapping_response.PutAttributeMappingResponse":
        """<p>Put an entry in the attribute mapping rules that will be enforced by a given profile. A mapping specifies a certificate field and one or more specifiers that have contextual meanings.</p>

        Args:
            profile_id (str): <p>The profile to act on. You can specify one of the following:</p> <ul> <li> <p>The profile ID.</p> </li> <li> <p>The profile ARN.</p> </li> <li> <p>The alias ARN of the profile.</p> </li> </ul> <p>An ARN must be for a profile in your account and Region.</p>
            certificate_field (str): <p>Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates.</p>
            mapping_rules (list[capo_rolesanywhere.types.mapping_rule.MappingRule]): <p>A list of mapping entries for every supported specifier or sub-field.</p>

        Raises:
            capo_rolesanywhere.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_rolesanywhere.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_rolesanywhere.errors.service_unavailable_exception.ServiceUnavailableException: <p>The request has failed due to a temporary failure of the service.</p>
            capo_rolesanywhere.errors.validation_exception.ValidationException: <p>Validation exception error.</p>
            capo_rolesanywhere.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            PutAttributeMapping - Adds a custom attribute mapping rule

            >>> await client.put_attribute_mapping(profile_id='00000000-0000-0000-0000-000000000000', mapping_rules=[{'specifier': 'CN'}], certificate_field='x509Subject')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_rolesanywhere.types.put_attribute_mapping_request.PutAttributeMappingRequest]",
        ) -> AsyncOperationResponse[
            "capo_rolesanywhere.types.put_attribute_mapping_response.PutAttributeMappingResponse"
        ]:
            import capo_rolesanywhere._operations.roles_anywhere.put_attribute_mapping

            (
                output,
                http_response,
            ) = await capo_rolesanywhere._operations.roles_anywhere.put_attribute_mapping.async_put_attribute_mapping(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("PutAttributeMapping")
        )
        input_: capo_rolesanywhere.types.put_attribute_mapping_request.PutAttributeMappingRequest = {
            "profile_id": profile_id,
            "certificate_field": certificate_field,
            "mapping_rules": mapping_rules,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output
