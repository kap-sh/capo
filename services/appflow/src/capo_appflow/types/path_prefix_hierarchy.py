"""Generated from Smithy shape ``com.amazonaws.appflow#PathPrefixHierarchy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.path_prefix

PathPrefixHierarchy: TypeAlias = list["capo_appflow.types.path_prefix.PathPrefix"]


# --- restJson1 ser/de ---
def _serialize_json(value: PathPrefixHierarchy) -> list:
    import capo_appflow.types.path_prefix

    out: list = []
    for item in value:
        out.append(capo_appflow.types.path_prefix._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PathPrefixHierarchy:
    import capo_appflow.types.path_prefix

    out: PathPrefixHierarchy = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.path_prefix._deserialize_json(item))
    return out
