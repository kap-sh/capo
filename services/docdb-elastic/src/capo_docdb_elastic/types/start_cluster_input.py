"""Generated from Smithy shape ``com.amazonaws.docdbelastic#StartClusterInput``."""

from typing_extensions import TypedDict


class StartClusterInput(TypedDict, closed=True):
    cluster_arn: "str"
    """<p>The ARN identifier of the elastic cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartClusterInput) -> dict:
    out: dict = {}
    return out
