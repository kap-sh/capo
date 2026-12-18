"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#DescribeProfilingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.profiling_group_name


class DescribeProfilingGroupRequest(TypedDict, closed=True):
    profiling_group_name: (
        "capo_codeguruprofiler.types.profiling_group_name.ProfilingGroupName"
    )
    """<p> The name of the profiling group to get information about. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeProfilingGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeProfilingGroupRequest:
    out: DescribeProfilingGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("profilingGroupName") is not None:
        out["profiling_group_name"] = data["profilingGroupName"]
    else:
        out["profiling_group_name"] = ""
    return out
