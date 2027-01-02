"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.aws_account_id
    import capo_wellarchitected.types.risk_counts
    import capo_wellarchitected.types.workload_arn
    import capo_wellarchitected.types.workload_id
    import capo_wellarchitected.types.workload_improvement_status
    import capo_wellarchitected.types.workload_lenses
    import capo_wellarchitected.types.workload_name
    import capo_wellarchitected.types.workload_profiles


class WorkloadSummary(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    workload_arn: NotRequired["capo_wellarchitected.types.workload_arn.WorkloadArn"]
    workload_name: NotRequired["capo_wellarchitected.types.workload_name.WorkloadName"]
    owner: NotRequired["capo_wellarchitected.types.aws_account_id.AwsAccountId"]
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the workload was last updated.</p>"""
    lenses: NotRequired["capo_wellarchitected.types.workload_lenses.WorkloadLenses"]
    risk_counts: NotRequired["capo_wellarchitected.types.risk_counts.RiskCounts"]
    improvement_status: NotRequired[
        "capo_wellarchitected.types.workload_improvement_status.WorkloadImprovementStatus"
    ]
    profiles: NotRequired[
        "capo_wellarchitected.types.workload_profiles.WorkloadProfiles"
    ]
    """<p>Profile associated with a workload.</p>"""
    prioritized_risk_counts: NotRequired[
        "capo_wellarchitected.types.risk_counts.RiskCounts"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkloadSummary:
    out: WorkloadSummary = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadArn") is not None:
        out["workload_arn"] = data["WorkloadArn"]
    if data.get("WorkloadName") is not None:
        out["workload_name"] = data["WorkloadName"]
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    if data.get("Lenses") is not None:
        import capo_wellarchitected.types.workload_lenses

        out["lenses"] = capo_wellarchitected.types.workload_lenses._deserialize_json(
            data["Lenses"]
        )
    if data.get("RiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["risk_counts"] = capo_wellarchitected.types.risk_counts._deserialize_json(
            data["RiskCounts"]
        )
    if data.get("ImprovementStatus") is not None:
        import capo_wellarchitected.types.workload_improvement_status

        out["improvement_status"] = (
            capo_wellarchitected.types.workload_improvement_status._deserialize_json(
                data["ImprovementStatus"]
            )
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
