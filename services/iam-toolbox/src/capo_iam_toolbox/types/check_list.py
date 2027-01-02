"""Generated from Smithy shape ``com.amazonaws.iamtoolbox#CheckList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iam_toolbox.types.check

CheckList: TypeAlias = list["capo_iam_toolbox.types.check.Check"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CheckList:
    import capo_iam_toolbox.types.check

    out: CheckList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iam_toolbox.types.check._deserialize_json(item))
    return out
