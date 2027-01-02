"""Generated from Smithy shape ``com.amazonaws.managedblockchain#LogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.enabled


class LogConfiguration(TypedDict, closed=True):
    enabled: NotRequired["capo_managedblockchain.types.enabled.Enabled"]
    """<p>Indicates whether logging is enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogConfiguration) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> LogConfiguration:
    out: LogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
