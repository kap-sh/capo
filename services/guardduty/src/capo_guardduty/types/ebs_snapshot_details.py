"""Generated from Smithy shape ``com.amazonaws.guardduty#EbsSnapshotDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class EbsSnapshotDetails(TypedDict, closed=True):
    snapshot_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the EBS snapshot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EbsSnapshotDetails:
    out: EbsSnapshotDetails = {}  # type: ignore[typeddict-item]
    if data.get("snapshotArn") is not None:
        out["snapshot_arn"] = data["snapshotArn"]
    return out
