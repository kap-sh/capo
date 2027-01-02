"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#RestoreKeyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key_arn_or_key_alias_type


class RestoreKeyInput(TypedDict, closed=True):
    key_identifier: (
        "capo_payment_cryptography.types.key_arn_or_key_alias_type.KeyArnOrKeyAliasType"
    )
    """<p>The <code>KeyARN</code> of the key to be restored within Amazon Web Services Payment Cryptography.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RestoreKeyInput) -> dict:
    out: dict = {}
    out["KeyIdentifier"] = value["key_identifier"]
    return out
