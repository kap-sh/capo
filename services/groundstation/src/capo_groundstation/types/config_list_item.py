"""Generated from Smithy shape ``com.amazonaws.groundstation#ConfigListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.config_arn
    import capo_groundstation.types.config_capability_type


class ConfigListItem(TypedDict, closed=True):
    config_id: NotRequired["str"]
    """<p>UUID of a <code>Config</code>.</p>"""
    config_type: NotRequired[
        "capo_groundstation.types.config_capability_type.ConfigCapabilityType"
    ]
    """<p>Type of a <code>Config</code>.</p>"""
    config_arn: NotRequired["capo_groundstation.types.config_arn.ConfigArn"]
    """<p>ARN of a <code>Config</code>.</p>"""
    name: NotRequired["str"]
    """<p>Name of a <code>Config</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigListItem:
    out: ConfigListItem = {}  # type: ignore[typeddict-item]
    if data.get("configId") is not None:
        out["config_id"] = data["configId"]
    if data.get("configType") is not None:
        import capo_groundstation.types.config_capability_type

        out["config_type"] = (
            capo_groundstation.types.config_capability_type._deserialize_json(
                data["configType"]
            )
        )
    if data.get("configArn") is not None:
        out["config_arn"] = data["configArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
