"""Generated from Smithy shape ``com.amazonaws.amplify#Branches``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.branch

Branches: TypeAlias = list["capo_amplify.types.branch.Branch"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Branches:
    import capo_amplify.types.branch

    out: Branches = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplify.types.branch._deserialize_json(item))
    return out


def _redact_sensitive(value: Branches) -> list[Any]:
    import capo_amplify.types.branch

    return [capo_amplify.types.branch._redact_sensitive(item) for item in value]
