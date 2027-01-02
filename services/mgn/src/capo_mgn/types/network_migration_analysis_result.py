"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationAnalysisResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.analyzer_type
    import capo_mgn.types.network_migration_analysis_result_source
    import capo_mgn.types.network_migration_analysis_result_status
    import capo_mgn.types.network_migration_analysis_result_target
    import capo_mgn.types.network_migration_definition_id
    import capo_mgn.types.network_migration_execution_id
    import capo_mgn.types.network_migration_job_id


class NetworkMigrationAnalysisResult(TypedDict, closed=True):
    job_id: NotRequired["capo_mgn.types.network_migration_job_id.NetworkMigrationJobID"]
    """<p>The unique identifier of the analysis job that generated this result.</p>"""
    network_migration_execution_id: NotRequired[
        "capo_mgn.types.network_migration_execution_id.NetworkMigrationExecutionID"
    ]
    """<p>The unique identifier of the network migration execution.</p>"""
    network_migration_definition_id: NotRequired[
        "capo_mgn.types.network_migration_definition_id.NetworkMigrationDefinitionID"
    ]
    """<p>The unique identifier of the network migration definition.</p>"""
    analyzer_type: NotRequired["capo_mgn.types.analyzer_type.AnalyzerType"]
    """<p>The type of analyzer that generated this result.</p>"""
    source: NotRequired[
        "capo_mgn.types.network_migration_analysis_result_source.NetworkMigrationAnalysisResultSource"
    ]
    """<p>The source resource that was analyzed.</p>"""
    target: NotRequired[
        "capo_mgn.types.network_migration_analysis_result_target.NetworkMigrationAnalysisResultTarget"
    ]
    """<p>The target resource in the analysis.</p>"""
    status: NotRequired[
        "capo_mgn.types.network_migration_analysis_result_status.NetworkMigrationAnalysisResultStatus"
    ]
    """<p>The status of the analysis result.</p>"""
    analysis_result: NotRequired["str"]
    """<p>The detailed analysis findings and recommendations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkMigrationAnalysisResult:
    out: NetworkMigrationAnalysisResult = {}  # type: ignore[typeddict-item]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    if data.get("networkMigrationExecutionID") is not None:
        out["network_migration_execution_id"] = data["networkMigrationExecutionID"]
    if data.get("networkMigrationDefinitionID") is not None:
        out["network_migration_definition_id"] = data["networkMigrationDefinitionID"]
    if data.get("analyzerType") is not None:
        out["analyzer_type"] = data["analyzerType"]
    if data.get("source") is not None:
        import capo_mgn.types.network_migration_analysis_result_source

        out["source"] = (
            capo_mgn.types.network_migration_analysis_result_source._deserialize_json(
                data["source"]
            )
        )
    if data.get("target") is not None:
        import capo_mgn.types.network_migration_analysis_result_target

        out["target"] = (
            capo_mgn.types.network_migration_analysis_result_target._deserialize_json(
                data["target"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("analysisResult") is not None:
        out["analysis_result"] = data["analysisResult"]
    return out
