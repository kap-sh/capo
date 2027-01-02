"""Generated from Smithy shape ``com.amazonaws.appconfig#DeploymentStrategies``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.deployment_strategy_list
    import capo_appconfig.types.next_token


class DeploymentStrategies(TypedDict, closed=True):
    items: NotRequired[
        "capo_appconfig.types.deployment_strategy_list.DeploymentStrategyList"
    ]
    """<p>The elements from this collection.</p>"""
    next_token: NotRequired["capo_appconfig.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeploymentStrategies:
    out: DeploymentStrategies = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_appconfig.types.deployment_strategy_list

        out["items"] = capo_appconfig.types.deployment_strategy_list._deserialize_json(
            data["Items"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
