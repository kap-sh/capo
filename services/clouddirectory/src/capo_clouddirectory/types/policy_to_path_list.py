"""Generated from Smithy shape ``com.amazonaws.clouddirectory#PolicyToPathList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.policy_to_path

PolicyToPathList: TypeAlias = list[
    "capo_clouddirectory.types.policy_to_path.PolicyToPath"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyToPathList:
    import capo_clouddirectory.types.policy_to_path

    out: PolicyToPathList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_clouddirectory.types.policy_to_path._deserialize_json(item))
    return out
