"""Generated from Smithy shape ``com.amazonaws.docdbelastic#GetClusterInput``."""

from typing_extensions import TypedDict


class GetClusterInput(TypedDict, closed=True):
    cluster_arn: "str"
    """<p>The ARN identifier of the elastic cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetClusterInput) -> dict:
    out: dict = {}
    return out
