"""Generated from Smithy shape ``com.amazonaws.iot#DescribeIndexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.index_name


class DescribeIndexRequest(TypedDict, closed=True):
    index_name: "capo_iot.types.index_name.IndexName"
    """<p>The index name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeIndexRequest) -> dict:
    out: dict = {}
    return out
