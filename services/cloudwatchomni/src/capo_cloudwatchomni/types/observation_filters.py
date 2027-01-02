"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.intelligence_service_name_list
    import capo_cloudwatchomni.types.intelligence_time_range
    import capo_cloudwatchomni.types.observation_severity_list
    import capo_cloudwatchomni.types.observation_status_list


class ObservationFilters(TypedDict, closed=True):
    status: NotRequired[
        "capo_cloudwatchomni.types.observation_status_list.ObservationStatusList"
    ]
    """Match observations in any of these statuses."""
    severity: NotRequired[
        "capo_cloudwatchomni.types.observation_severity_list.ObservationSeverityList"
    ]
    """Match observations at any of these severities."""
    services: NotRequired[
        "capo_cloudwatchomni.types.intelligence_service_name_list.IntelligenceServiceNameList"
    ]
    """Match observations affecting any of these services."""
    time_range: NotRequired[
        "capo_cloudwatchomni.types.intelligence_time_range.IntelligenceTimeRange"
    ]
    """Match observations whose lifetime overlaps this range — those created at or before end and last updated at or after start."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ObservationFilters) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_cloudwatchomni.types.observation_status_list

        out["status"] = (
            capo_cloudwatchomni.types.observation_status_list._serialize_cbor(
                value["status"]
            )
        )
    if "severity" in value:
        import capo_cloudwatchomni.types.observation_severity_list

        out["severity"] = (
            capo_cloudwatchomni.types.observation_severity_list._serialize_cbor(
                value["severity"]
            )
        )
    if "services" in value:
        import capo_cloudwatchomni.types.intelligence_service_name_list

        out["services"] = (
            capo_cloudwatchomni.types.intelligence_service_name_list._serialize_cbor(
                value["services"]
            )
        )
    if "time_range" in value:
        import capo_cloudwatchomni.types.intelligence_time_range

        out["timeRange"] = (
            capo_cloudwatchomni.types.intelligence_time_range._serialize_cbor(
                value["time_range"]
            )
        )
    return out
