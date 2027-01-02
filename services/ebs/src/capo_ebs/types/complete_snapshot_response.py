"""Generated from Smithy shape ``com.amazonaws.ebs#CompleteSnapshotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ebs.types.status


class CompleteSnapshotResponse(TypedDict, closed=True):
    status: NotRequired["capo_ebs.types.status.Status"]
    """<p>The status of the snapshot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompleteSnapshotResponse:
    out: CompleteSnapshotResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_ebs.types.status

        out["status"] = capo_ebs.types.status._deserialize_json(data["Status"])
    return out
