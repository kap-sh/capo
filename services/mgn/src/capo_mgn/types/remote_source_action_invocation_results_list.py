"""Generated from Smithy shape ``com.amazonaws.mgn#RemoteSourceActionInvocationResultsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.remote_source_action_invocation_result

RemoteSourceActionInvocationResultsList: TypeAlias = list[
    "capo_mgn.types.remote_source_action_invocation_result.RemoteSourceActionInvocationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RemoteSourceActionInvocationResultsList:
    import capo_mgn.types.remote_source_action_invocation_result

    out: RemoteSourceActionInvocationResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.remote_source_action_invocation_result._deserialize_json(
                item
            )
        )
    return out
