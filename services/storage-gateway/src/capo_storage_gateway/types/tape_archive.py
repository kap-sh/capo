"""Generated from Smithy shape ``com.amazonaws.storagegateway#TapeArchive``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.boolean2
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.kms_key
    import capo_storage_gateway.types.pool_id
    import capo_storage_gateway.types.tape_archive_status
    import capo_storage_gateway.types.tape_arn
    import capo_storage_gateway.types.tape_barcode
    import capo_storage_gateway.types.tape_size
    import capo_storage_gateway.types.tape_usage
    import capo_storage_gateway.types.time


class TapeArchive(TypedDict, closed=True):
    tape_arn: NotRequired["capo_storage_gateway.types.tape_arn.TapeARN"]
    """<p>The Amazon Resource Name (ARN) of an archived virtual tape.</p>"""
    tape_barcode: NotRequired["capo_storage_gateway.types.tape_barcode.TapeBarcode"]
    """<p>The barcode that identifies the archived virtual tape.</p>"""
    tape_created_date: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The date the virtual tape was created.</p>"""
    tape_size_in_bytes: NotRequired["capo_storage_gateway.types.tape_size.TapeSize"]
    """<p>The size, in bytes, of the archived virtual tape.</p>"""
    completion_time: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The time that the archiving of the virtual tape was completed.</p> <p>The default timestamp format is in the ISO8601 extended YYYY-MM-DD'T'HH:MM:SS'Z' format.</p>"""
    retrieved_to: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    """<p>The Amazon Resource Name (ARN) of the tape gateway that the virtual tape is being retrieved to.</p> <p>The virtual tape is retrieved from the virtual tape shelf (VTS).</p>"""
    tape_status: NotRequired[
        "capo_storage_gateway.types.tape_archive_status.TapeArchiveStatus"
    ]
    """<p>The current state of the archived virtual tape.</p>"""
    tape_used_in_bytes: NotRequired["capo_storage_gateway.types.tape_usage.TapeUsage"]
    """<p>The size, in bytes, of data stored on the virtual tape.</p> <note> <p>This value is not available for tapes created prior to May 13, 2015.</p> </note>"""
    kms_key: NotRequired["capo_storage_gateway.types.kms_key.KMSKey"]
    pool_id: NotRequired["capo_storage_gateway.types.pool_id.PoolId"]
    """<p>The ID of the pool that was used to archive the tape. The tapes in this pool are archived in the S3 storage class that is associated with the pool.</p>"""
    worm: "capo_storage_gateway.types.boolean2.Boolean2"
    """<p>Set to <code>true</code> if the archived tape is stored as write-once-read-many (WORM).</p>"""
    retention_start_date: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>If the archived tape is subject to tape retention lock, the date that the archived tape started being retained.</p>"""
    pool_entry_date: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The time that the tape entered the custom tape pool.</p> <p>The default timestamp format is in the ISO8601 extended YYYY-MM-DD'T'HH:MM:SS'Z' format.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TapeArchive:
    out: TapeArchive = {}  # type: ignore[typeddict-item]
    if data.get("TapeARN") is not None:
        out["tape_arn"] = data["TapeARN"]
    if data.get("TapeBarcode") is not None:
        out["tape_barcode"] = data["TapeBarcode"]
    if data.get("TapeCreatedDate") is not None:
        import capo_storage_gateway.types.time

        out["tape_created_date"] = (
            capo_storage_gateway.types.time._deserialize_aws_json_1_1(
                data["TapeCreatedDate"]
            )
        )
    if data.get("TapeSizeInBytes") is not None:
        out["tape_size_in_bytes"] = data["TapeSizeInBytes"]
    if data.get("CompletionTime") is not None:
        import capo_storage_gateway.types.time

        out["completion_time"] = (
            capo_storage_gateway.types.time._deserialize_aws_json_1_1(
                data["CompletionTime"]
            )
        )
    if data.get("RetrievedTo") is not None:
        out["retrieved_to"] = data["RetrievedTo"]
    if data.get("TapeStatus") is not None:
        out["tape_status"] = data["TapeStatus"]
    if data.get("TapeUsedInBytes") is not None:
        out["tape_used_in_bytes"] = data["TapeUsedInBytes"]
    if data.get("KMSKey") is not None:
        out["kms_key"] = data["KMSKey"]
    if data.get("PoolId") is not None:
        out["pool_id"] = data["PoolId"]
    if data.get("Worm") is not None:
        out["worm"] = data["Worm"]
    else:
        out["worm"] = False
    if data.get("RetentionStartDate") is not None:
        import capo_storage_gateway.types.time

        out["retention_start_date"] = (
            capo_storage_gateway.types.time._deserialize_aws_json_1_1(
                data["RetentionStartDate"]
            )
        )
    if data.get("PoolEntryDate") is not None:
        import capo_storage_gateway.types.time

        out["pool_entry_date"] = (
            capo_storage_gateway.types.time._deserialize_aws_json_1_1(
                data["PoolEntryDate"]
            )
        )
    return out
