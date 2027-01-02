"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateCloudWatchAlarmTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__double
    import capo_medialive.types.__integer_min1
    import capo_medialive.types.__integer_min10_max86400
    import capo_medialive.types.__string_max64
    import capo_medialive.types.__string_min0_max1024
    import capo_medialive.types.__string_min1_max255_pattern_s
    import capo_medialive.types.__string_min7_max11_pattern_aws097
    import capo_medialive.types.__string_pattern_arn_medialive_cloudwatch_alarm_template
    import capo_medialive.types.__timestamp_iso8601
    import capo_medialive.types.cloud_watch_alarm_template_comparison_operator
    import capo_medialive.types.cloud_watch_alarm_template_statistic
    import capo_medialive.types.cloud_watch_alarm_template_target_resource_type
    import capo_medialive.types.cloud_watch_alarm_template_treat_missing_data
    import capo_medialive.types.tag_map


class UpdateCloudWatchAlarmTemplateResponse(TypedDict, closed=True):
    arn: NotRequired[
        "capo_medialive.types.__string_pattern_arn_medialive_cloudwatch_alarm_template.__stringPatternArnMedialiveCloudwatchAlarmTemplate"
    ]
    """A cloudwatch alarm template's ARN (Amazon Resource Name)"""
    comparison_operator: NotRequired[
        "capo_medialive.types.cloud_watch_alarm_template_comparison_operator.CloudWatchAlarmTemplateComparisonOperator"
    ]
    created_at: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    datapoints_to_alarm: NotRequired[
        "capo_medialive.types.__integer_min1.__integerMin1"
    ]
    """The number of datapoints within the evaluation period that must be breaching to trigger the alarm."""
    description: NotRequired[
        "capo_medialive.types.__string_min0_max1024.__stringMin0Max1024"
    ]
    """A resource's optional description."""
    evaluation_periods: NotRequired["capo_medialive.types.__integer_min1.__integerMin1"]
    """The number of periods over which data is compared to the specified threshold."""
    group_id: NotRequired[
        "capo_medialive.types.__string_min7_max11_pattern_aws097.__stringMin7Max11PatternAws097"
    ]
    """A cloudwatch alarm template group's id. AWS provided template groups have ids that start with `aws-`"""
    id: NotRequired[
        "capo_medialive.types.__string_min7_max11_pattern_aws097.__stringMin7Max11PatternAws097"
    ]
    """A cloudwatch alarm template's id. AWS provided templates have ids that start with `aws-`"""
    metric_name: NotRequired["capo_medialive.types.__string_max64.__stringMax64"]
    """The name of the metric associated with the alarm. Must be compatible with targetResourceType."""
    modified_at: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    name: NotRequired[
        "capo_medialive.types.__string_min1_max255_pattern_s.__stringMin1Max255PatternS"
    ]
    """A resource's name. Names must be unique within the scope of a resource type in a specific region."""
    period: NotRequired[
        "capo_medialive.types.__integer_min10_max86400.__integerMin10Max86400"
    ]
    """The period, in seconds, over which the specified statistic is applied."""
    statistic: NotRequired[
        "capo_medialive.types.cloud_watch_alarm_template_statistic.CloudWatchAlarmTemplateStatistic"
    ]
    tags: NotRequired["capo_medialive.types.tag_map.TagMap"]
    target_resource_type: NotRequired[
        "capo_medialive.types.cloud_watch_alarm_template_target_resource_type.CloudWatchAlarmTemplateTargetResourceType"
    ]
    threshold: NotRequired["capo_medialive.types.__double.__double"]
    """The threshold value to compare with the specified statistic."""
    treat_missing_data: NotRequired[
        "capo_medialive.types.cloud_watch_alarm_template_treat_missing_data.CloudWatchAlarmTemplateTreatMissingData"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateCloudWatchAlarmTemplateResponse:
    out: UpdateCloudWatchAlarmTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("comparisonOperator") is not None:
        import capo_medialive.types.cloud_watch_alarm_template_comparison_operator

        out["comparison_operator"] = (
            capo_medialive.types.cloud_watch_alarm_template_comparison_operator._deserialize_json(
                data["comparisonOperator"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["created_at"] = capo_medialive.types.__timestamp_iso8601._deserialize_json(
            data["createdAt"]
        )
    if data.get("datapointsToAlarm") is not None:
        out["datapoints_to_alarm"] = data["datapointsToAlarm"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("evaluationPeriods") is not None:
        out["evaluation_periods"] = data["evaluationPeriods"]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    if data.get("modifiedAt") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["modified_at"] = capo_medialive.types.__timestamp_iso8601._deserialize_json(
            data["modifiedAt"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("period") is not None:
        out["period"] = data["period"]
    if data.get("statistic") is not None:
        import capo_medialive.types.cloud_watch_alarm_template_statistic

        out["statistic"] = (
            capo_medialive.types.cloud_watch_alarm_template_statistic._deserialize_json(
                data["statistic"]
            )
        )
    if data.get("tags") is not None:
        import capo_medialive.types.tag_map

        out["tags"] = capo_medialive.types.tag_map._deserialize_json(data["tags"])
    if data.get("targetResourceType") is not None:
        import capo_medialive.types.cloud_watch_alarm_template_target_resource_type

        out["target_resource_type"] = (
            capo_medialive.types.cloud_watch_alarm_template_target_resource_type._deserialize_json(
                data["targetResourceType"]
            )
        )
    if data.get("threshold") is not None:
        out["threshold"] = float(data["threshold"])
    if data.get("treatMissingData") is not None:
        import capo_medialive.types.cloud_watch_alarm_template_treat_missing_data

        out["treat_missing_data"] = (
            capo_medialive.types.cloud_watch_alarm_template_treat_missing_data._deserialize_json(
                data["treatMissingData"]
            )
        )
    return out
