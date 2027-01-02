"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#ListDeviceResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.next_token
    import capo_snow_device_management.types.resource_summary_list


class ListDeviceResourcesOutput(TypedDict, closed=True):
    resources: NotRequired[
        "capo_snow_device_management.types.resource_summary_list.ResourceSummaryList"
    ]
    """<p>A structure defining the resource's type, Amazon Resource Name (ARN), and ID.</p>"""
    next_token: NotRequired["capo_snow_device_management.types.next_token.NextToken"]
    """<p>A pagination token to continue to the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDeviceResourcesOutput:
    out: ListDeviceResourcesOutput = {}  # type: ignore[typeddict-item]
    if data.get("resources") is not None:
        import capo_snow_device_management.types.resource_summary_list

        out["resources"] = (
            capo_snow_device_management.types.resource_summary_list._deserialize_json(
                data["resources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
