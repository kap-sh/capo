"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#ReplicationStatus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payment_cryptography.types.region
    import capo_payment_cryptography.types.replication_status_type

ReplicationStatus: TypeAlias = dict[
    "capo_payment_cryptography.types.region.Region",
    "capo_payment_cryptography.types.replication_status_type.ReplicationStatusType",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ReplicationStatus:
    out: ReplicationStatus = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_payment_cryptography.types.replication_status_type

        out[key] = (
            capo_payment_cryptography.types.replication_status_type._deserialize_aws_json_1_0(
                value
            )
        )
    return out
