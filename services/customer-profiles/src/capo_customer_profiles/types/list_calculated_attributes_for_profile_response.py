"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListCalculatedAttributesForProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.calculated_attributes_for_profile_list
    import capo_customer_profiles.types.token


class ListCalculatedAttributesForProfileResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_customer_profiles.types.calculated_attributes_for_profile_list.CalculatedAttributesForProfileList"
    ]
    """<p>The list of calculated attributes.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous call to ListCalculatedAttributesForProfile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCalculatedAttributesForProfileResponse:
    out: ListCalculatedAttributesForProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.calculated_attributes_for_profile_list

        out["items"] = (
            capo_customer_profiles.types.calculated_attributes_for_profile_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
