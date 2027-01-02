"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#MatchOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.match_option

MatchOptions: TypeAlias = list["capo_bcm_dashboards.types.match_option.MatchOption"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MatchOptions) -> list:
    import capo_bcm_dashboards.types.match_option

    out: list = []
    for item in value:
        out.append(capo_bcm_dashboards.types.match_option._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> MatchOptions:
    import capo_bcm_dashboards.types.match_option

    out: MatchOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_dashboards.types.match_option._deserialize_aws_json_1_0(item)
        )
    return out
