"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetLookupDataResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.lookup_body


class GetLookupDataResponse(TypedDict, closed=True):
    rows: "capo_cloudwatchomni.types.lookup_body.LookupBody"
    """The content of the lookup table in CSV: a header record of the column names, then one record per row."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetLookupDataResponse) -> dict:
    out: dict = {}
    out["rows"] = value["rows"]
    return out


def deserialize_cbor(data: dict) -> GetLookupDataResponse:
    out: GetLookupDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("rows") is not None:
        out["rows"] = data["rows"]
    else:
        out["rows"] = ""
    return out


def redact_sensitive(value: GetLookupDataResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rows" in value:
        out["rows"] = "*** Sensitive Data Redacted ***"
    return out
