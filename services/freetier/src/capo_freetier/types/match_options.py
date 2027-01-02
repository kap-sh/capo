"""Generated from Smithy shape ``com.amazonaws.freetier#MatchOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_freetier.types.match_option

MatchOptions: TypeAlias = list["capo_freetier.types.match_option.MatchOption"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MatchOptions) -> list:
    import capo_freetier.types.match_option

    out: list = []
    for item in value:
        out.append(capo_freetier.types.match_option._serialize_aws_json_1_0(item))
    return out
