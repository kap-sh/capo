"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#CreateKeyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payment_cryptography.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key


class CreateKeyOutput(TypedDict, closed=True):
    key: "capo_payment_cryptography.types.key.Key"
    """<p>The key material that contains all the key attributes.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateKeyOutput:
    out: CreateKeyOutput = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        import capo_payment_cryptography.types.key

        out["key"] = capo_payment_cryptography.types.key._deserialize_aws_json_1_0(
            data["Key"]
        )
    else:
        raise DeserializationError("CreateKeyOutput.key required")
    return out
