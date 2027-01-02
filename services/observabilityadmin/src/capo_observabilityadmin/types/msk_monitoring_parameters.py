"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#MskMonitoringParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.msk_enhanced_monitoring_level


class MskMonitoringParameters(TypedDict, closed=True):
    enhanced_monitoring: NotRequired[
        "capo_observabilityadmin.types.msk_enhanced_monitoring_level.MskEnhancedMonitoringLevel"
    ]
    """<p> The level of enhanced monitoring for the MSK cluster. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MskMonitoringParameters) -> dict:
    out: dict = {}
    if "enhanced_monitoring" in value:
        import capo_observabilityadmin.types.msk_enhanced_monitoring_level

        out["EnhancedMonitoring"] = (
            capo_observabilityadmin.types.msk_enhanced_monitoring_level._serialize_json(
                value["enhanced_monitoring"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MskMonitoringParameters:
    out: MskMonitoringParameters = {}  # type: ignore[typeddict-item]
    if data.get("EnhancedMonitoring") is not None:
        import capo_observabilityadmin.types.msk_enhanced_monitoring_level

        out["enhanced_monitoring"] = (
            capo_observabilityadmin.types.msk_enhanced_monitoring_level._deserialize_json(
                data["EnhancedMonitoring"]
            )
        )
    return out
