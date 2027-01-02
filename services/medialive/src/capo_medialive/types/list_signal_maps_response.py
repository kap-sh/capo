"""Generated from Smithy shape ``com.amazonaws.medialive#ListSignalMapsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_signal_map_summary
    import capo_medialive.types.__string_min1_max2048


class ListSignalMapsResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_medialive.types.__string_min1_max2048.__stringMin1Max2048"
    ]
    """A token used to retrieve the next set of results in paginated list responses."""
    signal_maps: NotRequired[
        "capo_medialive.types.__list_of_signal_map_summary.__listOfSignalMapSummary"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSignalMapsResponse:
    out: ListSignalMapsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("signalMaps") is not None:
        import capo_medialive.types.__list_of_signal_map_summary

        out["signal_maps"] = (
            capo_medialive.types.__list_of_signal_map_summary._deserialize_json(
                data["signalMaps"]
            )
        )
    return out
