"""Generated from Smithy shape ``com.amazonaws.storagegateway#TapeInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.pool_id
    import capo_storage_gateway.types.tape_arn
    import capo_storage_gateway.types.tape_barcode
    import capo_storage_gateway.types.tape_size
    import capo_storage_gateway.types.tape_status
    import capo_storage_gateway.types.time


class TapeInfo(TypedDict, closed=True):
    tape_arn: NotRequired["capo_storage_gateway.types.tape_arn.TapeARN"]
    """<p>The Amazon Resource Name (ARN) of a virtual tape.</p>"""
    tape_barcode: NotRequired["capo_storage_gateway.types.tape_barcode.TapeBarcode"]
    """<p>The barcode that identifies a specific virtual tape.</p>"""
    tape_size_in_bytes: NotRequired["capo_storage_gateway.types.tape_size.TapeSize"]
    """<p>The size, in bytes, of a virtual tape.</p>"""
    tape_status: NotRequired["capo_storage_gateway.types.tape_status.TapeStatus"]
    """<p>The status of the tape.</p>"""
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    """<p>The Amazon Resource Name (ARN) of the gateway. Use the <a>ListGateways</a> operation to return a list of gateways for your account and Amazon Web Services Region.</p>"""
    pool_id: NotRequired["capo_storage_gateway.types.pool_id.PoolId"]
    """<p>The ID of the pool that you want to add your tape to for archiving. The tape in this pool is archived in the S3 storage class that is associated with the pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool.</p>"""
    retention_start_date: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The date that the tape became subject to tape retention lock.</p>"""
    pool_entry_date: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The date that the tape entered the custom tape pool with tape retention lock enabled.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TapeInfo:
    out: TapeInfo = {}  # type: ignore[typeddict-item]
    if data.get("TapeARN") is not None:
        out["tape_arn"] = data["TapeARN"]
    if data.get("TapeBarcode") is not None:
        out["tape_barcode"] = data["TapeBarcode"]
    if data.get("TapeSizeInBytes") is not None:
        out["tape_size_in_bytes"] = data["TapeSizeInBytes"]
    if data.get("TapeStatus") is not None:
        out["tape_status"] = data["TapeStatus"]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("PoolId") is not None:
        out["pool_id"] = data["PoolId"]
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
