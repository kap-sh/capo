"""Generated from Smithy shape ``com.amazonaws.emrcontainers#SecurityConfigurationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.authentication_configuration
    import capo_emr_containers.types.authorization_configuration


class SecurityConfigurationData(TypedDict, closed=True):
    authorization_configuration: NotRequired[
        "capo_emr_containers.types.authorization_configuration.AuthorizationConfiguration"
    ]
    """<p>Authorization-related configuration input for the security configuration.</p>"""
    authentication_configuration: NotRequired[
        "capo_emr_containers.types.authentication_configuration.AuthenticationConfiguration"
    ]
    """<p>Authentication-related configuration input for the security configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityConfigurationData) -> dict:
    out: dict = {}
    if "authorization_configuration" in value:
        import capo_emr_containers.types.authorization_configuration

        out["authorizationConfiguration"] = (
            capo_emr_containers.types.authorization_configuration._serialize_json(
                value["authorization_configuration"]
            )
        )
    if "authentication_configuration" in value:
        import capo_emr_containers.types.authentication_configuration

        out["authenticationConfiguration"] = (
            capo_emr_containers.types.authentication_configuration._serialize_json(
                value["authentication_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SecurityConfigurationData:
    out: SecurityConfigurationData = {}  # type: ignore[typeddict-item]
    if data.get("authorizationConfiguration") is not None:
        import capo_emr_containers.types.authorization_configuration

        out["authorization_configuration"] = (
            capo_emr_containers.types.authorization_configuration._deserialize_json(
                data["authorizationConfiguration"]
            )
        )
    if data.get("authenticationConfiguration") is not None:
        import capo_emr_containers.types.authentication_configuration

        out["authentication_configuration"] = (
            capo_emr_containers.types.authentication_configuration._deserialize_json(
                data["authenticationConfiguration"]
            )
        )
    return out
