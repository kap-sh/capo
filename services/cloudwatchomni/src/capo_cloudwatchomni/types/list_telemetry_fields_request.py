"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListTelemetryFieldsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.telemetry_type


class ListTelemetryFieldsRequest(TypedDict, closed=True):
    data_set_name: "str"
    """The name of the dataset to list fields for."""
    telemetry_type: NotRequired[
        "capo_cloudwatchomni.types.telemetry_type.TelemetryType"
    ]
    """The type of telemetry to filter fields by."""
    start_time: NotRequired["datetime.datetime"]
    """Inclusive start of the lookback window. When omitted, the service defaults to the configured lookback before endTime."""
    end_time: NotRequired["datetime.datetime"]
    """Inclusive end of the lookback window. When omitted, the service defaults to the current time."""
    next_token: NotRequired["str"]
    """A token to retrieve the next page of results. Reserved for future pagination; the service does not paginate at this time and returns null."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListTelemetryFieldsRequest) -> dict:
    out: dict = {}
    out["dataSetName"] = value["data_set_name"]
    if "telemetry_type" in value:
        import capo_cloudwatchomni.types.telemetry_type

        out["telemetryType"] = capo_cloudwatchomni.types.telemetry_type._serialize_cbor(
            value["telemetry_type"]
        )
    if "start_time" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["startTime"] = capo_cloudwatchomni.types._prelude.timestamp._serialize_cbor(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["endTime"] = capo_cloudwatchomni.types._prelude.timestamp._serialize_cbor(
            value["end_time"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
