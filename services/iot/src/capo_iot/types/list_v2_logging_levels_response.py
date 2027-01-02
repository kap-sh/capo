"""Generated from Smithy shape ``com.amazonaws.iot#ListV2LoggingLevelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.log_target_configurations
    import capo_iot.types.next_token


class ListV2LoggingLevelsResponse(TypedDict, closed=True):
    log_target_configurations: NotRequired[
        "capo_iot.types.log_target_configurations.LogTargetConfigurations"
    ]
    """<p>The logging configuration for a target.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListV2LoggingLevelsResponse:
    out: ListV2LoggingLevelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("logTargetConfigurations") is not None:
        import capo_iot.types.log_target_configurations

        out["log_target_configurations"] = (
            capo_iot.types.log_target_configurations._deserialize_json(
                data["logTargetConfigurations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
