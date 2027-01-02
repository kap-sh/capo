"""Generated from Smithy shape ``com.amazonaws.acm#AcmUpdateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.acm_update_status
    import capo_acm.types.acm_update_type


class AcmUpdateSummary(TypedDict, closed=True):
    status: NotRequired["capo_acm.types.acm_update_status.AcmUpdateStatus"]
    """ACM Status: where the update is."""
    type: NotRequired["capo_acm.types.acm_update_type.AcmUpdateType"]
    """ACM Type: what the update changes."""
    requested_at: NotRequired["datetime.datetime"]
    """ACM RequestedAt: when the update was requested."""
    updated_at: NotRequired["datetime.datetime"]
    """ACM UpdatedAt: when the update's status last changed, as ACM reports it. This is the time ACM reports, not when the inventory read it."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AcmUpdateSummary:
    out: AcmUpdateSummary = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_acm.types.acm_update_status

        out["status"] = capo_acm.types.acm_update_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Type") is not None:
        import capo_acm.types.acm_update_type

        out["type"] = capo_acm.types.acm_update_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("RequestedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["requested_at"] = (
            capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
                data["RequestedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
