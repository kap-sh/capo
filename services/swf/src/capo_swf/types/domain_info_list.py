"""Generated from Smithy shape ``com.amazonaws.swf#DomainInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_swf.types.domain_info

DomainInfoList: TypeAlias = list["capo_swf.types.domain_info.DomainInfo"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DomainInfoList:
    import capo_swf.types.domain_info

    out: DomainInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_swf.types.domain_info._deserialize_aws_json_1_0(item))
    return out
