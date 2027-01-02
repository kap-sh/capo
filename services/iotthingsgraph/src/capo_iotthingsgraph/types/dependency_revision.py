"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#DependencyRevision``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.urn
    import capo_iotthingsgraph.types.version


class DependencyRevision(TypedDict, closed=True):
    id: NotRequired["capo_iotthingsgraph.types.urn.Urn"]
    """<p>The ID of the workflow or system.</p>"""
    revision_number: NotRequired["capo_iotthingsgraph.types.version.Version"]
    """<p>The revision number of the workflow or system.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DependencyRevision:
    out: DependencyRevision = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("revisionNumber") is not None:
        out["revision_number"] = data["revisionNumber"]
    return out
