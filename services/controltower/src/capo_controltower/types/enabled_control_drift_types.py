"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledControlDriftTypes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.enabled_control_inheritance_drift
    import capo_controltower.types.enabled_control_resource_drift


class EnabledControlDriftTypes(TypedDict, closed=True):
    inheritance: NotRequired[
        "capo_controltower.types.enabled_control_inheritance_drift.EnabledControlInheritanceDrift"
    ]
    """<p>Indicates drift related to inheritance configuration between parent and child controls.</p>"""
    resource: NotRequired[
        "capo_controltower.types.enabled_control_resource_drift.EnabledControlResourceDrift"
    ]
    """<p>Indicates drift related to the underlying Amazon Web Services resources managed by the control.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnabledControlDriftTypes:
    out: EnabledControlDriftTypes = {}  # type: ignore[typeddict-item]
    if data.get("inheritance") is not None:
        import capo_controltower.types.enabled_control_inheritance_drift

        out["inheritance"] = (
            capo_controltower.types.enabled_control_inheritance_drift._deserialize_json(
                data["inheritance"]
            )
        )
    if data.get("resource") is not None:
        import capo_controltower.types.enabled_control_resource_drift

        out["resource"] = (
            capo_controltower.types.enabled_control_resource_drift._deserialize_json(
                data["resource"]
            )
        )
    return out
