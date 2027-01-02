"""Generated from Smithy shape ``com.amazonaws.securityagent#LogGroupArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.log_group_arn

LogGroupArns: TypeAlias = list["capo_securityagent.types.log_group_arn.LogGroupArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: LogGroupArns) -> list:
    return list(value)


def _deserialize_json(data: list) -> LogGroupArns:
    return [item for item in data if item is not None]
