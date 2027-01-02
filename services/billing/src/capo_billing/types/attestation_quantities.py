"""Generated from Smithy shape ``com.amazonaws.billing#AttestationQuantities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.attestation_quantity

AttestationQuantities: TypeAlias = list[
    "capo_billing.types.attestation_quantity.AttestationQuantity"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AttestationQuantities) -> list:
    import capo_billing.types.attestation_quantity

    out: list = []
    for item in value:
        out.append(
            capo_billing.types.attestation_quantity._serialize_aws_json_1_0(item)
        )
    return out
