"""Generated from Smithy shape ``com.amazonaws.billing#InvestmentAttestations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.investment_attestation

InvestmentAttestations: TypeAlias = list[
    "capo_billing.types.investment_attestation.InvestmentAttestation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InvestmentAttestations:
    import capo_billing.types.investment_attestation

    out: InvestmentAttestations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billing.types.investment_attestation._deserialize_aws_json_1_0(item)
        )
    return out
