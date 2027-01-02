"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#ImportKeyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payment_cryptography.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key


class ImportKeyOutput(TypedDict, closed=True):
    key: "capo_payment_cryptography.types.key.Key"
    """<p>The <code>KeyARN</code> of the key material imported within Amazon Web Services Payment Cryptography.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ImportKeyOutput:
    out: ImportKeyOutput = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        import capo_payment_cryptography.types.key

        out["key"] = capo_payment_cryptography.types.key._deserialize_aws_json_1_0(
            data["Key"]
        )
    else:
        raise DeserializationError("ImportKeyOutput.key required")
    return out
