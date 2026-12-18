"""Generated from Smithy shape ``com.amazonaws.omics#UpdateRunGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_group_id
    import capo_omics.types.run_group_name


class UpdateRunGroupRequest(TypedDict, closed=True):
    id: "capo_omics.types.run_group_id.RunGroupId"
    """<p>The group's ID.</p>"""
    name: NotRequired["capo_omics.types.run_group_name.RunGroupName"]
    """<p>A name for the group.</p>"""
    max_cpus: NotRequired["int"]
    """<p>The maximum number of CPUs to use.</p>"""
    max_runs: NotRequired["int"]
    """<p>The maximum number of concurrent runs for the group.</p>"""
    max_duration: NotRequired["int"]
    """<p>A maximum run time for the group in minutes.</p>"""
    max_gpus: NotRequired["int"]
    """<p>The maximum GPUs that can be used by a run group.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateRunGroupRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "max_cpus" in value:
        out["maxCpus"] = value["max_cpus"]
    if "max_runs" in value:
        out["maxRuns"] = value["max_runs"]
    if "max_duration" in value:
        out["maxDuration"] = value["max_duration"]
    if "max_gpus" in value:
        out["maxGpus"] = value["max_gpus"]
    return out


def deserialize_json(data: dict) -> UpdateRunGroupRequest:
    out: UpdateRunGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("maxCpus") is not None:
        out["max_cpus"] = data["maxCpus"]
    if data.get("maxRuns") is not None:
        out["max_runs"] = data["maxRuns"]
    if data.get("maxDuration") is not None:
        out["max_duration"] = data["maxDuration"]
    if data.get("maxGpus") is not None:
        out["max_gpus"] = data["maxGpus"]
    return out
