"""Generated from Smithy shape ``com.amazonaws.iotwireless#AdvancedConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wi_fi_cellular


class AdvancedConfiguration(TypedDict, closed=True):
    wi_fi_cellular: NotRequired["capo_iot_wireless.types.wi_fi_cellular.WiFiCellular"]
    """<p>Configuration for WiFi and cellular-based location estimate payloads resolved by HERE's solvers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AdvancedConfiguration) -> dict:
    out: dict = {}
    if "wi_fi_cellular" in value:
        import capo_iot_wireless.types.wi_fi_cellular

        out["WiFiCellular"] = capo_iot_wireless.types.wi_fi_cellular._serialize_json(
            value["wi_fi_cellular"]
        )
    return out
