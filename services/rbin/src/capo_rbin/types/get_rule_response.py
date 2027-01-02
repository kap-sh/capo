"""Generated from Smithy shape ``com.amazonaws.rbin#GetRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rbin.types.description
    import capo_rbin.types.exclude_resource_tags
    import capo_rbin.types.lock_configuration
    import capo_rbin.types.lock_state
    import capo_rbin.types.resource_tags
    import capo_rbin.types.resource_type
    import capo_rbin.types.retention_period
    import capo_rbin.types.rule_arn
    import capo_rbin.types.rule_identifier
    import capo_rbin.types.rule_status
    import capo_rbin.types.time_stamp


class GetRuleResponse(TypedDict, closed=True):
    identifier: NotRequired["capo_rbin.types.rule_identifier.RuleIdentifier"]
    """<p>The unique ID of the retention rule.</p>"""
    description: NotRequired["capo_rbin.types.description.Description"]
    """<p>The retention rule description.</p>"""
    resource_type: NotRequired["capo_rbin.types.resource_type.ResourceType"]
    """<p>The resource type retained by the retention rule.</p>"""
    retention_period: NotRequired["capo_rbin.types.retention_period.RetentionPeriod"]
    """<p>Information about the retention period for which the retention rule is to retain resources.</p>"""
    resource_tags: NotRequired["capo_rbin.types.resource_tags.ResourceTags"]
    """<p>[Tag-level retention rules only] Information about the resource tags used to identify resources that are retained by the retention rule.</p>"""
    status: NotRequired["capo_rbin.types.rule_status.RuleStatus"]
    """<p>The state of the retention rule. Only retention rules that are in the <code>available</code> state retain resources.</p>"""
    lock_configuration: NotRequired[
        "capo_rbin.types.lock_configuration.LockConfiguration"
    ]
    """<p>Information about the retention rule lock configuration.</p>"""
    lock_state: NotRequired["capo_rbin.types.lock_state.LockState"]
    """<p>[Region-level retention rules only] The lock state for the retention rule.</p> <ul> <li> <p> <code>locked</code> - The retention rule is locked and can't be modified or deleted.</p> </li> <li> <p> <code>pending_unlock</code> - The retention rule has been unlocked but it is still within the unlock delay period. The retention rule can be modified or deleted only after the unlock delay period has expired.</p> </li> <li> <p> <code>unlocked</code> - The retention rule is unlocked and it can be modified or deleted by any user with the required permissions.</p> </li> <li> <p> <code>null</code> - The retention rule has never been locked. Once a retention rule has been locked, it can transition between the <code>locked</code> and <code>unlocked</code> states only; it can never transition back to <code>null</code>.</p> </li> </ul>"""
    lock_end_time: NotRequired["capo_rbin.types.time_stamp.TimeStamp"]
    """<p>The date and time at which the unlock delay is set to expire. Only returned for retention rules that have been unlocked and that are still within the unlock delay period.</p>"""
    rule_arn: NotRequired["capo_rbin.types.rule_arn.RuleArn"]
    """<p>The Amazon Resource Name (ARN) of the retention rule.</p>"""
    exclude_resource_tags: NotRequired[
        "capo_rbin.types.exclude_resource_tags.ExcludeResourceTags"
    ]
    """<p>[Region-level retention rules only] Information about the exclusion tags used to identify resources that are to be excluded, or ignored, by the retention rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRuleResponse:
    out: GetRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ResourceType") is not None:
        import capo_rbin.types.resource_type

        out["resource_type"] = capo_rbin.types.resource_type._deserialize_json(
            data["ResourceType"]
        )
    if data.get("RetentionPeriod") is not None:
        import capo_rbin.types.retention_period

        out["retention_period"] = capo_rbin.types.retention_period._deserialize_json(
            data["RetentionPeriod"]
        )
    if data.get("ResourceTags") is not None:
        import capo_rbin.types.resource_tags

        out["resource_tags"] = capo_rbin.types.resource_tags._deserialize_json(
            data["ResourceTags"]
        )
    if data.get("Status") is not None:
        import capo_rbin.types.rule_status

        out["status"] = capo_rbin.types.rule_status._deserialize_json(data["Status"])
    if data.get("LockConfiguration") is not None:
        import capo_rbin.types.lock_configuration

        out["lock_configuration"] = (
            capo_rbin.types.lock_configuration._deserialize_json(
                data["LockConfiguration"]
            )
        )
    if data.get("LockState") is not None:
        import capo_rbin.types.lock_state

        out["lock_state"] = capo_rbin.types.lock_state._deserialize_json(
            data["LockState"]
        )
    if data.get("LockEndTime") is not None:
        import capo_rbin.types.time_stamp

        out["lock_end_time"] = capo_rbin.types.time_stamp._deserialize_json(
            data["LockEndTime"]
        )
    if data.get("RuleArn") is not None:
        out["rule_arn"] = data["RuleArn"]
    if data.get("ExcludeResourceTags") is not None:
        import capo_rbin.types.exclude_resource_tags

        out["exclude_resource_tags"] = (
            capo_rbin.types.exclude_resource_tags._deserialize_json(
                data["ExcludeResourceTags"]
            )
        )
    return out
