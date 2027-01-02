"""Generated from Smithy shape ``com.amazonaws.pricing#AttributeValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pricing.types.string


class AttributeValue(TypedDict, closed=True):
    value: NotRequired["capo_pricing.types.string.String"]
    """<p>The specific value of an <code>attributeName</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AttributeValue:
    out: AttributeValue = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
