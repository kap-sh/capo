"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetOfferingStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.offering_status_map
    import capo_device_farm.types.pagination_token


class GetOfferingStatusResult(TypedDict, closed=True):
    current: NotRequired["capo_device_farm.types.offering_status_map.OfferingStatusMap"]
    """<p>When specified, gets the offering status for the current period.</p>"""
    next_period: NotRequired[
        "capo_device_farm.types.offering_status_map.OfferingStatusMap"
    ]
    """<p>When specified, gets the offering status for the next period.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetOfferingStatusResult:
    out: GetOfferingStatusResult = {}  # type: ignore[typeddict-item]
    if data.get("current") is not None:
        import capo_device_farm.types.offering_status_map

        out["current"] = (
            capo_device_farm.types.offering_status_map._deserialize_aws_json_1_1(
                data["current"]
            )
        )
    if data.get("nextPeriod") is not None:
        import capo_device_farm.types.offering_status_map

        out["next_period"] = (
            capo_device_farm.types.offering_status_map._deserialize_aws_json_1_1(
                data["nextPeriod"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
