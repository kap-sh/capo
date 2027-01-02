"""Generated from Smithy shape ``com.amazonaws.costexplorer#MatchOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.match_option

MatchOptions: TypeAlias = list["capo_cost_explorer.types.match_option.MatchOption"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MatchOptions) -> list:
    import capo_cost_explorer.types.match_option

    out: list = []
    for item in value:
        out.append(capo_cost_explorer.types.match_option._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> MatchOptions:
    import capo_cost_explorer.types.match_option

    out: MatchOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.match_option._deserialize_aws_json_1_1(item)
        )
    return out
