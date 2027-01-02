"""Generated from Smithy shape ``com.amazonaws.iot#ListV2LoggingLevelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.log_target_type
    import capo_iot.types.next_token
    import capo_iot.types.skyfall_max_results


class ListV2LoggingLevelsRequest(TypedDict, closed=True):
    target_type: NotRequired["capo_iot.types.log_target_type.LogTargetType"]
    """<p>The type of resource for which you are configuring logging. Must be <code>DEFAULT</code>, <code>THING_GROUP</code>, <code>CLIENT_ID</code>, <code>SOURCE_IP</code>, or <code>PRINCIPAL_ID</code>.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.</p>"""
    max_results: NotRequired["capo_iot.types.skyfall_max_results.SkyfallMaxResults"]
    """<p>The maximum number of results to return at one time.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListV2LoggingLevelsRequest) -> dict:
    out: dict = {}
    return out
