"""Generated from Smithy shape ``com.amazonaws.ssm#CommandFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.command_filter

CommandFilterList: TypeAlias = list["capo_ssm.types.command_filter.CommandFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CommandFilterList) -> list:
    import capo_ssm.types.command_filter

    out: list = []
    for item in value:
        out.append(capo_ssm.types.command_filter._serialize_aws_json_1_1(item))
    return out
