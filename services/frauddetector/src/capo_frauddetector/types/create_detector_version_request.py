"""Generated from Smithy shape ``com.amazonaws.frauddetector#CreateDetectorVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.description
    import capo_frauddetector.types.identifier
    import capo_frauddetector.types.list_of_model_versions
    import capo_frauddetector.types.list_of_strings
    import capo_frauddetector.types.rule_execution_mode
    import capo_frauddetector.types.rule_list
    import capo_frauddetector.types.tag_list


class CreateDetectorVersionRequest(TypedDict, closed=True):
    detector_id: "capo_frauddetector.types.identifier.identifier"
    """<p>The ID of the detector under which you want to create a new version.</p>"""
    description: NotRequired["capo_frauddetector.types.description.description"]
    """<p>The description of the detector version.</p>"""
    external_model_endpoints: NotRequired[
        "capo_frauddetector.types.list_of_strings.ListOfStrings"
    ]
    """<p>The Amazon Sagemaker model endpoints to include in the detector version.</p>"""
    rules: "capo_frauddetector.types.rule_list.RuleList"
    """<p>The rules to include in the detector version.</p>"""
    model_versions: NotRequired[
        "capo_frauddetector.types.list_of_model_versions.ListOfModelVersions"
    ]
    """<p>The model versions to include in the detector version.</p>"""
    rule_execution_mode: NotRequired[
        "capo_frauddetector.types.rule_execution_mode.RuleExecutionMode"
    ]
    """<p>The rule execution mode for the rules included in the detector version.</p> <p>You can define and edit the rule mode at the detector version level, when it is in draft status.</p> <p>If you specify <code>FIRST_MATCHED</code>, Amazon Fraud Detector evaluates rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then provides the outcomes for that single rule.</p> <p>If you specifiy <code>ALL_MATCHED</code>, Amazon Fraud Detector evaluates all rules and returns the outcomes for all matched rules. </p> <p>The default behavior is <code>FIRST_MATCHED</code>.</p>"""
    tags: NotRequired["capo_frauddetector.types.tag_list.tagList"]
    """<p>A collection of key and value pairs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateDetectorVersionRequest) -> dict:
    out: dict = {}
    out["detectorId"] = value["detector_id"]
    if "description" in value:
        out["description"] = value["description"]
    if "external_model_endpoints" in value:
        import capo_frauddetector.types.list_of_strings

        out["externalModelEndpoints"] = (
            capo_frauddetector.types.list_of_strings._serialize_aws_json_1_1(
                value["external_model_endpoints"]
            )
        )
    import capo_frauddetector.types.rule_list

    out["rules"] = capo_frauddetector.types.rule_list._serialize_aws_json_1_1(
        value["rules"]
    )
    if "model_versions" in value:
        import capo_frauddetector.types.list_of_model_versions

        out["modelVersions"] = (
            capo_frauddetector.types.list_of_model_versions._serialize_aws_json_1_1(
                value["model_versions"]
            )
        )
    if "rule_execution_mode" in value:
        import capo_frauddetector.types.rule_execution_mode

        out["ruleExecutionMode"] = (
            capo_frauddetector.types.rule_execution_mode._serialize_aws_json_1_1(
                value["rule_execution_mode"]
            )
        )
    if "tags" in value:
        import capo_frauddetector.types.tag_list

        out["tags"] = capo_frauddetector.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
