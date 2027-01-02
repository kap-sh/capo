"""Generated from Smithy shape ``com.amazonaws.quicksight#IncrementalRefresh``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.lookback_window


class IncrementalRefresh(TypedDict, closed=True):
    lookback_window: "capo_quicksight.types.lookback_window.LookbackWindow"
    """<p>The lookback window setup for an incremental refresh configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IncrementalRefresh) -> dict:
    out: dict = {}
    import capo_quicksight.types.lookback_window

    out["LookbackWindow"] = capo_quicksight.types.lookback_window._serialize_json(
        value["lookback_window"]
    )
    return out


def _deserialize_json(data: dict) -> IncrementalRefresh:
    out: IncrementalRefresh = {}  # type: ignore[typeddict-item]
    if data.get("LookbackWindow") is not None:
        import capo_quicksight.types.lookback_window

        out["lookback_window"] = (
            capo_quicksight.types.lookback_window._deserialize_json(
                data["LookbackWindow"]
            )
        )
    else:
        raise DeserializationError("IncrementalRefresh.lookback_window required")
    return out
