"""Generated from Smithy shape ``com.amazonaws.assurance#ListAssessmentOutcomesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.aggregation_level
    import capo_assurance.types.assessment_outcome_period
    import capo_assurance.types.assessment_outcome_stat
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token
    import capo_assurance.types.project_name
    import capo_assurance.types.resource_identifier


class ListAssessmentOutcomesInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The project the request is scoped to.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the framework.</p>"""
    control_id: NotRequired["capo_assurance.types.control_id.ControlID"]
    """<p>Narrows the series to one control's score over time. Omit for the whole framework's score over time.</p>"""
    resource_identifier: NotRequired[
        "capo_assurance.types.resource_identifier.ResourceIdentifier"
    ]
    """<p>Use this parameter to narrow the series to one resource. Specify the resource identifier that <code>ListDiscoveredResources</code> returns, which is its ARN if one exists, or its AWS Config resource type and resource ID (separated by a slash) otherwise. If you omit this parameter, the series reports the score for the whole project.</p>"""
    aggregation_level: NotRequired[
        "capo_assurance.types.aggregation_level.AggregationLevel"
    ]
    """<p>The level of the scores in each point. Specify one of the following values:</p> <ul> <li> <p> <code>FRAMEWORK</code> – One score for the framework. This is the default.</p> </li> <li> <p> <code>CONTROL</code> – One score for each control that has a score in the bucket. The controls can differ from one point to the next. Specify a window with <code>startTime</code> and <code>endTime</code>, or use the <code>MAX</code>, <code>MIN</code>, or <code>AVG</code> statistic.</p> </li> </ul> <p>You can specify this parameter only together with <code>resourceIdentifier</code>, and not together with <code>controlId</code>.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The start of the window, inclusive, in UTC. The default is 7 days before <code>endTime</code>. To get the most recent score instead of a series, omit both <code>startTime</code> and <code>endTime</code>.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The end of the window, exclusive, in UTC. The default is the time of the request. <code>endTime</code> must be later than <code>startTime</code>. To get the most recent score instead of a series, omit both <code>startTime</code> and <code>endTime</code>.</p>"""
    period: NotRequired[
        "capo_assurance.types.assessment_outcome_period.AssessmentOutcomePeriod"
    ]
    """<p>The width of each time bucket. Valid values are <code>ONE_HOUR</code> and <code>ONE_DAY</code>. The default is <code>ONE_DAY</code>. This parameter has no effect when the response is the most recent score.</p>"""
    statistic: NotRequired[
        "capo_assurance.types.assessment_outcome_stat.AssessmentOutcomeStat"
    ]
    """<p>How AWS Assurance combines the scores of the assessments in a bucket. Specify one of the following values:</p> <ul> <li> <p> <code>LAST</code> – The score of the most recent assessment in the bucket. If that assessment has no score, the bucket is left out. This is the default.</p> </li> <li> <p> <code>MAX</code> – The highest score in the bucket.</p> </li> <li> <p> <code>MIN</code> – The lowest score in the bucket.</p> </li> <li> <p> <code>AVG</code> – The average score in the bucket. Each assessment counts once, so assessments that run more often carry more weight.</p> </li> </ul> <p>At <code>CONTROL</code> aggregation, the statistic is applied to each control separately.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of points to return on one page. If you omit it, the operation uses its default page size.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The token for the next page of results, from a previous response.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAssessmentOutcomesInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    if "control_id" in value:
        out["controlId"] = value["control_id"]
    if "resource_identifier" in value:
        out["resourceIdentifier"] = value["resource_identifier"]
    if "aggregation_level" in value:
        import capo_assurance.types.aggregation_level

        out["aggregationLevel"] = capo_assurance.types.aggregation_level.serialize_cbor(
            value["aggregation_level"]
        )
    if "start_time" in value:
        import capo_assurance.types._prelude.timestamp

        out["startTime"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_assurance.types._prelude.timestamp

        out["endTime"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["end_time"]
        )
    if "period" in value:
        import capo_assurance.types.assessment_outcome_period

        out["period"] = capo_assurance.types.assessment_outcome_period.serialize_cbor(
            value["period"]
        )
    if "statistic" in value:
        import capo_assurance.types.assessment_outcome_stat

        out["statistic"] = capo_assurance.types.assessment_outcome_stat.serialize_cbor(
            value["statistic"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAssessmentOutcomesInput:
    out: ListAssessmentOutcomesInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    if data.get("resourceIdentifier") is not None:
        out["resource_identifier"] = data["resourceIdentifier"]
    if data.get("aggregationLevel") is not None:
        import capo_assurance.types.aggregation_level

        out["aggregation_level"] = (
            capo_assurance.types.aggregation_level.deserialize_cbor(
                data["aggregationLevel"]
            )
        )
    if data.get("startTime") is not None:
        import capo_assurance.types._prelude.timestamp

        out["start_time"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_assurance.types._prelude.timestamp

        out["end_time"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["endTime"]
        )
    if data.get("period") is not None:
        import capo_assurance.types.assessment_outcome_period

        out["period"] = capo_assurance.types.assessment_outcome_period.deserialize_cbor(
            data["period"]
        )
    if data.get("statistic") is not None:
        import capo_assurance.types.assessment_outcome_stat

        out["statistic"] = (
            capo_assurance.types.assessment_outcome_stat.deserialize_cbor(
                data["statistic"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
