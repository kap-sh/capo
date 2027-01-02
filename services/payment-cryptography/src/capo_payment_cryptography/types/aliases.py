"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#Aliases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payment_cryptography.types.alias

Aliases: TypeAlias = list["capo_payment_cryptography.types.alias.Alias"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Aliases:
    import capo_payment_cryptography.types.alias

    out: Aliases = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_payment_cryptography.types.alias._deserialize_aws_json_1_0(item)
        )
    return out
