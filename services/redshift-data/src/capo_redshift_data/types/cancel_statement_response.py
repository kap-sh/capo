"""Generated from Smithy shape ``com.amazonaws.redshiftdata#CancelStatementResponse``."""

from typing_extensions import NotRequired, TypedDict


class CancelStatementResponse(TypedDict, closed=True):
    status: NotRequired["bool"]
    """<p>A value that indicates whether the cancel statement succeeded (true). </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CancelStatementResponse:
    out: CancelStatementResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
