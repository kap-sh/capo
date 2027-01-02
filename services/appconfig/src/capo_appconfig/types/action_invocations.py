"""Generated from Smithy shape ``com.amazonaws.appconfig#ActionInvocations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.action_invocation

ActionInvocations: TypeAlias = list[
    "capo_appconfig.types.action_invocation.ActionInvocation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionInvocations:
    import capo_appconfig.types.action_invocation

    out: ActionInvocations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.action_invocation._deserialize_json(item))
    return out
