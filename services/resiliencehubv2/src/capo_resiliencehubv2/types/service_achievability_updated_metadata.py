"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceAchievabilityUpdatedMetadata``."""

from typing_extensions import NotRequired, TypedDict


class ServiceAchievabilityUpdatedMetadata(TypedDict, closed=True):
    assessment_id: NotRequired["str"]
    """<p>The assessment identifier that triggered the update.</p>"""
    availability_slo: NotRequired["str"]
    """<p>The updated achievability status of the availability SLO.</p>"""
    multi_az_rto_rpo: NotRequired["str"]
    """<p>The updated achievability status of the multi-AZ RTO and RPO targets.</p>"""
    multi_region_rto_rpo: NotRequired["str"]
    """<p>The updated achievability status of the multi-Region RTO and RPO targets.</p>"""
    data_recovery_time_between_backups: NotRequired["str"]
    """<p>Specifies the updated achievability status of the data recovery time between backups.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceAchievabilityUpdatedMetadata:
    out: ServiceAchievabilityUpdatedMetadata = {}  # type: ignore[typeddict-item]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    if data.get("availabilitySlo") is not None:
        out["availability_slo"] = data["availabilitySlo"]
    if data.get("multiAzRtoRpo") is not None:
        out["multi_az_rto_rpo"] = data["multiAzRtoRpo"]
    if data.get("multiRegionRtoRpo") is not None:
        out["multi_region_rto_rpo"] = data["multiRegionRtoRpo"]
    if data.get("dataRecoveryTimeBetweenBackups") is not None:
        out["data_recovery_time_between_backups"] = data[
            "dataRecoveryTimeBetweenBackups"
        ]
    return out
