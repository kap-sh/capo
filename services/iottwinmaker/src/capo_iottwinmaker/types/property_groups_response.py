"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#PropertyGroupsResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.name
    import capo_iottwinmaker.types.property_group_response

PropertyGroupsResponse: TypeAlias = dict[
    "capo_iottwinmaker.types.name.Name",
    "capo_iottwinmaker.types.property_group_response.PropertyGroupResponse",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PropertyGroupsResponse:
    out: PropertyGroupsResponse = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iottwinmaker.types.property_group_response

        out[key] = capo_iottwinmaker.types.property_group_response._deserialize_json(
            value
        )
    return out
