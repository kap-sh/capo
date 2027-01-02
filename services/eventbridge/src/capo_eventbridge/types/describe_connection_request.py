"""Generated from Smithy shape ``com.amazonaws.eventbridge#DescribeConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.connection_name


class DescribeConnectionRequest(TypedDict, closed=True):
    name: "capo_eventbridge.types.connection_name.ConnectionName"
    """<p>The name of the connection to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeConnectionRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
