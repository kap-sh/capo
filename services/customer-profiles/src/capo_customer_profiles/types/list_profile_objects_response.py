"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListProfileObjectsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.profile_object_list
    import capo_customer_profiles.types.token


class ListProfileObjectsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_customer_profiles.types.profile_object_list.ProfileObjectList"
    ]
    """<p>The list of ListProfileObject instances.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous call to ListProfileObjects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfileObjectsResponse:
    out: ListProfileObjectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.profile_object_list

        out["items"] = (
            capo_customer_profiles.types.profile_object_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListProfileObjectsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_customer_profiles.types.profile_object_list

        out["items"] = (
            capo_customer_profiles.types.profile_object_list._redact_sensitive(
                value["items"]
            )
        )
    return out
