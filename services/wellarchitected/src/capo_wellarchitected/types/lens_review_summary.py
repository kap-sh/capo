"""Generated from Smithy shape ``com.amazonaws.wellarchitected#LensReviewSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.lens_name
    import capo_wellarchitected.types.lens_status
    import capo_wellarchitected.types.lens_version
    import capo_wellarchitected.types.risk_counts
    import capo_wellarchitected.types.workload_profiles


class LensReviewSummary(TypedDict, closed=True):
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN for the lens.</p>"""
    lens_version: NotRequired["capo_wellarchitected.types.lens_version.LensVersion"]
    """<p>The version of the lens.</p>"""
    lens_name: NotRequired["capo_wellarchitected.types.lens_name.LensName"]
    lens_status: NotRequired["capo_wellarchitected.types.lens_status.LensStatus"]
    """<p>The status of the lens.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the lens review was last updated.</p>"""
    risk_counts: NotRequired["capo_wellarchitected.types.risk_counts.RiskCounts"]
    profiles: NotRequired[
        "capo_wellarchitected.types.workload_profiles.WorkloadProfiles"
    ]
    """<p>The profiles associated with the workload.</p>"""
    prioritized_risk_counts: NotRequired[
        "capo_wellarchitected.types.risk_counts.RiskCounts"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LensReviewSummary:
    out: LensReviewSummary = {}  # type: ignore[typeddict-item]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("LensVersion") is not None:
        out["lens_version"] = data["LensVersion"]
    if data.get("LensName") is not None:
        out["lens_name"] = data["LensName"]
    if data.get("LensStatus") is not None:
        import capo_wellarchitected.types.lens_status

        out["lens_status"] = capo_wellarchitected.types.lens_status._deserialize_json(
            data["LensStatus"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    if data.get("RiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["risk_counts"] = capo_wellarchitected.types.risk_counts._deserialize_json(
            data["RiskCounts"]
        )
    if data.get("Profiles") is not None:
        import capo_wellarchitected.types.workload_profiles

        out["profiles"] = (
            capo_wellarchitected.types.workload_profiles._deserialize_json(
                data["Profiles"]
            )
        )
    if data.get("PrioritizedRiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["prioritized_risk_counts"] = (
            capo_wellarchitected.types.risk_counts._deserialize_json(
                data["PrioritizedRiskCounts"]
            )
        )
    return out
