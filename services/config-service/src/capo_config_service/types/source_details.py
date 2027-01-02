"""Generated from Smithy shape ``com.amazonaws.configservice#SourceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.source_detail

SourceDetails: TypeAlias = list["capo_config_service.types.source_detail.SourceDetail"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SourceDetails) -> list:
    import capo_config_service.types.source_detail

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.source_detail._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SourceDetails:
    import capo_config_service.types.source_detail

    out: SourceDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.source_detail._deserialize_aws_json_1_1(item)
        )
    return out
