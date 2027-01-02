"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#RemoveKeyReplicationRegionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payment_cryptography.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key


class RemoveKeyReplicationRegionsOutput(TypedDict, closed=True):
    key: "capo_payment_cryptography.types.key.Key"
    """<p>The updated key metadata after removing the replication regions.</p> <p>This reflects the current state of the key and its updated replication configuration.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RemoveKeyReplicationRegionsOutput:
    out: RemoveKeyReplicationRegionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        import capo_payment_cryptography.types.key

        out["key"] = capo_payment_cryptography.types.key._deserialize_aws_json_1_0(
            data["Key"]
        )
    else:
        raise DeserializationError("RemoveKeyReplicationRegionsOutput.key required")
    return out
