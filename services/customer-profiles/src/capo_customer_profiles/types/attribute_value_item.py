"""Generated from Smithy shape ``com.amazonaws.customerprofiles#AttributeValueItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.string1_to255


class AttributeValueItem(TypedDict, closed=True):
    value: NotRequired["capo_customer_profiles.types.string1_to255.string1To255"]
    """<p>An individual value belonging to the given attribute.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttributeValueItem:
    out: AttributeValueItem = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
