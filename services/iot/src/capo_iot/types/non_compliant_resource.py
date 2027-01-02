"""Generated from Smithy shape ``com.amazonaws.iot#NonCompliantResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.resource_identifier
    import capo_iot.types.resource_type
    import capo_iot.types.string_map


class NonCompliantResource(TypedDict, closed=True):
    resource_type: NotRequired["capo_iot.types.resource_type.ResourceType"]
    """<p>The type of the noncompliant resource.</p>"""
    resource_identifier: NotRequired[
        "capo_iot.types.resource_identifier.ResourceIdentifier"
    ]
    """<p>Information that identifies the noncompliant resource.</p>"""
    additional_info: NotRequired["capo_iot.types.string_map.StringMap"]
    """<p>Other information about the noncompliant resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NonCompliantResource:
    out: NonCompliantResource = {}  # type: ignore[typeddict-item]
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
