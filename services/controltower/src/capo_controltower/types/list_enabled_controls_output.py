"""Generated from Smithy shape ``com.amazonaws.controltower#ListEnabledControlsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.enabled_controls


class ListEnabledControlsOutput(TypedDict, closed=True):
    enabled_controls: "capo_controltower.types.enabled_controls.EnabledControls"
    """<p>Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the accounts it contains.</p>"""
    next_token: NotRequired["str"]
    """<p>Retrieves the next page of results. If the string is empty, the response is the end of the results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEnabledControlsOutput:
    out: ListEnabledControlsOutput = {}  # type: ignore[typeddict-item]
    if data.get("enabledControls") is not None:
        import capo_controltower.types.enabled_controls

        out["enabled_controls"] = (
            capo_controltower.types.enabled_controls._deserialize_json(
                data["enabledControls"]
            )
        )
    else:
        out["enabled_controls"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
