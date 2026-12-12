"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoreSignalDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError, SerializationError
from capo_resiliencehubv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_details
    import capo_resiliencehubv2.types.failure_mode_finding_severity_details
    import capo_resiliencehubv2.types.test_run_success_rate_details


class ScoreSignalDetailsFailureModeFindingSeverityMember(TypedDict, closed=True):
    failureModeFindingSeverity: "capo_resiliencehubv2.types.failure_mode_finding_severity_details.FailureModeFindingSeverityDetails"


class ScoreSignalDetailsFailureModeFindingResolutionRateMember(TypedDict, closed=True):
    failureModeFindingResolutionRate: "capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_details.FailureModeFindingResolutionRateDetails"


class ScoreSignalDetailsTestRunSuccessRateMember(TypedDict, closed=True):
    testRunSuccessRate: "capo_resiliencehubv2.types.test_run_success_rate_details.TestRunSuccessRateDetails"


ScoreSignalDetails: TypeAlias = (
    ScoreSignalDetailsFailureModeFindingSeverityMember
    | ScoreSignalDetailsFailureModeFindingResolutionRateMember
    | ScoreSignalDetailsTestRunSuccessRateMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ScoreSignalDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ScoreSignalDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "failureModeFindingSeverity" in value:
        import capo_resiliencehubv2.types.failure_mode_finding_severity_details

        return {
            "failureModeFindingSeverity": capo_resiliencehubv2.types.failure_mode_finding_severity_details.serialize_json(
                value["failureModeFindingSeverity"]
            )
        }
    elif "failureModeFindingResolutionRate" in value:
        import capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_details

        return {
            "failureModeFindingResolutionRate": capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_details.serialize_json(
                value["failureModeFindingResolutionRate"]
            )
        }
    elif "testRunSuccessRate" in value:
        import capo_resiliencehubv2.types.test_run_success_rate_details

        return {
            "testRunSuccessRate": capo_resiliencehubv2.types.test_run_success_rate_details.serialize_json(
                value["testRunSuccessRate"]
            )
        }
    else:
        raise SerializationError("ScoreSignalDetails: no variant present")


def deserialize_json(data: dict) -> ScoreSignalDetails:
    if data.get("failureModeFindingSeverity") is not None:
        import capo_resiliencehubv2.types.failure_mode_finding_severity_details

        return {
            "failureModeFindingSeverity": capo_resiliencehubv2.types.failure_mode_finding_severity_details.deserialize_json(
                data["failureModeFindingSeverity"]
            )
        }
    elif data.get("failureModeFindingResolutionRate") is not None:
        import capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_details

        return {
            "failureModeFindingResolutionRate": capo_resiliencehubv2.types.failure_mode_finding_resolution_rate_details.deserialize_json(
                data["failureModeFindingResolutionRate"]
            )
        }
    elif data.get("testRunSuccessRate") is not None:
        import capo_resiliencehubv2.types.test_run_success_rate_details

        return {
            "testRunSuccessRate": capo_resiliencehubv2.types.test_run_success_rate_details.deserialize_json(
                data["testRunSuccessRate"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ScoreSignalDetails: no recognized variant key")
