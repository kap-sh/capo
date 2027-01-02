"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#RunFleetAdvisorLsaAnalysisResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class RunFleetAdvisorLsaAnalysisResponse(TypedDict, closed=True):
    lsa_analysis_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of the LSA analysis run.</p>"""
    status: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The status of the LSA analysis, for example <code>COMPLETED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RunFleetAdvisorLsaAnalysisResponse:
    out: RunFleetAdvisorLsaAnalysisResponse = {}  # type: ignore[typeddict-item]
    if data.get("LsaAnalysisId") is not None:
        out["lsa_analysis_id"] = data["LsaAnalysisId"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
