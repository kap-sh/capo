"""Generated from Smithy shape ``com.amazonaws.securityhub#SecurityHubPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.enabled_standard_identifier_list
    import capo_securityhub.types.security_controls_configuration


class SecurityHubPolicy(TypedDict, closed=True):
    service_enabled: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p> Indicates whether Security Hub CSPM is enabled in the policy. </p>"""
    enabled_standard_identifiers: NotRequired[
        "capo_securityhub.types.enabled_standard_identifier_list.EnabledStandardIdentifierList"
    ]
    """<p> A list that defines which security standards are enabled in the configuration policy. </p>"""
    security_controls_configuration: NotRequired[
        "capo_securityhub.types.security_controls_configuration.SecurityControlsConfiguration"
    ]
    """<p> An object that defines which security controls are enabled in the configuration policy. The enablement status of a control is aligned across all of the enabled standards in an account. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityHubPolicy) -> dict:
    out: dict = {}
    if "service_enabled" in value:
        out["ServiceEnabled"] = value["service_enabled"]
    if "enabled_standard_identifiers" in value:
        import capo_securityhub.types.enabled_standard_identifier_list

        out["EnabledStandardIdentifiers"] = (
            capo_securityhub.types.enabled_standard_identifier_list._serialize_json(
                value["enabled_standard_identifiers"]
            )
        )
    if "security_controls_configuration" in value:
        import capo_securityhub.types.security_controls_configuration

        out["SecurityControlsConfiguration"] = (
            capo_securityhub.types.security_controls_configuration._serialize_json(
                value["security_controls_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SecurityHubPolicy:
    out: SecurityHubPolicy = {}  # type: ignore[typeddict-item]
    if data.get("ServiceEnabled") is not None:
        out["service_enabled"] = data["ServiceEnabled"]
    if data.get("EnabledStandardIdentifiers") is not None:
        import capo_securityhub.types.enabled_standard_identifier_list

        out["enabled_standard_identifiers"] = (
            capo_securityhub.types.enabled_standard_identifier_list._deserialize_json(
                data["EnabledStandardIdentifiers"]
            )
        )
    if data.get("SecurityControlsConfiguration") is not None:
        import capo_securityhub.types.security_controls_configuration

        out["security_controls_configuration"] = (
            capo_securityhub.types.security_controls_configuration._deserialize_json(
                data["SecurityControlsConfiguration"]
            )
        )
    return out
