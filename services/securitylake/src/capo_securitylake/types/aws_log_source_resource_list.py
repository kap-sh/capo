"""Generated from Smithy shape ``com.amazonaws.securitylake#AwsLogSourceResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securitylake.types.aws_log_source_resource

AwsLogSourceResourceList: TypeAlias = list[
    "capo_securitylake.types.aws_log_source_resource.AwsLogSourceResource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsLogSourceResourceList) -> list:
    import capo_securitylake.types.aws_log_source_resource

    out: list = []
    for item in value:
        out.append(
            capo_securitylake.types.aws_log_source_resource._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AwsLogSourceResourceList:
    import capo_securitylake.types.aws_log_source_resource

    out: AwsLogSourceResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securitylake.types.aws_log_source_resource._deserialize_json(item)
        )
    return out
