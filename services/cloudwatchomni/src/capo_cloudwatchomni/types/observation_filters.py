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
def serialize_cbor(value: ObservationFilters) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_cloudwatchomni.types.observation_status_list

        out["status"] = (
            capo_cloudwatchomni.types.observation_status_list.serialize_cbor(
                value["status"]
            )
        )
    if "severity" in value:
        import capo_cloudwatchomni.types.observation_severity_list

        out["severity"] = (
            capo_cloudwatchomni.types.observation_severity_list.serialize_cbor(
                value["severity"]
            )
        )
    if "services" in value:
        import capo_cloudwatchomni.types.intelligence_service_name_list

        out["services"] = (
            capo_cloudwatchomni.types.intelligence_service_name_list.serialize_cbor(
                value["services"]
            )
        )
    if "time_range" in value:
        import capo_cloudwatchomni.types.intelligence_time_range

        out["timeRange"] = (
            capo_cloudwatchomni.types.intelligence_time_range.serialize_cbor(
                value["time_range"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> ObservationFilters:
    out: ObservationFilters = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_cloudwatchomni.types.observation_status_list

        out["status"] = (
            capo_cloudwatchomni.types.observation_status_list.deserialize_cbor(
                data["status"]
            )
        )
    if data.get("severity") is not None:
        import capo_cloudwatchomni.types.observation_severity_list

        out["severity"] = (
            capo_cloudwatchomni.types.observation_severity_list.deserialize_cbor(
                data["severity"]
            )
        )
    if data.get("services") is not None:
        import capo_cloudwatchomni.types.intelligence_service_name_list

        out["services"] = (
            capo_cloudwatchomni.types.intelligence_service_name_list.deserialize_cbor(
                data["services"]
            )
        )
    if data.get("timeRange") is not None:
        import capo_cloudwatchomni.types.intelligence_time_range

        out["time_range"] = (
            capo_cloudwatchomni.types.intelligence_time_range.deserialize_cbor(
                data["timeRange"]
            )
        )
    return out
