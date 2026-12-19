"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointUrlParameter``."""

from typing_extensions import NotRequired, TypedDict


class ApiEndpointUrlParameter(TypedDict, closed=True):
    name: "str"
    """<p>The name of the parameter. Must match a placeholder in the endpoint URL.</p>"""
    description: NotRequired["str"]
    """<p>A human-readable description of the parameter.</p>"""
    default_value: NotRequired["str"]
    """<p>The default value for the parameter if you do not provide one.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiEndpointUrlParameter) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "default_value" in value:
        out["defaultValue"] = value["default_value"]
    return out


def deserialize_json(data: dict) -> ApiEndpointUrlParameter:
    out: ApiEndpointUrlParameter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("defaultValue") is not None:
        out["default_value"] = data["defaultValue"]
    return out
