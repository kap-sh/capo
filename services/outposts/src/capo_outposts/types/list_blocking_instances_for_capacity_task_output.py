"""Generated from Smithy shape ``com.amazonaws.outposts#ListBlockingInstancesForCapacityTaskOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.blocking_instances_list
    import capo_outposts.types.token


class ListBlockingInstancesForCapacityTaskOutput(TypedDict, closed=True):
    blocking_instances: NotRequired[
        "capo_outposts.types.blocking_instances_list.BlockingInstancesList"
    ]
    """<p>A list of all running Amazon EC2 instances on the Outpost. Stopping one or more of these instances can free up the capacity needed to run the capacity task.</p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBlockingInstancesForCapacityTaskOutput:
    out: ListBlockingInstancesForCapacityTaskOutput = {}  # type: ignore[typeddict-item]
    if data.get("BlockingInstances") is not None:
        import capo_outposts.types.blocking_instances_list

        out["blocking_instances"] = (
            capo_outposts.types.blocking_instances_list._deserialize_json(
                data["BlockingInstances"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
