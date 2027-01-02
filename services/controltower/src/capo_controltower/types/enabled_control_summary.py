"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledControlSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.arn
    import capo_controltower.types.control_identifier
    import capo_controltower.types.drift_status_summary
    import capo_controltower.types.enablement_status_summary
    import capo_controltower.types.parent_identifier
    import capo_controltower.types.target_identifier


class EnabledControlSummary(TypedDict, closed=True):
    arn: NotRequired["capo_controltower.types.arn.Arn"]
    """<p>The ARN of the enabled control.</p>"""
    control_identifier: NotRequired[
        "capo_controltower.types.control_identifier.ControlIdentifier"
    ]
    """<p>The <code>controlIdentifier</code> of the enabled control.</p>"""
    target_identifier: NotRequired[
        "capo_controltower.types.target_identifier.TargetIdentifier"
    ]
    """<p>The ARN of the organizational unit.</p>"""
    status_summary: NotRequired[
        "capo_controltower.types.enablement_status_summary.EnablementStatusSummary"
    ]
    """<p>A short description of the status of the enabled control.</p>"""
    drift_status_summary: NotRequired[
        "capo_controltower.types.drift_status_summary.DriftStatusSummary"
    ]
    """<p>The drift status of the enabled control.</p>"""
    parent_identifier: NotRequired[
        "capo_controltower.types.parent_identifier.ParentIdentifier"
    ]
    """<p>The ARN of the parent enabled control from which this control inherits its configuration, if applicable.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnabledControlSummary:
    out: EnabledControlSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("controlIdentifier") is not None:
        out["control_identifier"] = data["controlIdentifier"]
    if data.get("targetIdentifier") is not None:
        out["target_identifier"] = data["targetIdentifier"]
    if data.get("statusSummary") is not None:
        import capo_controltower.types.enablement_status_summary

        out["status_summary"] = (
            capo_controltower.types.enablement_status_summary._deserialize_json(
                data["statusSummary"]
            )
        )
    if data.get("driftStatusSummary") is not None:
        import capo_controltower.types.drift_status_summary

        out["drift_status_summary"] = (
            capo_controltower.types.drift_status_summary._deserialize_json(
                data["driftStatusSummary"]
            )
        )
    if data.get("parentIdentifier") is not None:
        out["parent_identifier"] = data["parentIdentifier"]
    return out
