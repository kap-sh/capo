"""Generated from Smithy shape ``com.amazonaws.apigateway#ApiKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.boolean
    import capo_api_gateway.types.list_of_string
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.string
    import capo_api_gateway.types.timestamp


class ApiKey(TypedDict, closed=True):
    id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The identifier of the API Key.</p>"""
    value: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The value of the API Key.</p>"""
    name: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The name of the API Key.</p>"""
    customer_id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>An Amazon Web Services Marketplace customer identifier, when integrating with the Amazon Web Services SaaS Marketplace.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description of the API Key.</p>"""
    enabled: "capo_api_gateway.types.boolean.Boolean"
    """<p>Specifies whether the API Key can be used by callers.</p>"""
    created_date: NotRequired["capo_api_gateway.types.timestamp.Timestamp"]
    """<p>The timestamp when the API Key was created.</p>"""
    last_updated_date: NotRequired["capo_api_gateway.types.timestamp.Timestamp"]
    """<p>The timestamp when the API Key was last updated.</p>"""
    stage_keys: NotRequired["capo_api_gateway.types.list_of_string.ListOfString"]
    """<p>A list of Stage resources that are associated with the ApiKey resource.</p>"""
    tags: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>The collection of tags. Each tag element is associated with a given resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiKey:
    out: ApiKey = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("customerId") is not None:
        out["customer_id"] = data["customerId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("createdDate") is not None:
        import capo_api_gateway.types.timestamp

        out["created_date"] = capo_api_gateway.types.timestamp._deserialize_json(
            data["createdDate"]
        )
    if data.get("lastUpdatedDate") is not None:
        import capo_api_gateway.types.timestamp

        out["last_updated_date"] = capo_api_gateway.types.timestamp._deserialize_json(
            data["lastUpdatedDate"]
        )
    if data.get("stageKeys") is not None:
        import capo_api_gateway.types.list_of_string

        out["stage_keys"] = capo_api_gateway.types.list_of_string._deserialize_json(
            data["stageKeys"]
        )
    if data.get("tags") is not None:
        import capo_api_gateway.types.map_of_string_to_string

        out["tags"] = capo_api_gateway.types.map_of_string_to_string._deserialize_json(
            data["tags"]
        )
    return out
