"""Generated from Smithy shape ``com.amazonaws.docdbelastic#DeleteClusterInput``."""

from typing_extensions import TypedDict


class DeleteClusterInput(TypedDict, closed=True):
    cluster_arn: "str"
    """<p>The ARN identifier of the elastic cluster that is to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteClusterInput) -> dict:
    out: dict = {}
    return out
