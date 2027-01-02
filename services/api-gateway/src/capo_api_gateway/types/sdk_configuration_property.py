"""Generated from Smithy shape ``com.amazonaws.apigateway#SdkConfigurationProperty``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.boolean
    import capo_api_gateway.types.string


class SdkConfigurationProperty(TypedDict, closed=True):
    name: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The name of a an SdkType configuration property.</p>"""
    friendly_name: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The user-friendly name of an SdkType configuration property.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description of an SdkType configuration property.</p>"""
    required: "capo_api_gateway.types.boolean.Boolean"
    """<p>A boolean flag of an SdkType configuration property to indicate if the associated SDK configuration property is required (<code>true</code>) or not (<code>false</code>).</p>"""
    default_value: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The default value of an SdkType configuration property.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SdkConfigurationProperty:
    out: SdkConfigurationProperty = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("friendlyName") is not None:
        out["friendly_name"] = data["friendlyName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("required") is not None:
        out["required"] = data["required"]
    else:
        out["required"] = False
    if data.get("defaultValue") is not None:
        out["default_value"] = data["defaultValue"]
    return out
