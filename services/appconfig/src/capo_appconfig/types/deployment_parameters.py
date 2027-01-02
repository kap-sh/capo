"""Generated from Smithy shape ``com.amazonaws.appconfig#DeploymentParameters``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.dynamic_parameter_map
    import capo_appconfig.types.tag_map


class DeploymentParameters(TypedDict, closed=True):
    dynamic_extension_parameters: NotRequired[
        "capo_appconfig.types.dynamic_parameter_map.DynamicParameterMap"
    ]
    """<p>A map of extension parameters for the deployment.</p>"""
    tags: NotRequired["capo_appconfig.types.tag_map.TagMap"]
    """<p>The tags to assign to the deployment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentParameters) -> dict:
    out: dict = {}
    if "dynamic_extension_parameters" in value:
        import capo_appconfig.types.dynamic_parameter_map

        out["DynamicExtensionParameters"] = (
            capo_appconfig.types.dynamic_parameter_map._serialize_json(
                value["dynamic_extension_parameters"]
            )
        )
    if "tags" in value:
        import capo_appconfig.types.tag_map

        out["Tags"] = capo_appconfig.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: DeploymentParameters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "dynamic_extension_parameters" in value:
        out["dynamic_extension_parameters"] = "*** Sensitive Data Redacted ***"
    return out
