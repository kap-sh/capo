"""Generated from Smithy shape ``com.amazonaws.storagegateway#PoolInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.pool_arn
    import capo_storage_gateway.types.pool_name
    import capo_storage_gateway.types.pool_status
    import capo_storage_gateway.types.retention_lock_time_in_days
    import capo_storage_gateway.types.retention_lock_type
    import capo_storage_gateway.types.tape_storage_class


class PoolInfo(TypedDict, closed=True):
    pool_arn: NotRequired["capo_storage_gateway.types.pool_arn.PoolARN"]
    """<p>The Amazon Resource Name (ARN) of the custom tape pool. Use the <a>ListTapePools</a> operation to return a list of custom tape pools for your account and Amazon Web Services Region.</p>"""
    pool_name: NotRequired["capo_storage_gateway.types.pool_name.PoolName"]
    r"""<p>The name of the custom tape pool. <code>PoolName</code> can use all ASCII characters, except '/' and '\'.</p>"""
    storage_class: NotRequired[
        "capo_storage_gateway.types.tape_storage_class.TapeStorageClass"
    ]
    """<p>The storage class that is associated with the custom pool. When you use your backup application to eject the tape, the tape is archived directly into the storage class (S3 Glacier or S3 Glacier Deep Archive) that corresponds to the pool.</p>"""
    retention_lock_type: NotRequired[
        "capo_storage_gateway.types.retention_lock_type.RetentionLockType"
    ]
    """<p>Tape retention lock type, which can be configured in two modes. When configured in governance mode, Amazon Web Services accounts with specific IAM permissions are authorized to remove the tape retention lock from archived virtual tapes. When configured in compliance mode, the tape retention lock cannot be removed by any user, including the root Amazon Web Services account.</p>"""
    retention_lock_time_in_days: NotRequired[
        "capo_storage_gateway.types.retention_lock_time_in_days.RetentionLockTimeInDays"
    ]
    """<p>Tape retention lock time is set in days. Tape retention lock can be enabled for up to 100 years (36,500 days).</p>"""
    pool_status: NotRequired["capo_storage_gateway.types.pool_status.PoolStatus"]
    """<p>Status of the custom tape pool. Pool can be <code>ACTIVE</code> or <code>DELETED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PoolInfo:
    out: PoolInfo = {}  # type: ignore[typeddict-item]
    if data.get("PoolARN") is not None:
        out["pool_arn"] = data["PoolARN"]
    if data.get("PoolName") is not None:
        out["pool_name"] = data["PoolName"]
    if data.get("StorageClass") is not None:
        import capo_storage_gateway.types.tape_storage_class

        out["storage_class"] = (
            capo_storage_gateway.types.tape_storage_class._deserialize_aws_json_1_1(
                data["StorageClass"]
            )
        )
    if data.get("RetentionLockType") is not None:
        import capo_storage_gateway.types.retention_lock_type

        out["retention_lock_type"] = (
            capo_storage_gateway.types.retention_lock_type._deserialize_aws_json_1_1(
                data["RetentionLockType"]
            )
        )
    if data.get("RetentionLockTimeInDays") is not None:
        out["retention_lock_time_in_days"] = data["RetentionLockTimeInDays"]
    if data.get("PoolStatus") is not None:
        import capo_storage_gateway.types.pool_status

        out["pool_status"] = (
            capo_storage_gateway.types.pool_status._deserialize_aws_json_1_1(
                data["PoolStatus"]
            )
        )
    return out
