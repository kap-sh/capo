"""Generated from Smithy shape ``com.amazonaws.quicksight#RefreshConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.incremental_refresh


class RefreshConfiguration(TypedDict, closed=True):
    incremental_refresh: "capo_quicksight.types.incremental_refresh.IncrementalRefresh"
    """<p>The incremental refresh for the dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RefreshConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.incremental_refresh

    out["IncrementalRefresh"] = (
        capo_quicksight.types.incremental_refresh._serialize_json(
            value["incremental_refresh"]
        )
    )
    return out


def _deserialize_json(data: dict) -> RefreshConfiguration:
    out: RefreshConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("IncrementalRefresh") is not None:
        import capo_quicksight.types.incremental_refresh

        out["incremental_refresh"] = (
            capo_quicksight.types.incremental_refresh._deserialize_json(
                data["IncrementalRefresh"]
            )
        )
    else:
        raise DeserializationError("RefreshConfiguration.incremental_refresh required")
    return out
