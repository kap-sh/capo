"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListIntentTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.intent_type_group_list
    import capo_customer_profiles.types.token


class ListIntentTypesResponse(TypedDict, closed=True):
    items: "capo_customer_profiles.types.intent_type_group_list.IntentTypeGroupList"
    """<p>A list of intent types, grouped by intent domain.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListIntentTypesResponse) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.intent_type_group_list

    out["Items"] = capo_customer_profiles.types.intent_type_group_list.serialize_json(
        value["items"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListIntentTypesResponse:
    out: ListIntentTypesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.intent_type_group_list

        out["items"] = (
            capo_customer_profiles.types.intent_type_group_list.deserialize_json(
                data["Items"]
            )
        )
    else:
        out["items"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
