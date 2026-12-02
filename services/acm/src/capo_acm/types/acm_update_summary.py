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
def serialize_aws_json_1_1(value: AcmUpdateSummary) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_acm.types.acm_update_status

        out["Status"] = capo_acm.types.acm_update_status.serialize_aws_json_1_1(
            value["status"]
        )
    if "type" in value:
        import capo_acm.types.acm_update_type

        out["Type"] = capo_acm.types.acm_update_type.serialize_aws_json_1_1(
            value["type"]
        )
    if "requested_at" in value:
        import capo_acm.types._prelude.timestamp

        out["RequestedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["requested_at"]
        )
    if "updated_at" in value:
        import capo_acm.types._prelude.timestamp

        out["UpdatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["updated_at"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AcmUpdateSummary:
    out: AcmUpdateSummary = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_acm.types.acm_update_status

        out["status"] = capo_acm.types.acm_update_status.deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Type") is not None:
        import capo_acm.types.acm_update_type

        out["type"] = capo_acm.types.acm_update_type.deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("RequestedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["requested_at"] = (
            capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
                data["RequestedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
