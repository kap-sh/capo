"""Generated from Smithy shape ``com.amazonaws.transfer#StopServerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.server_id


class StopServerRequest(TypedDict, closed=True):
    server_id: "capo_transfer.types.server_id.ServerId"
    """<p>A system-assigned unique identifier for a server that you stopped.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopServerRequest) -> dict:
    out: dict = {}
    out["ServerId"] = value["server_id"]
    return out
