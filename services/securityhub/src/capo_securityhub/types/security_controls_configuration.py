"""Generated from Smithy shape ``com.amazonaws.securityhub#SecurityControlsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.disabled_security_control_identifier_list
    import capo_securityhub.types.enabled_security_control_identifier_list
    import capo_securityhub.types.security_control_custom_parameters_list


class SecurityControlsConfiguration(TypedDict, closed=True):
    enabled_security_control_identifiers: NotRequired[
        "capo_securityhub.types.enabled_security_control_identifier_list.EnabledSecurityControlIdentifierList"
    ]
    """<p> A list of security controls that are enabled in the configuration policy. Security Hub CSPM disables all other controls (including newly released controls) other than the listed controls. </p>"""
    disabled_security_control_identifiers: NotRequired[
        "capo_securityhub.types.disabled_security_control_identifier_list.DisabledSecurityControlIdentifierList"
    ]
    """<p> A list of security controls that are disabled in the configuration policy. Security Hub CSPM enables all other controls (including newly released controls) other than the listed controls. </p>"""
    security_control_custom_parameters: NotRequired[
        "capo_securityhub.types.security_control_custom_parameters_list.SecurityControlCustomParametersList"
    ]
    """<p> A list of security controls and control parameter values that are included in a configuration policy. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityControlsConfiguration) -> dict:
    out: dict = {}
    if "enabled_security_control_identifiers" in value:
        import capo_securityhub.types.enabled_security_control_identifier_list

        out["EnabledSecurityControlIdentifiers"] = (
            capo_securityhub.types.enabled_security_control_identifier_list._serialize_json(
                value["enabled_security_control_identifiers"]
            )
        )
    if "disabled_security_control_identifiers" in value:
        import capo_securityhub.types.disabled_security_control_identifier_list

        out["DisabledSecurityControlIdentifiers"] = (
            capo_securityhub.types.disabled_security_control_identifier_list._serialize_json(
                value["disabled_security_control_identifiers"]
            )
        )
    if "security_control_custom_parameters" in value:
        import capo_securityhub.types.security_control_custom_parameters_list

        out["SecurityControlCustomParameters"] = (
            capo_securityhub.types.security_control_custom_parameters_list._serialize_json(
                value["security_control_custom_parameters"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SecurityControlsConfiguration:
    out: SecurityControlsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EnabledSecurityControlIdentifiers") is not None:
        import capo_securityhub.types.enabled_security_control_identifier_list

        out["enabled_security_control_identifiers"] = (
            capo_securityhub.types.enabled_security_control_identifier_list._deserialize_json(
                data["EnabledSecurityControlIdentifiers"]
            )
        )
    if data.get("DisabledSecurityControlIdentifiers") is not None:
        import capo_securityhub.types.disabled_security_control_identifier_list

        out["disabled_security_control_identifiers"] = (
            capo_securityhub.types.disabled_security_control_identifier_list._deserialize_json(
                data["DisabledSecurityControlIdentifiers"]
            )
        )
    if data.get("SecurityControlCustomParameters") is not None:
        import capo_securityhub.types.security_control_custom_parameters_list

        out["security_control_custom_parameters"] = (
            capo_securityhub.types.security_control_custom_parameters_list._deserialize_json(
                data["SecurityControlCustomParameters"]
            )
        )
    return out
