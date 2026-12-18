"""Generated from Smithy shape ``com.amazonaws.outposts#ListOutpostsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.availability_zone_id_list
    import capo_outposts.types.availability_zone_list
    import capo_outposts.types.life_cycle_status_list
    import capo_outposts.types.max_results1000
    import capo_outposts.types.token


class ListOutpostsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_outposts.types.token.Token"]
    max_results: NotRequired["capo_outposts.types.max_results1000.MaxResults1000"]
    life_cycle_status_filter: NotRequired[
        "capo_outposts.types.life_cycle_status_list.LifeCycleStatusList"
    ]
    """<p>Filters the results by the lifecycle status.</p>"""
    availability_zone_filter: NotRequired[
        "capo_outposts.types.availability_zone_list.AvailabilityZoneList"
    ]
    """<p>Filters the results by Availability Zone (for example, <code>us-east-1a</code>).</p>"""
    availability_zone_id_filter: NotRequired[
        "capo_outposts.types.availability_zone_id_list.AvailabilityZoneIdList"
    ]
    """<p>Filters the results by AZ ID (for example, <code>use1-az1</code>).</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListOutpostsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListOutpostsInput:
    out: ListOutpostsInput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("LifeCycleStatusFilter") is not None:
        import capo_outposts.types.life_cycle_status_list

        out["life_cycle_status_filter"] = (
            capo_outposts.types.life_cycle_status_list.deserialize_json(
                data["LifeCycleStatusFilter"]
            )
        )
    if data.get("AvailabilityZoneFilter") is not None:
        import capo_outposts.types.availability_zone_list

        out["availability_zone_filter"] = (
            capo_outposts.types.availability_zone_list.deserialize_json(
                data["AvailabilityZoneFilter"]
            )
        )
    if data.get("AvailabilityZoneIdFilter") is not None:
        import capo_outposts.types.availability_zone_id_list

        out["availability_zone_id_filter"] = (
            capo_outposts.types.availability_zone_id_list.deserialize_json(
                data["AvailabilityZoneIdFilter"]
            )
        )
    return out
