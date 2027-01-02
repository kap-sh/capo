"""Generated from Smithy shape ``com.amazonaws.dsql#GetStreamInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_id
    import capo_dsql.types.stream_id


class GetStreamInput(TypedDict, closed=True):
    cluster_identifier: "capo_dsql.types.cluster_id.ClusterId"
    """<p>The ID of the cluster containing the stream to retrieve.</p>"""
    stream_identifier: "capo_dsql.types.stream_id.StreamId"
    """<p>The ID of the stream to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetStreamInput) -> dict:
    out: dict = {}
    return out
