"""Generated from Smithy shape ``com.amazonaws.evs#ChecksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.check

ChecksList: TypeAlias = list["capo_evs.types.check.Check"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ChecksList:
    import capo_evs.types.check

    out: ChecksList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.check._deserialize_aws_json_1_0(item))
    return out
