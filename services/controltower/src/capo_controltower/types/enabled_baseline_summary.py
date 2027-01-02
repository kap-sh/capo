"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledBaselineSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_controltower.errors import DeserializationError

if TYPE_CHECKING:
    import capo_controltower.types.arn
    import capo_controltower.types.enabled_baseline_drift_status_summary
    import capo_controltower.types.enablement_status_summary


class EnabledBaselineSummary(TypedDict, closed=True):
    arn: "capo_controltower.types.arn.Arn"
    """<p>The ARN of the <code>EnabledBaseline</code> resource</p>"""
    baseline_identifier: "str"
    """<p>The specific baseline that is enabled as part of the <code>EnabledBaseline</code> resource.</p>"""
    baseline_version: NotRequired["str"]
    """<p>The enabled version of the baseline.</p>"""
    drift_status_summary: NotRequired[
        "capo_controltower.types.enabled_baseline_drift_status_summary.EnabledBaselineDriftStatusSummary"
    ]
    """<p>The drift status of the enabled baseline.</p>"""
    target_identifier: "str"
    """<p>The target upon which the baseline is enabled.</p>"""
    parent_identifier: NotRequired["capo_controltower.types.arn.Arn"]
    """<p>An ARN that represents an object returned by <code>ListEnabledBaseline</code>, to describe an enabled baseline.</p>"""
    status_summary: (
        "capo_controltower.types.enablement_status_summary.EnablementStatusSummary"
    )


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnabledBaselineSummary:
    out: EnabledBaselineSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("baselineIdentifier") is not None:
        out["baseline_identifier"] = data["baselineIdentifier"]
    else:
        out["baseline_identifier"] = ""
    if data.get("baselineVersion") is not None:
        out["baseline_version"] = data["baselineVersion"]
    if data.get("driftStatusSummary") is not None:
        import capo_controltower.types.enabled_baseline_drift_status_summary

        out["drift_status_summary"] = (
            capo_controltower.types.enabled_baseline_drift_status_summary._deserialize_json(
                data["driftStatusSummary"]
            )
        )
    if data.get("targetIdentifier") is not None:
        out["target_identifier"] = data["targetIdentifier"]
    else:
        out["target_identifier"] = ""
    if data.get("parentIdentifier") is not None:
        out["parent_identifier"] = data["parentIdentifier"]
    if data.get("statusSummary") is not None:
        import capo_controltower.types.enablement_status_summary

        out["status_summary"] = (
            capo_controltower.types.enablement_status_summary._deserialize_json(
                data["statusSummary"]
            )
        )
    else:
        raise DeserializationError("EnabledBaselineSummary.status_summary required")
    return out
