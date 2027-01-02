"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.tag

CustomerAccountTagList: TypeAlias = list["capo_partnercentral_selling.types.tag.Tag"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CustomerAccountTagList) -> list:
    import capo_partnercentral_selling.types.tag

    out: list = []
    for item in value:
        out.append(capo_partnercentral_selling.types.tag._serialize_aws_json_1_0(item))
    return out
