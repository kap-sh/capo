"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#UpdateAliasInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography.types.alias_name
    import capo_payment_cryptography.types.key_arn


class UpdateAliasInput(TypedDict, closed=True):
    alias_name: "capo_payment_cryptography.types.alias_name.AliasName"
    """<p>The alias whose associated key is changing.</p>"""
    key_arn: NotRequired["capo_payment_cryptography.types.key_arn.KeyArn"]
    """<p>The <code>KeyARN</code> for the key that you are updating or removing from the alias.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateAliasInput) -> dict:
    out: dict = {}
    out["AliasName"] = value["alias_name"]
    if "key_arn" in value:
        out["KeyArn"] = value["key_arn"]
    return out
