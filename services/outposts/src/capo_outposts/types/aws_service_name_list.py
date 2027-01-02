"""Generated from Smithy shape ``com.amazonaws.outposts#AWSServiceNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.aws_service_name

AWSServiceNameList: TypeAlias = list[
    "capo_outposts.types.aws_service_name.AWSServiceName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AWSServiceNameList) -> list:
    import capo_outposts.types.aws_service_name

    out: list = []
    for item in value:
        out.append(capo_outposts.types.aws_service_name._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AWSServiceNameList:
    import capo_outposts.types.aws_service_name

    out: AWSServiceNameList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.aws_service_name._deserialize_json(item))
    return out
