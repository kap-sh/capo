"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListAnomaliesOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.anomaly_list
    import capo_cloudwatchomni.types.pagination_token


class ListAnomaliesOutput(TypedDict, closed=True):
    items: "capo_cloudwatchomni.types.anomaly_list.AnomalyList"
    """The anomalies matching the request, up to maxResults."""
    next_token: NotRequired[
        "capo_cloudwatchomni.types.pagination_token.PaginationToken"
    ]
    """Opaque cursor for fetching the next page of results."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAnomaliesOutput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.anomaly_list

    out["items"] = capo_cloudwatchomni.types.anomaly_list.serialize_cbor(value["items"])
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAnomaliesOutput:
    out: ListAnomaliesOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_cloudwatchomni.types.anomaly_list

        out["items"] = capo_cloudwatchomni.types.anomaly_list.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListAnomaliesOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_cloudwatchomni.types.anomaly_list

        out["items"] = capo_cloudwatchomni.types.anomaly_list.redact_sensitive(
            value["items"]
        )
    return out
