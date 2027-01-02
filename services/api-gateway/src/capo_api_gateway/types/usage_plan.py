"""Generated from Smithy shape ``com.amazonaws.apigateway#UsagePlan``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_api_stage
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.quota_settings
    import capo_api_gateway.types.string
    import capo_api_gateway.types.throttle_settings


class UsagePlan(TypedDict, closed=True):
    id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The identifier of a UsagePlan resource.</p>"""
    name: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The name of a usage plan.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description of a usage plan.</p>"""
    api_stages: NotRequired["capo_api_gateway.types.list_of_api_stage.ListOfApiStage"]
    """<p>The associated API stages of a usage plan.</p>"""
    throttle: NotRequired["capo_api_gateway.types.throttle_settings.ThrottleSettings"]
    """<p>A map containing method level throttling information for API stage in a usage plan.</p>"""
    quota: NotRequired["capo_api_gateway.types.quota_settings.QuotaSettings"]
    """<p>The target maximum number of permitted requests per a given unit time interval.</p>"""
    product_code: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The Amazon Web Services Marketplace product identifier to associate with the usage plan as a SaaS product on the Amazon Web Services Marketplace.</p>"""
    tags: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>The collection of tags. Each tag element is associated with a given resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsagePlan:
    out: UsagePlan = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("apiStages") is not None:
        import capo_api_gateway.types.list_of_api_stage

        out["api_stages"] = capo_api_gateway.types.list_of_api_stage._deserialize_json(
            data["apiStages"]
        )
    if data.get("throttle") is not None:
        import capo_api_gateway.types.throttle_settings

        out["throttle"] = capo_api_gateway.types.throttle_settings._deserialize_json(
            data["throttle"]
        )
    if data.get("quota") is not None:
        import capo_api_gateway.types.quota_settings

        out["quota"] = capo_api_gateway.types.quota_settings._deserialize_json(
            data["quota"]
        )
    if data.get("productCode") is not None:
        out["product_code"] = data["productCode"]
    if data.get("tags") is not None:
        import capo_api_gateway.types.map_of_string_to_string

        out["tags"] = capo_api_gateway.types.map_of_string_to_string._deserialize_json(
            data["tags"]
        )
    return out
