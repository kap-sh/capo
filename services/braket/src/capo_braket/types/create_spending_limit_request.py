"""Generated from Smithy shape ``com.amazonaws.braket#CreateSpendingLimitRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_braket.types.device_arn
    import capo_braket.types.string64
    import capo_braket.types.tags_map
    import capo_braket.types.time_period


class CreateSpendingLimitRequest(TypedDict, closed=True):
    client_token: "capo_braket.types.string64.String64"
    """<p>A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Braket ignores the request, but does not return an error.</p>"""
    device_arn: "capo_braket.types.device_arn.DeviceArn"
    """<p>The Amazon Resource Name (ARN) of the quantum device to apply the spending limit to.</p>"""
    spending_limit: "str"
    """<p>The maximum amount that can be spent on the specified device, in USD.</p>"""
    time_period: NotRequired["capo_braket.types.time_period.TimePeriod"]
    """<p>The time period during which the spending limit is active, including start and end dates.</p>"""
    tags: NotRequired["capo_braket.types.tags_map.TagsMap"]
    """<p>The tags to apply to the spending limit. Each tag consists of a key and an optional value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSpendingLimitRequest) -> dict:
    out: dict = {}
    out["clientToken"] = value["client_token"]
    out["deviceArn"] = value["device_arn"]
    out["spendingLimit"] = value["spending_limit"]
    if "time_period" in value:
        import capo_braket.types.time_period

        out["timePeriod"] = capo_braket.types.time_period._serialize_json(
            value["time_period"]
        )
    if "tags" in value:
        import capo_braket.types.tags_map

        out["tags"] = capo_braket.types.tags_map._serialize_json(value["tags"])
    return out
