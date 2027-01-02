"""Generated from Smithy shape ``com.amazonaws.iot#AuditCheckConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.check_custom_configuration
    import capo_iot.types.enabled


class AuditCheckConfiguration(TypedDict, closed=True):
    enabled: "capo_iot.types.enabled.Enabled"
    """<p>True if this audit check is enabled for this account.</p>"""
    configuration: NotRequired[
        "capo_iot.types.check_custom_configuration.CheckCustomConfiguration"
    ]
    """<p>A structure containing the configName and corresponding configValue for configuring audit checks.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuditCheckConfiguration) -> dict:
    out: dict = {}
    out["enabled"] = value.get("enabled", False)
    if "configuration" in value:
        import capo_iot.types.check_custom_configuration

        out["configuration"] = (
            capo_iot.types.check_custom_configuration._serialize_json(
                value["configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AuditCheckConfiguration:
    out: AuditCheckConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("configuration") is not None:
        import capo_iot.types.check_custom_configuration

        out["configuration"] = (
            capo_iot.types.check_custom_configuration._deserialize_json(
                data["configuration"]
            )
        )
    return out
