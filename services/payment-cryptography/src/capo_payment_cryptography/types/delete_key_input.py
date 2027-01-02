"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#DeleteKeyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key_arn_or_key_alias_type


class DeleteKeyInput(TypedDict, closed=True):
    key_identifier: (
        "capo_payment_cryptography.types.key_arn_or_key_alias_type.KeyArnOrKeyAliasType"
    )
    """<p>The <code>KeyARN</code> of the key that is scheduled for deletion.</p>"""
    delete_key_in_days: NotRequired["int"]
    """<p>The waiting period for key deletion. The default value is seven days.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteKeyInput) -> dict:
    out: dict = {}
    out["KeyIdentifier"] = value["key_identifier"]
    if "delete_key_in_days" in value:
        out["DeleteKeyInDays"] = value["delete_key_in_days"]
    return out
