"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#RunCommandTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.run_command_target

RunCommandTargets: TypeAlias = list[
    "capo_cloudwatch_events.types.run_command_target.RunCommandTarget"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RunCommandTargets) -> list:
    import capo_cloudwatch_events.types.run_command_target

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.run_command_target._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RunCommandTargets:
    import capo_cloudwatch_events.types.run_command_target

    out: RunCommandTargets = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.run_command_target._deserialize_aws_json_1_1(
                item
            )
        )
    return out
