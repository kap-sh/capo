"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#RestoreKeyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payment_cryptography.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key


class RestoreKeyOutput(TypedDict, closed=True):
    key: "capo_payment_cryptography.types.key.Key"
    """<p>The key material of the restored key. The <code>KeyState</code> will change to <code>CREATE_COMPLETE</code> and value for <code>DeletePendingTimestamp</code> gets removed. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RestoreKeyOutput:
    out: RestoreKeyOutput = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        import capo_payment_cryptography.types.key

        out["key"] = capo_payment_cryptography.types.key._deserialize_aws_json_1_0(
            data["Key"]
        )
    else:
        raise DeserializationError("RestoreKeyOutput.key required")
    return out
