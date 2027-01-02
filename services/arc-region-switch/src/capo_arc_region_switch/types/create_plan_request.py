"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#CreatePlanRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.associated_alarm_map
    import capo_arc_region_switch.types.iam_role_arn
    import capo_arc_region_switch.types.plan_name
    import capo_arc_region_switch.types.recovery_approach
    import capo_arc_region_switch.types.region
    import capo_arc_region_switch.types.region_list
    import capo_arc_region_switch.types.report_configuration
    import capo_arc_region_switch.types.tags
    import capo_arc_region_switch.types.trigger_list
    import capo_arc_region_switch.types.workflow_list


class CreatePlanRequest(TypedDict, closed=True):
    description: NotRequired["str"]
    """<p>The description of a Region switch plan.</p>"""
    workflows: "capo_arc_region_switch.types.workflow_list.WorkflowList"
    """<p>An array of workflows included in a Region switch plan.</p>"""
    execution_role: "capo_arc_region_switch.types.iam_role_arn.IamRoleArn"
    """<p>An execution role is a way to categorize a Region switch plan.</p>"""
    recovery_time_objective_minutes: NotRequired["int"]
    """<p>Optionally, you can specify an recovery time objective for a Region switch plan, in minutes.</p>"""
    associated_alarms: NotRequired[
        "capo_arc_region_switch.types.associated_alarm_map.AssociatedAlarmMap"
    ]
    """<p>The alarms associated with a Region switch plan.</p>"""
    triggers: NotRequired["capo_arc_region_switch.types.trigger_list.TriggerList"]
    """<p>The triggers associated with a Region switch plan.</p>"""
    report_configuration: NotRequired[
        "capo_arc_region_switch.types.report_configuration.ReportConfiguration"
    ]
    service_quota_checks_enabled: NotRequired["bool"]
    """<p>Specifies whether to enable service quota checks for the Region switch plan.</p>"""
    name: "capo_arc_region_switch.types.plan_name.PlanName"
    """<p>The name of a Region switch plan.</p>"""
    regions: "capo_arc_region_switch.types.region_list.RegionList"
    """<p>An array that specifies the Amazon Web Services Regions for a Region switch plan. Specify two Regions.</p>"""
    recovery_approach: "capo_arc_region_switch.types.recovery_approach.RecoveryApproach"
    """<p>The recovery approach for a Region switch plan, which can be active/active (activeActive) or active/passive (activePassive).</p>"""
    primary_region: NotRequired["capo_arc_region_switch.types.region.Region"]
    """<p>The primary Amazon Web Services Region for the application. This is the Region where the application normally runs before any Region switch occurs.</p>"""
    tags: NotRequired["capo_arc_region_switch.types.tags.Tags"]
    """<p>The tags to apply to the Region switch plan.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreatePlanRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    import capo_arc_region_switch.types.workflow_list

    out["workflows"] = (
        capo_arc_region_switch.types.workflow_list._serialize_aws_json_1_0(
            value["workflows"]
        )
    )
    out["executionRole"] = value["execution_role"]
    if "recovery_time_objective_minutes" in value:
        out["recoveryTimeObjectiveMinutes"] = value["recovery_time_objective_minutes"]
    if "associated_alarms" in value:
        import capo_arc_region_switch.types.associated_alarm_map

        out["associatedAlarms"] = (
            capo_arc_region_switch.types.associated_alarm_map._serialize_aws_json_1_0(
                value["associated_alarms"]
            )
        )
    if "triggers" in value:
        import capo_arc_region_switch.types.trigger_list

        out["triggers"] = (
            capo_arc_region_switch.types.trigger_list._serialize_aws_json_1_0(
                value["triggers"]
            )
        )
    if "report_configuration" in value:
        import capo_arc_region_switch.types.report_configuration

        out["reportConfiguration"] = (
            capo_arc_region_switch.types.report_configuration._serialize_aws_json_1_0(
                value["report_configuration"]
            )
        )
    if "service_quota_checks_enabled" in value:
        out["serviceQuotaChecksEnabled"] = value["service_quota_checks_enabled"]
    out["name"] = value["name"]
    import capo_arc_region_switch.types.region_list

    out["regions"] = capo_arc_region_switch.types.region_list._serialize_aws_json_1_0(
        value["regions"]
    )
    import capo_arc_region_switch.types.recovery_approach

    out["recoveryApproach"] = (
        capo_arc_region_switch.types.recovery_approach._serialize_aws_json_1_0(
            value["recovery_approach"]
        )
    )
    if "primary_region" in value:
        out["primaryRegion"] = value["primary_region"]
    if "tags" in value:
        import capo_arc_region_switch.types.tags

        out["tags"] = capo_arc_region_switch.types.tags._serialize_aws_json_1_0(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreatePlanRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    import capo_arc_region_switch.types.workflow_list

    out["workflows"] = capo_arc_region_switch.types.workflow_list._serialize_cbor(
        value["workflows"]
    )
    out["executionRole"] = value["execution_role"]
    if "recovery_time_objective_minutes" in value:
        out["recoveryTimeObjectiveMinutes"] = value["recovery_time_objective_minutes"]
    if "associated_alarms" in value:
        import capo_arc_region_switch.types.associated_alarm_map

        out["associatedAlarms"] = (
            capo_arc_region_switch.types.associated_alarm_map._serialize_cbor(
                value["associated_alarms"]
            )
        )
    if "triggers" in value:
        import capo_arc_region_switch.types.trigger_list

        out["triggers"] = capo_arc_region_switch.types.trigger_list._serialize_cbor(
            value["triggers"]
        )
    if "report_configuration" in value:
        import capo_arc_region_switch.types.report_configuration

        out["reportConfiguration"] = (
            capo_arc_region_switch.types.report_configuration._serialize_cbor(
                value["report_configuration"]
            )
        )
    if "service_quota_checks_enabled" in value:
        out["serviceQuotaChecksEnabled"] = value["service_quota_checks_enabled"]
    out["name"] = value["name"]
    import capo_arc_region_switch.types.region_list

    out["regions"] = capo_arc_region_switch.types.region_list._serialize_cbor(
        value["regions"]
    )
    import capo_arc_region_switch.types.recovery_approach

    out["recoveryApproach"] = (
        capo_arc_region_switch.types.recovery_approach._serialize_cbor(
            value["recovery_approach"]
        )
    )
    if "primary_region" in value:
        out["primaryRegion"] = value["primary_region"]
    if "tags" in value:
        import capo_arc_region_switch.types.tags

        out["tags"] = capo_arc_region_switch.types.tags._serialize_cbor(value["tags"])
    return out


def _redact_sensitive(value: CreatePlanRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "workflows" in value:
        import capo_arc_region_switch.types.workflow_list

        out["workflows"] = capo_arc_region_switch.types.workflow_list._redact_sensitive(
            value["workflows"]
        )
    return out
