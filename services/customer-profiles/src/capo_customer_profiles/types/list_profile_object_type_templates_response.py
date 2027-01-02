"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListProfileObjectTypeTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.profile_object_type_template_list
    import capo_customer_profiles.types.token


class ListProfileObjectTypeTemplatesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_customer_profiles.types.profile_object_type_template_list.ProfileObjectTypeTemplateList"
    ]
    """<p>The list of ListProfileObjectType template instances.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous ListObjectTypeTemplates API call. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfileObjectTypeTemplatesResponse:
    out: ListProfileObjectTypeTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.profile_object_type_template_list

        out["items"] = (
            capo_customer_profiles.types.profile_object_type_template_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
