"""Generated from Smithy shape ``com.amazonaws.s3tables#PutRowsResponse``."""

from typing_extensions import TypedDict


class PutRowsResponse(TypedDict, closed=True):
    accepted_rows: "int"
    """<p>The number of rows that the channel accepted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutRowsResponse) -> dict:
    out: dict = {}
    out["acceptedRows"] = value["accepted_rows"]
    return out


def deserialize_json(data: dict) -> PutRowsResponse:
    out: PutRowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("acceptedRows") is not None:
        out["accepted_rows"] = data["acceptedRows"]
    else:
        out["accepted_rows"] = 0
    return out
