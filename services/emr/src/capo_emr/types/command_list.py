"""Generated from Smithy shape ``com.amazonaws.emr#CommandList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.command

CommandList: TypeAlias = list["capo_emr.types.command.Command"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CommandList:
    import capo_emr.types.command

    out: CommandList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.command._deserialize_aws_json_1_1(item))
    return out
