"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#GetServerStrategiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.server_strategies


class GetServerStrategiesResponse(TypedDict, closed=True):
    server_strategies: NotRequired[
        "capo_migrationhubstrategy.types.server_strategies.ServerStrategies"
    ]
    """<p> A list of strategy recommendations for the server. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServerStrategiesResponse:
    out: GetServerStrategiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("serverStrategies") is not None:
        import capo_migrationhubstrategy.types.server_strategies

        out["server_strategies"] = (
            capo_migrationhubstrategy.types.server_strategies._deserialize_json(
                data["serverStrategies"]
            )
        )
    return out
