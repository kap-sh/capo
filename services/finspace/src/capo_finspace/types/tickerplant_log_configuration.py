"""Generated from Smithy shape ``com.amazonaws.finspace#TickerplantLogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.tickerplant_log_volumes


class TickerplantLogConfiguration(TypedDict, closed=True):
    tickerplant_log_volumes: NotRequired[
        "capo_finspace.types.tickerplant_log_volumes.TickerplantLogVolumes"
    ]
    """<p> The name of the volumes for tickerplant logs. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TickerplantLogConfiguration) -> dict:
    out: dict = {}
    if "tickerplant_log_volumes" in value:
        import capo_finspace.types.tickerplant_log_volumes

        out["tickerplantLogVolumes"] = (
            capo_finspace.types.tickerplant_log_volumes._serialize_json(
                value["tickerplant_log_volumes"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TickerplantLogConfiguration:
    out: TickerplantLogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("tickerplantLogVolumes") is not None:
        import capo_finspace.types.tickerplant_log_volumes

        out["tickerplant_log_volumes"] = (
            capo_finspace.types.tickerplant_log_volumes._deserialize_json(
                data["tickerplantLogVolumes"]
            )
        )
    return out
