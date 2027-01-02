"""Generated from Smithy shape ``com.amazonaws.glue#ListIntegrationResourcePropertiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.integration_resource_property_list
    import capo_glue.types.string4096


class ListIntegrationResourcePropertiesResponse(TypedDict, closed=True):
    integration_resource_property_list: NotRequired[
        "capo_glue.types.integration_resource_property_list.IntegrationResourcePropertyList"
    ]
    """<p>A list of integration resource property meeting the filter criteria.</p>"""
    marker: NotRequired["capo_glue.types.string4096.String4096"]
    """<p>This is the pagination token for the next page.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListIntegrationResourcePropertiesResponse:
    out: ListIntegrationResourcePropertiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationResourcePropertyList") is not None:
        import capo_glue.types.integration_resource_property_list

        out["integration_resource_property_list"] = (
            capo_glue.types.integration_resource_property_list._deserialize_aws_json_1_1(
                data["IntegrationResourcePropertyList"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
