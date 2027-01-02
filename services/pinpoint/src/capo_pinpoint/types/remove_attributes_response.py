"""Generated from Smithy shape ``com.amazonaws.pinpoint#RemoveAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.attributes_resource


class RemoveAttributesResponse(TypedDict, closed=True):
    attributes_resource: NotRequired[
        "capo_pinpoint.types.attributes_resource.AttributesResource"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoveAttributesResponse:
    out: RemoveAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AttributesResource") is not None:
        import capo_pinpoint.types.attributes_resource

        out["attributes_resource"] = (
            capo_pinpoint.types.attributes_resource._deserialize_json(
                data["AttributesResource"]
            )
        )
    return out
