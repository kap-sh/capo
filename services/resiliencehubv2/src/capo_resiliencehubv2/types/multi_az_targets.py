"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#MultiAzTargets``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.multi_az_disaster_recovery_approach


class MultiAzTargets(TypedDict, closed=True):
    rto_in_minutes: NotRequired["int"]
    """<p>Specifies the recovery time objective (RTO) target for multiple Availability Zones (multi-AZ), in minutes. This is the longest time that your workload can take to recover if an Availability Zone fails. Valid values are 0–129,600 (90 days).</p>"""
    rpo_in_minutes: NotRequired["int"]
    """<p>Specifies the recovery point objective (RPO) target for multiple Availability Zones (multi-AZ), in minutes. This is the most data loss, measured in time, that your workload can tolerate if an Availability Zone fails. Valid values are 0–129,600 (90 days).</p>"""
    disaster_recovery_approach: NotRequired[
        "capo_resiliencehubv2.types.multi_az_disaster_recovery_approach.MultiAzDisasterRecoveryApproach"
    ]
    """<p>The disaster recovery approach for multi-AZ.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MultiAzTargets) -> dict:
    out: dict = {}
    if "rto_in_minutes" in value:
        out["rtoInMinutes"] = value["rto_in_minutes"]
    if "rpo_in_minutes" in value:
        out["rpoInMinutes"] = value["rpo_in_minutes"]
    if "disaster_recovery_approach" in value:
        import capo_resiliencehubv2.types.multi_az_disaster_recovery_approach

        out["disasterRecoveryApproach"] = (
            capo_resiliencehubv2.types.multi_az_disaster_recovery_approach._serialize_json(
                value["disaster_recovery_approach"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MultiAzTargets:
    out: MultiAzTargets = {}  # type: ignore[typeddict-item]
    if data.get("rtoInMinutes") is not None:
        out["rto_in_minutes"] = data["rtoInMinutes"]
    if data.get("rpoInMinutes") is not None:
        out["rpo_in_minutes"] = data["rpoInMinutes"]
    if data.get("disasterRecoveryApproach") is not None:
        import capo_resiliencehubv2.types.multi_az_disaster_recovery_approach

        out["disaster_recovery_approach"] = (
            capo_resiliencehubv2.types.multi_az_disaster_recovery_approach._deserialize_json(
                data["disasterRecoveryApproach"]
            )
        )
    return out
