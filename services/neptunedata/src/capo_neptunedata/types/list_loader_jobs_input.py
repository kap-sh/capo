"""Generated from Smithy shape ``com.amazonaws.neptunedata#ListLoaderJobsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.positive_integer


class ListLoaderJobsInput(TypedDict, closed=True):
    limit: NotRequired["capo_neptunedata.types.positive_integer.PositiveInteger"]
    """<p>The number of load IDs to list. Must be a positive integer greater than zero and not more than <code>100</code> (which is the default).</p>"""
    include_queued_loads: NotRequired["bool"]
    """<p>An optional parameter that can be used to exclude the load IDs of queued load requests when requesting a list of load IDs by setting the parameter to <code>FALSE</code>. The default value is <code>TRUE</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListLoaderJobsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListLoaderJobsInput:
    out: ListLoaderJobsInput = {}  # type: ignore[typeddict-item]
    if data.get("limit") is not None:
        out["limit"] = data["limit"]
    if data.get("includeQueuedLoads") is not None:
        out["include_queued_loads"] = data["includeQueuedLoads"]
    return out
