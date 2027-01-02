"""Generated from Smithy shape ``com.amazonaws.outposts#StartOutpostDecommissionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.blocking_resource_type_list
    import capo_outposts.types.decommission_request_status


class StartOutpostDecommissionOutput(TypedDict, closed=True):
    status: NotRequired[
        "capo_outposts.types.decommission_request_status.DecommissionRequestStatus"
    ]
    """<p>The status of the decommission request.</p>"""
    blocking_resource_types: NotRequired[
        "capo_outposts.types.blocking_resource_type_list.BlockingResourceTypeList"
    ]
    """<p>The resources still associated with the Outpost that you are decommissioning.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartOutpostDecommissionOutput:
    out: StartOutpostDecommissionOutput = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_outposts.types.decommission_request_status

        out["status"] = (
            capo_outposts.types.decommission_request_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("BlockingResourceTypes") is not None:
        import capo_outposts.types.blocking_resource_type_list

        out["blocking_resource_types"] = (
            capo_outposts.types.blocking_resource_type_list._deserialize_json(
                data["BlockingResourceTypes"]
            )
        )
    return out
