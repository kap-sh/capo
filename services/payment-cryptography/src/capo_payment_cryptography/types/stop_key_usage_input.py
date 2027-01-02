"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#StopKeyUsageInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key_arn_or_key_alias_type


class StopKeyUsageInput(TypedDict, closed=True):
    key_identifier: (
        "capo_payment_cryptography.types.key_arn_or_key_alias_type.KeyArnOrKeyAliasType"
    )
    """<p>The <code>KeyArn</code> of the key.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StopKeyUsageInput) -> dict:
    out: dict = {}
    out["KeyIdentifier"] = value["key_identifier"]
    return out
