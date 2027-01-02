"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#Achievability``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.achievability_status


class Achievability(TypedDict, closed=True):
    availability_slo: NotRequired[
        "capo_resiliencehubv2.types.achievability_status.AchievabilityStatus"
    ]
    """<p>The achievability status of the availability SLO target for the service.</p>"""
    multi_az_rto_rpo: NotRequired[
        "capo_resiliencehubv2.types.achievability_status.AchievabilityStatus"
    ]
    """<p>The achievability status of the multi-AZ RTO and RPO targets for the service.</p>"""
    multi_region_rto_rpo: NotRequired[
        "capo_resiliencehubv2.types.achievability_status.AchievabilityStatus"
    ]
    """<p>The achievability status of the multi-Region RTO and RPO targets for the service.</p>"""
    data_recovery_time_between_backups: NotRequired[
        "capo_resiliencehubv2.types.achievability_status.AchievabilityStatus"
    ]
    """<p>The achievability status of the data recovery time between backups for the service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Achievability:
    out: Achievability = {}  # type: ignore[typeddict-item]
    if data.get("availabilitySlo") is not None:
        import capo_resiliencehubv2.types.achievability_status

        out["availability_slo"] = (
            capo_resiliencehubv2.types.achievability_status._deserialize_json(
                data["availabilitySlo"]
            )
        )
    if data.get("multiAzRtoRpo") is not None:
        import capo_resiliencehubv2.types.achievability_status

        out["multi_az_rto_rpo"] = (
            capo_resiliencehubv2.types.achievability_status._deserialize_json(
                data["multiAzRtoRpo"]
            )
        )
    if data.get("multiRegionRtoRpo") is not None:
        import capo_resiliencehubv2.types.achievability_status

        out["multi_region_rto_rpo"] = (
            capo_resiliencehubv2.types.achievability_status._deserialize_json(
                data["multiRegionRtoRpo"]
            )
        )
    if data.get("dataRecoveryTimeBetweenBackups") is not None:
        import capo_resiliencehubv2.types.achievability_status

        out["data_recovery_time_between_backups"] = (
            capo_resiliencehubv2.types.achievability_status._deserialize_json(
                data["dataRecoveryTimeBetweenBackups"]
            )
        )
    return out
