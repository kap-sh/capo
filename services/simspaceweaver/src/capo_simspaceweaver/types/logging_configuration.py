"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#LoggingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_simspaceweaver.types.log_destinations


class LoggingConfiguration(TypedDict, closed=True):
    destinations: NotRequired[
        "capo_simspaceweaver.types.log_destinations.LogDestinations"
    ]
    """<p>A list of the locations where SimSpace Weaver sends simulation log data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LoggingConfiguration:
    out: LoggingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Destinations") is not None:
        import capo_simspaceweaver.types.log_destinations

        out["destinations"] = (
            capo_simspaceweaver.types.log_destinations._deserialize_json(
                data["Destinations"]
            )
        )
    return out
