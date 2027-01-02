"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#AmendmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.amendment

AmendmentList: TypeAlias = list[
    "capo_partnercentral_benefits.types.amendment.Amendment"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AmendmentList) -> list:
    import capo_partnercentral_benefits.types.amendment

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_benefits.types.amendment._serialize_aws_json_1_0(item)
        )
    return out
