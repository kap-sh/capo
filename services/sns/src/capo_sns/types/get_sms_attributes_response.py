"""Generated from Smithy shape ``com.amazonaws.sns#GetSMSAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.map_string_to_string


class GetSMSAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired["capo_sns.types.map_string_to_string.MapStringToString"]
    """<p>The SMS attribute names and their values.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetSMSAttributesResponse:
    out: GetSMSAttributesResponse = {}  # type: ignore[typeddict-item]
    child_attributes = el.find("attributes")
    if child_attributes is not None:
        import capo_sns.types.map_string_to_string

        out["attributes"] = capo_sns.types.map_string_to_string._deserialize_query(
            child_attributes
        )
    return out
