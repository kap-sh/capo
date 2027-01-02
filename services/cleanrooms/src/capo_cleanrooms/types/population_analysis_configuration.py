"""Generated from Smithy shape ``com.amazonaws.cleanrooms#PopulationAnalysisConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError, SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.population_analysis_job_parameters
    import capo_cleanrooms.types.population_analysis_sql_parameters


class PopulationAnalysisConfigurationSqlParametersMember(TypedDict, closed=True):
    sqlParameters: "capo_cleanrooms.types.population_analysis_sql_parameters.PopulationAnalysisSqlParameters"


class PopulationAnalysisConfigurationJobParametersMember(TypedDict, closed=True):
    jobParameters: "capo_cleanrooms.types.population_analysis_job_parameters.PopulationAnalysisJobParameters"


PopulationAnalysisConfiguration: TypeAlias = (
    PopulationAnalysisConfigurationSqlParametersMember
    | PopulationAnalysisConfigurationJobParametersMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PopulationAnalysisConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PopulationAnalysisConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sqlParameters" in value:
        import capo_cleanrooms.types.population_analysis_sql_parameters

        return {
            "sqlParameters": capo_cleanrooms.types.population_analysis_sql_parameters._serialize_json(
                value["sqlParameters"]
            )
        }
    elif "jobParameters" in value:
        import capo_cleanrooms.types.population_analysis_job_parameters

        return {
            "jobParameters": capo_cleanrooms.types.population_analysis_job_parameters._serialize_json(
                value["jobParameters"]
            )
        }
    else:
        raise SerializationError("PopulationAnalysisConfiguration: no variant present")


def _deserialize_json(data: dict) -> PopulationAnalysisConfiguration:
    if data.get("sqlParameters") is not None:
        import capo_cleanrooms.types.population_analysis_sql_parameters

        return {
            "sqlParameters": capo_cleanrooms.types.population_analysis_sql_parameters._deserialize_json(
                data["sqlParameters"]
            )
        }
    elif data.get("jobParameters") is not None:
        import capo_cleanrooms.types.population_analysis_job_parameters

        return {
            "jobParameters": capo_cleanrooms.types.population_analysis_job_parameters._deserialize_json(
                data["jobParameters"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "PopulationAnalysisConfiguration: no recognized variant key"
        )


def _redact_sensitive(value: PopulationAnalysisConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sqlParameters" in value:
        out["sqlParameters"] = "*** Sensitive Data Redacted ***"
    return out
