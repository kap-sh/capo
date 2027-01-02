"""Generated from Smithy shape ``com.amazonaws.frauddetector#AllowDenyLists``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.allow_deny_list

AllowDenyLists: TypeAlias = list[
    "capo_frauddetector.types.allow_deny_list.AllowDenyList"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AllowDenyLists:
    import capo_frauddetector.types.allow_deny_list

    out: AllowDenyLists = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_frauddetector.types.allow_deny_list._deserialize_aws_json_1_1(item)
        )
    return out
