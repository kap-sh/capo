"""Generated from Smithy shape ``com.amazonaws.efs#MountSessionEndpoints``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.mount_session_endpoint

MountSessionEndpoints: TypeAlias = list[
    "capo_efs.types.mount_session_endpoint.MountSessionEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MountSessionEndpoints:
    import capo_efs.types.mount_session_endpoint

    out: MountSessionEndpoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_efs.types.mount_session_endpoint._deserialize_json(item))
    return out


def _redact_sensitive(value: MountSessionEndpoints) -> list[Any]:
    import capo_efs.types.mount_session_endpoint

    return [
        capo_efs.types.mount_session_endpoint._redact_sensitive(item) for item in value
    ]
