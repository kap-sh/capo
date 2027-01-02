"""Generated from Smithy shape ``com.amazonaws.opensearch#SnapshotOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.option_status
    import capo_opensearch.types.snapshot_options


class SnapshotOptionsStatus(TypedDict, closed=True):
    options: "capo_opensearch.types.snapshot_options.SnapshotOptions"
    """<p>The daily snapshot options specified for the domain.</p>"""
    status: "capo_opensearch.types.option_status.OptionStatus"
    """<p>The status of a daily automated snapshot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SnapshotOptionsStatus:
    out: SnapshotOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.snapshot_options

        out["options"] = capo_opensearch.types.snapshot_options._deserialize_json(
            data["Options"]
        )
    else:
        raise DeserializationError("SnapshotOptionsStatus.options required")
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    else:
        raise DeserializationError("SnapshotOptionsStatus.status required")
    return out
