"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#InstanceIdFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.instance_id
    import capo_connectcampaignsv2.types.instance_id_filter_operator


class InstanceIdFilter(TypedDict, closed=True):
    value: "capo_connectcampaignsv2.types.instance_id.InstanceId"
    operator: "capo_connectcampaignsv2.types.instance_id_filter_operator.InstanceIdFilterOperator"


# --- restJson1 ser/de ---
def _serialize_json(value: InstanceIdFilter) -> dict:
    out: dict = {}
    out["value"] = value["value"]
    out["operator"] = value["operator"]
    return out
