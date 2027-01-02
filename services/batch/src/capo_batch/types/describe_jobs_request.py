"""Generated from Smithy shape ``com.amazonaws.batch#DescribeJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string_list


class DescribeJobsRequest(TypedDict, closed=True):
    jobs: NotRequired["capo_batch.types.string_list.StringList"]
    """<p>A list of up to 100 job IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeJobsRequest) -> dict:
    out: dict = {}
    if "jobs" in value:
        import capo_batch.types.string_list

        out["jobs"] = capo_batch.types.string_list._serialize_json(value["jobs"])
    return out
