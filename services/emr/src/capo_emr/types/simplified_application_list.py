"""Generated from Smithy shape ``com.amazonaws.emr#SimplifiedApplicationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.simplified_application

SimplifiedApplicationList: TypeAlias = list[
    "capo_emr.types.simplified_application.SimplifiedApplication"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SimplifiedApplicationList:
    import capo_emr.types.simplified_application

    out: SimplifiedApplicationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.simplified_application._deserialize_aws_json_1_1(item)
        )
    return out
