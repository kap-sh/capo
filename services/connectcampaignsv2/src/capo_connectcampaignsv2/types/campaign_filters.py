"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#CampaignFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.instance_id_filter


class CampaignFilters(TypedDict, closed=True):
    instance_id_filter: NotRequired[
        "capo_connectcampaignsv2.types.instance_id_filter.InstanceIdFilter"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CampaignFilters) -> dict:
    out: dict = {}
    if "instance_id_filter" in value:
        import capo_connectcampaignsv2.types.instance_id_filter

        out["instanceIdFilter"] = (
            capo_connectcampaignsv2.types.instance_id_filter._serialize_json(
                value["instance_id_filter"]
            )
        )
    return out
