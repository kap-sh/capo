"""Generated from Smithy shape ``com.amazonaws.opensearch#SnapshotOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.integer_class


class SnapshotOptions(TypedDict, closed=True):
    automated_snapshot_start_hour: NotRequired[
        "capo_opensearch.types.integer_class.IntegerClass"
    ]
    """<p>The time, in UTC format, when OpenSearch Service takes a daily automated snapshot of the specified domain. Default is <code>0</code> hours.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SnapshotOptions) -> dict:
    out: dict = {}
    if "automated_snapshot_start_hour" in value:
        out["AutomatedSnapshotStartHour"] = value["automated_snapshot_start_hour"]
    return out


def _deserialize_json(data: dict) -> SnapshotOptions:
    out: SnapshotOptions = {}  # type: ignore[typeddict-item]
    if data.get("AutomatedSnapshotStartHour") is not None:
        out["automated_snapshot_start_hour"] = data["AutomatedSnapshotStartHour"]
    return out
