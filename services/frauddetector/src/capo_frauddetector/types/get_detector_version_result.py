"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetDetectorVersionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.description
    import capo_frauddetector.types.detector_version_status
    import capo_frauddetector.types.fraud_detector_arn
    import capo_frauddetector.types.identifier
    import capo_frauddetector.types.list_of_model_versions
    import capo_frauddetector.types.list_of_strings
    import capo_frauddetector.types.rule_execution_mode
    import capo_frauddetector.types.rule_list
    import capo_frauddetector.types.time
    import capo_frauddetector.types.whole_number_version_string


class GetDetectorVersionResult(TypedDict, closed=True):
    detector_id: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>The detector ID.</p>"""
    detector_version_id: NotRequired[
        "capo_frauddetector.types.whole_number_version_string.wholeNumberVersionString"
    ]
    """<p>The detector version ID.</p>"""
    description: NotRequired["capo_frauddetector.types.description.description"]
    """<p>The detector version description.</p>"""
    external_model_endpoints: NotRequired[
        "capo_frauddetector.types.list_of_strings.ListOfStrings"
    ]
    """<p>The Amazon SageMaker model endpoints included in the detector version.</p>"""
    model_versions: NotRequired[
        "capo_frauddetector.types.list_of_model_versions.ListOfModelVersions"
    ]
    """<p>The model versions included in the detector version. </p>"""
    rules: NotRequired["capo_frauddetector.types.rule_list.RuleList"]
    """<p>The rules included in the detector version.</p>"""
    status: NotRequired[
        "capo_frauddetector.types.detector_version_status.DetectorVersionStatus"
    ]
    """<p>The status of the detector version.</p>"""
    last_updated_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>The timestamp when the detector version was last updated. </p>"""
    created_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>The timestamp when the detector version was created. </p>"""
    rule_execution_mode: NotRequired[
        "capo_frauddetector.types.rule_execution_mode.RuleExecutionMode"
    ]
    """<p>The execution mode of the rule in the dectector</p> <p> <code>FIRST_MATCHED</code> indicates that Amazon Fraud Detector evaluates rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then provides the outcomes for that single rule.</p> <p> <code>ALL_MATCHED</code> indicates that Amazon Fraud Detector evaluates all rules and returns the outcomes for all matched rules. You can define and edit the rule mode at the detector version level, when it is in draft status.</p>"""
    arn: NotRequired["capo_frauddetector.types.fraud_detector_arn.fraudDetectorArn"]
    """<p>The detector version ARN.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDetectorVersionResult:
    out: GetDetectorVersionResult = {}  # type: ignore[typeddict-item]
    if data.get("detectorId") is not None:
        out["detector_id"] = data["detectorId"]
    if data.get("detectorVersionId") is not None:
        out["detector_version_id"] = data["detectorVersionId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("externalModelEndpoints") is not None:
        import capo_frauddetector.types.list_of_strings

        out["external_model_endpoints"] = (
            capo_frauddetector.types.list_of_strings._deserialize_aws_json_1_1(
                data["externalModelEndpoints"]
            )
        )
    if data.get("modelVersions") is not None:
        import capo_frauddetector.types.list_of_model_versions

        out["model_versions"] = (
            capo_frauddetector.types.list_of_model_versions._deserialize_aws_json_1_1(
                data["modelVersions"]
            )
        )
    if data.get("rules") is not None:
        import capo_frauddetector.types.rule_list

        out["rules"] = capo_frauddetector.types.rule_list._deserialize_aws_json_1_1(
            data["rules"]
        )
    if data.get("status") is not None:
        import capo_frauddetector.types.detector_version_status

        out["status"] = (
            capo_frauddetector.types.detector_version_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    if data.get("createdTime") is not None:
        out["created_time"] = data["createdTime"]
    if data.get("ruleExecutionMode") is not None:
        import capo_frauddetector.types.rule_execution_mode

        out["rule_execution_mode"] = (
            capo_frauddetector.types.rule_execution_mode._deserialize_aws_json_1_1(
                data["ruleExecutionMode"]
            )
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
