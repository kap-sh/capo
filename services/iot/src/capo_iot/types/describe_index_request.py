"""Generated from Smithy shape ``com.amazonaws.iot#DescribeIndexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.index_name


class DescribeIndexRequest(TypedDict, closed=True):
    index_name: "capo_iot.types.index_name.IndexName"
    """<p>The index name.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeIndexRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeIndexRequest:
    out: DescribeIndexRequest = {}  # type: ignore[typeddict-item]
    if data.get("indexName") is not None:
        out["index_name"] = data["indexName"]
    else:
        out["index_name"] = ""
    return out
