"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#LogDeliveryParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.log_types


class LogDeliveryParameters(TypedDict, closed=True):
    log_types: NotRequired["capo_observabilityadmin.types.log_types.LogTypes"]
    """<p>The types of logs to collect from the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogDeliveryParameters) -> dict:
    out: dict = {}
    if "log_types" in value:
        import capo_observabilityadmin.types.log_types

        out["LogTypes"] = capo_observabilityadmin.types.log_types._serialize_json(
            value["log_types"]
        )
    return out


def _deserialize_json(data: dict) -> LogDeliveryParameters:
    out: LogDeliveryParameters = {}  # type: ignore[typeddict-item]
    if data.get("LogTypes") is not None:
        import capo_observabilityadmin.types.log_types

        out["log_types"] = capo_observabilityadmin.types.log_types._deserialize_json(
            data["LogTypes"]
        )
    return out
