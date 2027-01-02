"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListObjectTypeAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_object_type_attributes_list
    import capo_customer_profiles.types.token


class ListObjectTypeAttributesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_customer_profiles.types.list_object_type_attributes_list.ListObjectTypeAttributesList"
    ]
    """<p>The items returned as part of the response.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListObjectTypeAttributesResponse:
    out: ListObjectTypeAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.list_object_type_attributes_list

        out["items"] = (
            capo_customer_profiles.types.list_object_type_attributes_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
