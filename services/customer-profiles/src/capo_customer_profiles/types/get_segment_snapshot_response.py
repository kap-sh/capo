"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetSegmentSnapshotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.data_format
    import capo_customer_profiles.types.encryption_key
    import capo_customer_profiles.types.role_arn
    import capo_customer_profiles.types.segment_snapshot_status
    import capo_customer_profiles.types.string1_to255
    import capo_customer_profiles.types.string1_to1000
    import capo_customer_profiles.types.uuid


class GetSegmentSnapshotResponse(TypedDict, closed=True):
    snapshot_id: "capo_customer_profiles.types.uuid.uuid"
    """<p>The unique identifier of the segment snapshot.</p>"""
    status: "capo_customer_profiles.types.segment_snapshot_status.SegmentSnapshotStatus"
    """<p>The status of the asynchronous job for exporting the segment snapshot.</p>"""
    status_message: NotRequired[
        "capo_customer_profiles.types.string1_to1000.string1To1000"
    ]
    """<p>The status message of the asynchronous job for exporting the segment snapshot.</p>"""
    data_format: "capo_customer_profiles.types.data_format.DataFormat"
    """<p>The format in which the segment will be exported.</p>"""
    encryption_key: NotRequired[
        "capo_customer_profiles.types.encryption_key.encryptionKey"
    ]
    """<p>The Amazon Resource Name (ARN) of the KMS key used to encrypt the exported segment.</p>"""
    role_arn: NotRequired["capo_customer_profiles.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that allows Customer Profiles service principal to assume the role for conducting KMS and S3 operations.</p>"""
    destination_uri: NotRequired[
        "capo_customer_profiles.types.string1_to255.string1To255"
    ]
    """<p>The destination to which the segment will be exported. This field must be provided if the request is not submitted from the Connect Customer Admin Website.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSegmentSnapshotResponse:
    out: GetSegmentSnapshotResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotId") is not None:
        out["snapshot_id"] = data["SnapshotId"]
    else:
        out["snapshot_id"] = ""
    if data.get("Status") is not None:
        import capo_customer_profiles.types.segment_snapshot_status

        out["status"] = (
            capo_customer_profiles.types.segment_snapshot_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_customer_profiles.types.segment_snapshot_status.SegmentSnapshotStatus",
            "",
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("DataFormat") is not None:
        import capo_customer_profiles.types.data_format

        out["data_format"] = capo_customer_profiles.types.data_format._deserialize_json(
            data["DataFormat"]
        )
    else:
        import typing

        out["data_format"] = typing.cast(
            "capo_customer_profiles.types.data_format.DataFormat", ""
        )
    if data.get("EncryptionKey") is not None:
        out["encryption_key"] = data["EncryptionKey"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("DestinationUri") is not None:
        out["destination_uri"] = data["DestinationUri"]
    return out
