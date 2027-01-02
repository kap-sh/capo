"""Generated from Smithy shape ``com.amazonaws.apigateway#CreateUsagePlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_api_stage
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.quota_settings
    import capo_api_gateway.types.string
    import capo_api_gateway.types.throttle_settings


class CreateUsagePlanRequest(TypedDict, closed=True):
    name: "capo_api_gateway.types.string.String"
    """<p>The name of the usage plan.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description of the usage plan.</p>"""
    api_stages: NotRequired["capo_api_gateway.types.list_of_api_stage.ListOfApiStage"]
    """<p>The associated API stages of the usage plan.</p>"""
    throttle: NotRequired["capo_api_gateway.types.throttle_settings.ThrottleSettings"]
    """<p>The throttling limits of the usage plan.</p>"""
    quota: NotRequired["capo_api_gateway.types.quota_settings.QuotaSettings"]
    """<p>The quota of the usage plan.</p>"""
    tags: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters and must not start with <code>aws:</code>. The tag value can be up to 256 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateUsagePlanRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "api_stages" in value:
        import capo_api_gateway.types.list_of_api_stage

        out["apiStages"] = capo_api_gateway.types.list_of_api_stage._serialize_json(
            value["api_stages"]
        )
    if "throttle" in value:
        import capo_api_gateway.types.throttle_settings

        out["throttle"] = capo_api_gateway.types.throttle_settings._serialize_json(
            value["throttle"]
        )
    if "quota" in value:
        import capo_api_gateway.types.quota_settings

        out["quota"] = capo_api_gateway.types.quota_settings._serialize_json(
            value["quota"]
        )
    if "tags" in value:
        import capo_api_gateway.types.map_of_string_to_string

        out["tags"] = capo_api_gateway.types.map_of_string_to_string._serialize_json(
            value["tags"]
        )
    return out
