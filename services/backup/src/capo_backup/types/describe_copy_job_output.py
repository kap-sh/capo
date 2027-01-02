"""Generated from Smithy shape ``com.amazonaws.backup#DescribeCopyJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.copy_job


class DescribeCopyJobOutput(TypedDict, closed=True):
    copy_job: NotRequired["capo_backup.types.copy_job.CopyJob"]
    """<p>Contains detailed information about a copy job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCopyJobOutput:
    out: DescribeCopyJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("CopyJob") is not None:
        import capo_backup.types.copy_job

        out["copy_job"] = capo_backup.types.copy_job._deserialize_json(data["CopyJob"])
    return out
