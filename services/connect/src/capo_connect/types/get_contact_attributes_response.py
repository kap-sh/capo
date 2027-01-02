"""Generated from Smithy shape ``com.amazonaws.connect#GetContactAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.attributes


class GetContactAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired["capo_connect.types.attributes.Attributes"]
    """<p>Information about the attributes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetContactAttributesResponse:
    out: GetContactAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_connect.types.attributes

        out["attributes"] = capo_connect.types.attributes._deserialize_json(
            data["Attributes"]
        )
    return out
