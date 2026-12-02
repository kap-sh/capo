"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListAnomaliesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.anomaly_id_list
    import capo_cloudwatchomni.types.anomaly_signal_type_list
    import capo_cloudwatchomni.types.intelligence_service_name_list
    import capo_cloudwatchomni.types.intelligence_time_range
    import capo_cloudwatchomni.types.pagination_token
    import capo_cloudwatchomni.types.severity
    import capo_cloudwatchomni.types.source_account_id_list


class ListAnomaliesInput(TypedDict, closed=True):
    time_range: NotRequired[
        "capo_cloudwatchomni.types.intelligence_time_range.IntelligenceTimeRange"
    ]
    """Time window to scope the anomaly search."""
    services: NotRequired[
        "capo_cloudwatchomni.types.intelligence_service_name_list.IntelligenceServiceNameList"
    ]
    """Filter by service names."""
    signal_types: NotRequired[
        "capo_cloudwatchomni.types.anomaly_signal_type_list.AnomalySignalTypeList"
    ]
    """Filter by signal types (e.g. logs, metrics, traces)."""
    max_results: NotRequired["int"]
    """Maximum number of anomalies to return per page."""
    next_token: NotRequired[
        "capo_cloudwatchomni.types.pagination_token.PaginationToken"
    ]
    """Pagination token from a previous response."""
    severity: NotRequired["capo_cloudwatchomni.types.severity.Severity"]
    """Filter by severity level. Anomaly severities are lowercase, so send "high", not "HIGH". One level only; there is no severity list and no minimum-severity filter."""
    source_account_id: NotRequired[
        "capo_cloudwatchomni.types.source_account_id_list.SourceAccountIdList"
    ]
    """Filter by the accounts that produced the signal."""
    anomaly_ids: NotRequired["capo_cloudwatchomni.types.anomaly_id_list.AnomalyIdList"]
    """Optional batch-get filter. When set, anomalies are fetched by ID under the caller's account. Pagination still applies: maxResults bounds the returned anomalies per page; nextToken cursors through the input ID list. An ID that does not exist, or that the caller is not permitted to read, is omitted from items; compare the IDs you requested against the IDs returned across all pages to find them. anomalyIds is mutually exclusive with the other filters (timeRange, services, signalTypes, severity, sourceAccountId) — passing any of them alongside anomalyIds returns a ValidationException. Use a follow-up ListAnomalies call without anomalyIds for filtered queries."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAnomaliesInput) -> dict:
    out: dict = {}
    if "time_range" in value:
        import capo_cloudwatchomni.types.intelligence_time_range

        out["timeRange"] = (
            capo_cloudwatchomni.types.intelligence_time_range.serialize_cbor(
                value["time_range"]
            )
        )
    if "services" in value:
        import capo_cloudwatchomni.types.intelligence_service_name_list

        out["services"] = (
            capo_cloudwatchomni.types.intelligence_service_name_list.serialize_cbor(
                value["services"]
            )
        )
    if "signal_types" in value:
        import capo_cloudwatchomni.types.anomaly_signal_type_list

        out["signalTypes"] = (
            capo_cloudwatchomni.types.anomaly_signal_type_list.serialize_cbor(
                value["signal_types"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "severity" in value:
        import capo_cloudwatchomni.types.severity

        out["severity"] = capo_cloudwatchomni.types.severity.serialize_cbor(
            value["severity"]
        )
    if "source_account_id" in value:
        import capo_cloudwatchomni.types.source_account_id_list

        out["sourceAccountId"] = (
            capo_cloudwatchomni.types.source_account_id_list.serialize_cbor(
                value["source_account_id"]
            )
        )
    if "anomaly_ids" in value:
        import capo_cloudwatchomni.types.anomaly_id_list

        out["anomalyIds"] = capo_cloudwatchomni.types.anomaly_id_list.serialize_cbor(
            value["anomaly_ids"]
        )
    return out


def deserialize_cbor(data: dict) -> ListAnomaliesInput:
    out: ListAnomaliesInput = {}  # type: ignore[typeddict-item]
    if data.get("timeRange") is not None:
        import capo_cloudwatchomni.types.intelligence_time_range

        out["time_range"] = (
            capo_cloudwatchomni.types.intelligence_time_range.deserialize_cbor(
                data["timeRange"]
            )
        )
    if data.get("services") is not None:
        import capo_cloudwatchomni.types.intelligence_service_name_list

        out["services"] = (
            capo_cloudwatchomni.types.intelligence_service_name_list.deserialize_cbor(
                data["services"]
            )
        )
    if data.get("signalTypes") is not None:
        import capo_cloudwatchomni.types.anomaly_signal_type_list

        out["signal_types"] = (
            capo_cloudwatchomni.types.anomaly_signal_type_list.deserialize_cbor(
                data["signalTypes"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("severity") is not None:
        import capo_cloudwatchomni.types.severity

        out["severity"] = capo_cloudwatchomni.types.severity.deserialize_cbor(
            data["severity"]
        )
    if data.get("sourceAccountId") is not None:
        import capo_cloudwatchomni.types.source_account_id_list

        out["source_account_id"] = (
            capo_cloudwatchomni.types.source_account_id_list.deserialize_cbor(
                data["sourceAccountId"]
            )
        )
    if data.get("anomalyIds") is not None:
        import capo_cloudwatchomni.types.anomaly_id_list

        out["anomaly_ids"] = capo_cloudwatchomni.types.anomaly_id_list.deserialize_cbor(
            data["anomalyIds"]
        )
    return out
