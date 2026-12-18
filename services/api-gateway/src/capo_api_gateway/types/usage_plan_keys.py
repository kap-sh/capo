"""Generated from Smithy shape ``com.amazonaws.apigateway#UsagePlanKeys``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_usage_plan_key
    import capo_api_gateway.types.string


class UsagePlanKeys(TypedDict, closed=True):
    items: NotRequired[
        "capo_api_gateway.types.list_of_usage_plan_key.ListOfUsagePlanKey"
    ]
    """<p>The current page of elements from this collection.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UsagePlanKeys) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_api_gateway.types.list_of_usage_plan_key

        out["item"] = capo_api_gateway.types.list_of_usage_plan_key.serialize_json(
            value["items"]
        )
    return out


def deserialize_json(data: dict) -> UsagePlanKeys:
    out: UsagePlanKeys = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_api_gateway.types.list_of_usage_plan_key

        out["items"] = capo_api_gateway.types.list_of_usage_plan_key.deserialize_json(
            data["item"]
        )
    if data.get("position") is not None:
        out["position"] = data["position"]
    return out
