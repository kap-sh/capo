"""Generated from Smithy shape ``com.amazonaws.apigateway#SdkType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_sdk_configuration_property
    import capo_api_gateway.types.string


class SdkType(TypedDict, closed=True):
    id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The identifier of an SdkType instance.</p>"""
    friendly_name: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The user-friendly name of an SdkType instance.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description of an SdkType.</p>"""
    configuration_properties: NotRequired[
        "capo_api_gateway.types.list_of_sdk_configuration_property.ListOfSdkConfigurationProperty"
    ]
    """<p>A list of configuration properties of an SdkType.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SdkType:
    out: SdkType = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("friendlyName") is not None:
        out["friendly_name"] = data["friendlyName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("configurationProperties") is not None:
        import capo_api_gateway.types.list_of_sdk_configuration_property

        out["configuration_properties"] = (
            capo_api_gateway.types.list_of_sdk_configuration_property._deserialize_json(
                data["configurationProperties"]
            )
        )
    return out
