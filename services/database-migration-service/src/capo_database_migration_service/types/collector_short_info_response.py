"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CollectorShortInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class CollectorShortInfoResponse(TypedDict, closed=True):
    collector_referenced_id: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The reference ID of the Fleet Advisor collector.</p>"""
    collector_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name of the Fleet Advisor collector.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CollectorShortInfoResponse:
    out: CollectorShortInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("CollectorReferencedId") is not None:
        out["collector_referenced_id"] = data["CollectorReferencedId"]
    if data.get("CollectorName") is not None:
        out["collector_name"] = data["CollectorName"]
    return out
