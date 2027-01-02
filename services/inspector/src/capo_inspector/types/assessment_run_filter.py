"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentRunFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.assessment_run_state_list
    import capo_inspector.types.duration_range
    import capo_inspector.types.filter_rules_package_arn_list
    import capo_inspector.types.name_pattern
    import capo_inspector.types.timestamp_range


class AssessmentRunFilter(TypedDict, closed=True):
    name_pattern: NotRequired["capo_inspector.types.name_pattern.NamePattern"]
    """<p>For a record to match a filter, an explicit value or a string containing a wildcard that is specified for this data type property must match the value of the <b>assessmentRunName</b> property of the <a>AssessmentRun</a> data type.</p>"""
    states: NotRequired[
        "capo_inspector.types.assessment_run_state_list.AssessmentRunStateList"
    ]
    """<p>For a record to match a filter, one of the values specified for this data type property must be the exact match of the value of the <b>assessmentRunState</b> property of the <a>AssessmentRun</a> data type.</p>"""
    duration_range: NotRequired["capo_inspector.types.duration_range.DurationRange"]
    """<p>For a record to match a filter, the value that is specified for this data type property must inclusively match any value between the specified minimum and maximum values of the <b>durationInSeconds</b> property of the <a>AssessmentRun</a> data type.</p>"""
    rules_package_arns: NotRequired[
        "capo_inspector.types.filter_rules_package_arn_list.FilterRulesPackageArnList"
    ]
    """<p>For a record to match a filter, the value that is specified for this data type property must be contained in the list of values of the <b>rulesPackages</b> property of the <a>AssessmentRun</a> data type.</p>"""
    start_time_range: NotRequired["capo_inspector.types.timestamp_range.TimestampRange"]
    """<p>For a record to match a filter, the value that is specified for this data type property must inclusively match any value between the specified minimum and maximum values of the <b>startTime</b> property of the <a>AssessmentRun</a> data type.</p>"""
    completion_time_range: NotRequired[
        "capo_inspector.types.timestamp_range.TimestampRange"
    ]
    """<p>For a record to match a filter, the value that is specified for this data type property must inclusively match any value between the specified minimum and maximum values of the <b>completedAt</b> property of the <a>AssessmentRun</a> data type.</p>"""
    state_change_time_range: NotRequired[
        "capo_inspector.types.timestamp_range.TimestampRange"
    ]
    """<p>For a record to match a filter, the value that is specified for this data type property must match the <b>stateChangedAt</b> property of the <a>AssessmentRun</a> data type.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssessmentRunFilter) -> dict:
    out: dict = {}
    if "name_pattern" in value:
        out["namePattern"] = value["name_pattern"]
    if "states" in value:
        import capo_inspector.types.assessment_run_state_list

        out["states"] = (
            capo_inspector.types.assessment_run_state_list._serialize_aws_json_1_1(
                value["states"]
            )
        )
    if "duration_range" in value:
        import capo_inspector.types.duration_range

        out["durationRange"] = (
            capo_inspector.types.duration_range._serialize_aws_json_1_1(
                value["duration_range"]
            )
        )
    if "rules_package_arns" in value:
        import capo_inspector.types.filter_rules_package_arn_list

        out["rulesPackageArns"] = (
            capo_inspector.types.filter_rules_package_arn_list._serialize_aws_json_1_1(
                value["rules_package_arns"]
            )
        )
    if "start_time_range" in value:
        import capo_inspector.types.timestamp_range

        out["startTimeRange"] = (
            capo_inspector.types.timestamp_range._serialize_aws_json_1_1(
                value["start_time_range"]
            )
        )
    if "completion_time_range" in value:
        import capo_inspector.types.timestamp_range

        out["completionTimeRange"] = (
            capo_inspector.types.timestamp_range._serialize_aws_json_1_1(
                value["completion_time_range"]
            )
        )
    if "state_change_time_range" in value:
        import capo_inspector.types.timestamp_range

        out["stateChangeTimeRange"] = (
            capo_inspector.types.timestamp_range._serialize_aws_json_1_1(
                value["state_change_time_range"]
            )
        )
    return out
