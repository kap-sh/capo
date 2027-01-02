"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchGetObjectAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.attribute_key_and_value_list


class BatchGetObjectAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_clouddirectory.types.attribute_key_and_value_list.AttributeKeyAndValueList"
    ]
    """<p>The attribute values that are associated with an object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetObjectAttributesResponse:
    out: BatchGetObjectAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_clouddirectory.types.attribute_key_and_value_list

        out["attributes"] = (
            capo_clouddirectory.types.attribute_key_and_value_list._deserialize_json(
                data["Attributes"]
            )
        )
    return out
