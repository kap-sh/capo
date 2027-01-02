"""Generated from Smithy shape ``com.amazonaws.kms#GetKeyRotationStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kms.types.boolean_type
    import capo_kms.types.date_type
    import capo_kms.types.key_id_type
    import capo_kms.types.rotation_period_in_days_type


class GetKeyRotationStatusResponse(TypedDict, closed=True):
    key_rotation_enabled: "capo_kms.types.boolean_type.BooleanType"
    """<p>A Boolean value that specifies whether key rotation is enabled.</p>"""
    key_id: NotRequired["capo_kms.types.key_id_type.KeyIdType"]
    """<p>Identifies the specified symmetric encryption KMS key.</p>"""
    rotation_period_in_days: NotRequired[
        "capo_kms.types.rotation_period_in_days_type.RotationPeriodInDaysType"
    ]
    """<p>The number of days between each automatic rotation. The default value is 365 days.</p>"""
    next_rotation_date: NotRequired["capo_kms.types.date_type.DateType"]
    """<p>The next date that KMS will automatically rotate the key material.</p>"""
    on_demand_rotation_start_date: NotRequired["capo_kms.types.date_type.DateType"]
    """<p>Identifies the date and time that an in progress on-demand rotation was initiated.</p> <p>KMS uses a background process to perform rotations. As a result, there might be a slight delay between initiating on-demand key rotation and the rotation's completion. Once the on-demand rotation is complete, KMS removes this field from the response. You can use <a>ListKeyRotations</a> to view the details of the completed on-demand rotation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetKeyRotationStatusResponse:
    out: GetKeyRotationStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("KeyRotationEnabled") is not None:
        out["key_rotation_enabled"] = data["KeyRotationEnabled"]
    else:
        out["key_rotation_enabled"] = False
    if data.get("KeyId") is not None:
        out["key_id"] = data["KeyId"]
    if data.get("RotationPeriodInDays") is not None:
        out["rotation_period_in_days"] = data["RotationPeriodInDays"]
    if data.get("NextRotationDate") is not None:
        import capo_kms.types.date_type

        out["next_rotation_date"] = capo_kms.types.date_type._deserialize_aws_json_1_1(
            data["NextRotationDate"]
        )
    if data.get("OnDemandRotationStartDate") is not None:
        import capo_kms.types.date_type

        out["on_demand_rotation_start_date"] = (
            capo_kms.types.date_type._deserialize_aws_json_1_1(
                data["OnDemandRotationStartDate"]
            )
        )
    return out
