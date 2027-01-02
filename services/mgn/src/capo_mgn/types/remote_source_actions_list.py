"""Generated from Smithy shape ``com.amazonaws.mgn#RemoteSourceActionsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.remote_source_action

RemoteSourceActionsList: TypeAlias = list[
    "capo_mgn.types.remote_source_action.RemoteSourceAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RemoteSourceActionsList:
    import capo_mgn.types.remote_source_action

    out: RemoteSourceActionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.remote_source_action._deserialize_json(item))
    return out


def _redact_sensitive(value: RemoteSourceActionsList) -> list[Any]:
    import capo_mgn.types.remote_source_action

    return [
        capo_mgn.types.remote_source_action._redact_sensitive(item) for item in value
    ]
