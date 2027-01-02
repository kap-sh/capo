"""Generated from Smithy shape ``com.amazonaws.workmail#ResourceDelegates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.delegate

ResourceDelegates: TypeAlias = list["capo_workmail.types.delegate.Delegate"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceDelegates:
    import capo_workmail.types.delegate

    out: ResourceDelegates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workmail.types.delegate._deserialize_aws_json_1_1(item))
    return out
