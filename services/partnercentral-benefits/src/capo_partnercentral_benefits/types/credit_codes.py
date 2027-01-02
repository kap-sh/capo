"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#CreditCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.credit_code

CreditCodes: TypeAlias = list[
    "capo_partnercentral_benefits.types.credit_code.CreditCode"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CreditCodes:
    import capo_partnercentral_benefits.types.credit_code

    out: CreditCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_benefits.types.credit_code._deserialize_aws_json_1_0(
                item
            )
        )
    return out
