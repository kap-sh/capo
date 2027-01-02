"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DeleteCollectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class DeleteCollectorRequest(TypedDict, closed=True):
    collector_referenced_id: "capo_database_migration_service.types.string.String"
    """<p>The reference ID of the Fleet Advisor collector to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteCollectorRequest) -> dict:
    out: dict = {}
    out["CollectorReferencedId"] = value["collector_referenced_id"]
    return out
