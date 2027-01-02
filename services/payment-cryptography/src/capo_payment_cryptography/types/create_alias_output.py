"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#CreateAliasOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payment_cryptography.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payment_cryptography.types.alias


class CreateAliasOutput(TypedDict, closed=True):
    alias: "capo_payment_cryptography.types.alias.Alias"
    """<p>The alias for the key.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateAliasOutput:
    out: CreateAliasOutput = {}  # type: ignore[typeddict-item]
    if data.get("Alias") is not None:
        import capo_payment_cryptography.types.alias

        out["alias"] = capo_payment_cryptography.types.alias._deserialize_aws_json_1_0(
            data["Alias"]
        )
    else:
        raise DeserializationError("CreateAliasOutput.alias required")
    return out
