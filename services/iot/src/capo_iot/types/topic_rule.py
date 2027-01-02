"""Generated from Smithy shape ``com.amazonaws.iot#TopicRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.action
    import capo_iot.types.action_list
    import capo_iot.types.aws_iot_sql_version
    import capo_iot.types.created_at_date
    import capo_iot.types.description
    import capo_iot.types.is_disabled
    import capo_iot.types.rule_name
    import capo_iot.types.sql


class TopicRule(TypedDict, closed=True):
    rule_name: NotRequired["capo_iot.types.rule_name.RuleName"]
    """<p>The name of the rule.</p>"""
    sql: NotRequired["capo_iot.types.sql.SQL"]
    """<p>The SQL statement used to query the topic. When using a SQL query with multiple lines, be sure to escape the newline characters.</p>"""
    description: NotRequired["capo_iot.types.description.Description"]
    """<p>The description of the rule.</p>"""
    created_at: NotRequired["capo_iot.types.created_at_date.CreatedAtDate"]
    """<p>The date and time the rule was created.</p>"""
    actions: NotRequired["capo_iot.types.action_list.ActionList"]
    """<p>The actions associated with the rule.</p>"""
    rule_disabled: NotRequired["capo_iot.types.is_disabled.IsDisabled"]
    """<p>Specifies whether the rule is disabled.</p>"""
    aws_iot_sql_version: NotRequired[
        "capo_iot.types.aws_iot_sql_version.AwsIotSqlVersion"
    ]
    """<p>The version of the SQL rules engine to use when evaluating the rule.</p>"""
    error_action: NotRequired["capo_iot.types.action.Action"]
    """<p>The action to perform when an error occurs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TopicRule:
    out: TopicRule = {}  # type: ignore[typeddict-item]
    if data.get("ruleName") is not None:
        out["rule_name"] = data["ruleName"]
    if data.get("sql") is not None:
        out["sql"] = data["sql"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdAt") is not None:
        import capo_iot.types.created_at_date

        out["created_at"] = capo_iot.types.created_at_date._deserialize_json(
            data["createdAt"]
        )
    if data.get("actions") is not None:
        import capo_iot.types.action_list

        out["actions"] = capo_iot.types.action_list._deserialize_json(data["actions"])
    if data.get("ruleDisabled") is not None:
        out["rule_disabled"] = data["ruleDisabled"]
    if data.get("awsIotSqlVersion") is not None:
        out["aws_iot_sql_version"] = data["awsIotSqlVersion"]
    if data.get("errorAction") is not None:
        import capo_iot.types.action

        out["error_action"] = capo_iot.types.action._deserialize_json(
            data["errorAction"]
        )
    return out
