"""Generated from Smithy shape ``com.amazonaws.iot#OTAUpdateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.date_type
    import capo_iot.types.ota_update_arn
    import capo_iot.types.ota_update_id


class OTAUpdateSummary(TypedDict, closed=True):
    ota_update_id: NotRequired["capo_iot.types.ota_update_id.OTAUpdateId"]
    """<p>The OTA update ID.</p>"""
    ota_update_arn: NotRequired["capo_iot.types.ota_update_arn.OTAUpdateArn"]
    """<p>The OTA update ARN.</p>"""
    creation_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date when the OTA update was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OTAUpdateSummary:
    out: OTAUpdateSummary = {}  # type: ignore[typeddict-item]
    if data.get("otaUpdateId") is not None:
        out["ota_update_id"] = data["otaUpdateId"]
    if data.get("otaUpdateArn") is not None:
        out["ota_update_arn"] = data["otaUpdateArn"]
    if data.get("creationDate") is not None:
        import capo_iot.types.date_type

        out["creation_date"] = capo_iot.types.date_type._deserialize_json(
            data["creationDate"]
        )
    return out
