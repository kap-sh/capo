"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AutoDetectionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.auto_detection_scope


class AutoDetectionConfiguration(TypedDict, closed=True):
    scope: "capo_agent_registry_control.types.auto_detection_scope.AutoDetectionScope"
    """<p>The registry detects resources from this source. Valid values are:</p> <ul> <li> <p> <code>ORGANIZATION</code> – Sources resources from the management account and all member accounts of an Amazon Web Services organization.</p> </li> <li> <p> <code>ACCOUNT</code> – Sources resources from only the Amazon Web Services account that owns the registry, and doesn't require an organization.</p> </li> </ul>"""
    enabled: "bool"
    """<p>Specifies whether auto-detection is requested for the registry. Setting this to <code>true</code> is necessary but not sufficient for auto-detection to become active; the preconditions of the configured scope must also be met.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AutoDetectionConfiguration) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.auto_detection_scope

    out["scope"] = (
        capo_agent_registry_control.types.auto_detection_scope._serialize_json(
            value["scope"]
        )
    )
    out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> AutoDetectionConfiguration:
    out: AutoDetectionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("scope") is not None:
        import capo_agent_registry_control.types.auto_detection_scope

        out["scope"] = (
            capo_agent_registry_control.types.auto_detection_scope._deserialize_json(
                data["scope"]
            )
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_agent_registry_control.types.auto_detection_scope.AutoDetectionScope",
            "",
        )
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    return out
