"""Generated from Smithy shape ``com.amazonaws.athena#GetCalculationExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.calculation_execution_id
    import capo_athena.types.calculation_result
    import capo_athena.types.calculation_statistics
    import capo_athena.types.calculation_status
    import capo_athena.types.description_string
    import capo_athena.types.s3_uri
    import capo_athena.types.session_id


class GetCalculationExecutionResponse(TypedDict, closed=True):
    calculation_execution_id: NotRequired[
        "capo_athena.types.calculation_execution_id.CalculationExecutionId"
    ]
    """<p>The calculation execution UUID.</p>"""
    session_id: NotRequired["capo_athena.types.session_id.SessionId"]
    """<p>The session ID that the calculation ran in.</p>"""
    description: NotRequired["capo_athena.types.description_string.DescriptionString"]
    """<p>The description of the calculation execution.</p>"""
    working_directory: NotRequired["capo_athena.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 location in which calculation results are stored.</p>"""
    status: NotRequired["capo_athena.types.calculation_status.CalculationStatus"]
    """<p>Contains information about the status of the calculation.</p>"""
    statistics: NotRequired[
        "capo_athena.types.calculation_statistics.CalculationStatistics"
    ]
    """<p>Contains information about the data processing unit (DPU) execution time and progress. This field is populated only when statistics are available.</p>"""
    result: NotRequired["capo_athena.types.calculation_result.CalculationResult"]
    """<p>Contains result information. This field is populated only if the calculation is completed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCalculationExecutionResponse) -> dict:
    out: dict = {}
    if "calculation_execution_id" in value:
        out["CalculationExecutionId"] = value["calculation_execution_id"]
    if "session_id" in value:
        out["SessionId"] = value["session_id"]
    if "description" in value:
        out["Description"] = value["description"]
    if "working_directory" in value:
        out["WorkingDirectory"] = value["working_directory"]
    if "status" in value:
        import capo_athena.types.calculation_status

        out["Status"] = capo_athena.types.calculation_status.serialize_json(
            value["status"]
        )
    if "statistics" in value:
        import capo_athena.types.calculation_statistics

        out["Statistics"] = capo_athena.types.calculation_statistics.serialize_json(
            value["statistics"]
        )
    if "result" in value:
        import capo_athena.types.calculation_result

        out["Result"] = capo_athena.types.calculation_result.serialize_json(
            value["result"]
        )
    return out


def deserialize_json(data: dict) -> GetCalculationExecutionResponse:
    out: GetCalculationExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CalculationExecutionId") is not None:
        out["calculation_execution_id"] = data["CalculationExecutionId"]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("WorkingDirectory") is not None:
        out["working_directory"] = data["WorkingDirectory"]
    if data.get("Status") is not None:
        import capo_athena.types.calculation_status

        out["status"] = capo_athena.types.calculation_status.deserialize_json(
            data["Status"]
        )
    if data.get("Statistics") is not None:
        import capo_athena.types.calculation_statistics

        out["statistics"] = capo_athena.types.calculation_statistics.deserialize_json(
            data["Statistics"]
        )
    if data.get("Result") is not None:
        import capo_athena.types.calculation_result

        out["result"] = capo_athena.types.calculation_result.deserialize_json(
            data["Result"]
        )
    return out
