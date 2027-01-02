"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.list_of__string


class UpdateAttributesRequest(TypedDict, closed=True):
    blacklist: NotRequired["capo_pinpoint.types.list_of__string.ListOf__string"]
    """<p>An array of the attributes to remove from all the endpoints that are associated with the application. The array can specify the complete, exact name of each attribute to remove or it can specify a glob pattern that an attribute name must match in order for the attribute to be removed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAttributesRequest) -> dict:
    out: dict = {}
    if "blacklist" in value:
        import capo_pinpoint.types.list_of__string

        out["Blacklist"] = capo_pinpoint.types.list_of__string._serialize_json(
            value["blacklist"]
        )
    return out
