"""Generated from Smithy shape ``com.amazonaws.iot#RelatedResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.resource_identifier
    import capo_iot.types.resource_type
    import capo_iot.types.string_map


class RelatedResource(TypedDict, closed=True):
    resource_type: NotRequired["capo_iot.types.resource_type.ResourceType"]
    """<p>The type of resource.</p>"""
    resource_identifier: NotRequired[
        "capo_iot.types.resource_identifier.ResourceIdentifier"
    ]
    """<p>Information that identifies the resource.</p>"""
    additional_info: NotRequired["capo_iot.types.string_map.StringMap"]
    """<p>Other information about the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RelatedResource:
    out: RelatedResource = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        import capo_iot.types.resource_type

        out["resource_type"] = capo_iot.types.resource_type._deserialize_json(
            data["resourceType"]
        )
    if data.get("resourceIdentifier") is not None:
        import capo_iot.types.resource_identifier

        out["resource_identifier"] = (
            capo_iot.types.resource_identifier._deserialize_json(
                data["resourceIdentifier"]
            )
        )
    if data.get("additionalInfo") is not None:
        import capo_iot.types.string_map

        out["additional_info"] = capo_iot.types.string_map._deserialize_json(
            data["additionalInfo"]
        )
    return out
