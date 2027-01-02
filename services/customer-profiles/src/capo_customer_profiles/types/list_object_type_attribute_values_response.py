"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListObjectTypeAttributeValuesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_object_type_attribute_values_list
    import capo_customer_profiles.types.token


class ListObjectTypeAttributeValuesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_customer_profiles.types.list_object_type_attribute_values_list.ListObjectTypeAttributeValuesList"
    ]
    """<p>A list of unique attribute values sorted on the basis of LastUpdatedAt. </p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous call to call ListObjectTypeAttributeValues. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListObjectTypeAttributeValuesResponse:
    out: ListObjectTypeAttributeValuesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.list_object_type_attribute_values_list

        out["items"] = (
            capo_customer_profiles.types.list_object_type_attribute_values_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListObjectTypeAttributeValuesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_customer_profiles.types.list_object_type_attribute_values_list

        out["items"] = (
            capo_customer_profiles.types.list_object_type_attribute_values_list._redact_sensitive(
                value["items"]
            )
        )
    return out
