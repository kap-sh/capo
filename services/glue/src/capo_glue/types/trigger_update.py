"""Generated from Smithy shape ``com.amazonaws.glue#TriggerUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.action_list
    import capo_glue.types.description_string
    import capo_glue.types.event_batching_condition
    import capo_glue.types.generic_string
    import capo_glue.types.name_string
    import capo_glue.types.predicate


class TriggerUpdate(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>Reserved for future use.</p>"""
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>A description of this trigger.</p>"""
    schedule: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A <code>cron</code> expression used to specify the schedule (see <a href="https://docs.aws.amazon.com/glue/latest/dg/monitor-data-warehouse-schedule.html">Time-Based Schedules for Jobs and Crawlers</a>. For example, to run something every day at 12:15 UTC, you would specify: <code>cron(15 12 * * ? *)</code>.</p>"""
    actions: NotRequired["capo_glue.types.action_list.ActionList"]
    """<p>The actions initiated by this trigger.</p>"""
    predicate: NotRequired["capo_glue.types.predicate.Predicate"]
    """<p>The predicate of this trigger, which defines when it will fire.</p>"""
    event_batching_condition: NotRequired[
        "capo_glue.types.event_batching_condition.EventBatchingCondition"
    ]
    """<p>Batch condition that must be met (specified number of events received or batch time window expired) before EventBridge event trigger fires.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TriggerUpdate) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "schedule" in value:
        out["Schedule"] = value["schedule"]
    if "actions" in value:
        import capo_glue.types.action_list

        out["Actions"] = capo_glue.types.action_list._serialize_aws_json_1_1(
            value["actions"]
        )
    if "predicate" in value:
        import capo_glue.types.predicate

        out["Predicate"] = capo_glue.types.predicate._serialize_aws_json_1_1(
            value["predicate"]
        )
    if "event_batching_condition" in value:
        import capo_glue.types.event_batching_condition

        out["EventBatchingCondition"] = (
            capo_glue.types.event_batching_condition._serialize_aws_json_1_1(
                value["event_batching_condition"]
            )
        )
    return out
