"""Generated from Smithy shape ``com.amazonaws.datazone#GlueConnectionPatch``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.authentication_configuration_patch
    import capo_datazone.types.connection_properties


class GlueConnectionPatch(TypedDict, closed=True):
    description: NotRequired["str"]
    """<p>The description of the Amazon Web Services Glue connection patch.</p>"""
    connection_properties: NotRequired[
        "capo_datazone.types.connection_properties.ConnectionProperties"
    ]
    """<p>The properties of the Amazon Web Services Glue connection patch.</p>"""
    authentication_configuration: NotRequired[
        "capo_datazone.types.authentication_configuration_patch.AuthenticationConfigurationPatch"
    ]
    """<p>The authentication configuration of the Amazon Web Services Glue connection patch.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GlueConnectionPatch) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "connection_properties" in value:
        import capo_datazone.types.connection_properties

        out["connectionProperties"] = (
            capo_datazone.types.connection_properties._serialize_json(
                value["connection_properties"]
            )
        )
    if "authentication_configuration" in value:
        import capo_datazone.types.authentication_configuration_patch

        out["authenticationConfiguration"] = (
            capo_datazone.types.authentication_configuration_patch._serialize_json(
                value["authentication_configuration"]
            )
        )
    return out


def _redact_sensitive(value: GlueConnectionPatch) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication_configuration" in value:
        import capo_datazone.types.authentication_configuration_patch

        out["authentication_configuration"] = (
            capo_datazone.types.authentication_configuration_patch._redact_sensitive(
                value["authentication_configuration"]
            )
        )
    return out
