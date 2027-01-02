"""Generated from Smithy shape ``com.amazonaws.mgn#ScopeTagsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.scope_tag_key
    import capo_mgn.types.scope_tag_value

ScopeTagsMap: TypeAlias = dict[
    "capo_mgn.types.scope_tag_key.ScopeTagKey",
    "capo_mgn.types.scope_tag_value.ScopeTagValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ScopeTagsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> ScopeTagsMap:
    out: ScopeTagsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
