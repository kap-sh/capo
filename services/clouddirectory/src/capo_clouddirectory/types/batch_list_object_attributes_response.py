"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchListObjectAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_key_and_value_list
    import capo_clouddirectory.types.next_token


class BatchListObjectAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_clouddirectory.types.attribute_key_and_value_list.AttributeKeyAndValueList"
    ]
    """<p>The attributes map that is associated with the object. <code>AttributeArn</code> is the key; attribute value is the value.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchListObjectAttributesResponse:
    out: BatchListObjectAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_clouddirectory.types.attribute_key_and_value_list

        out["attributes"] = (
            capo_clouddirectory.types.attribute_key_and_value_list._deserialize_json(
                data["Attributes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
