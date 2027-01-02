"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_arns_list
    import capo_quicksight.types.day_of_the_week
    import capo_quicksight.types.q_business_insights_status
    import capo_quicksight.types.string
    import capo_quicksight.types.visual_custom_action_defaults
    import capo_quicksight.types.visual_messages


class AssetOptions(TypedDict, closed=True):
    timezone: NotRequired["capo_quicksight.types.string.String"]
    """<p>Determines the timezone for the analysis.</p>"""
    week_start: NotRequired["capo_quicksight.types.day_of_the_week.DayOfTheWeek"]
    """<p>Determines the week start day for an analysis.</p>"""
    q_business_insights_status: NotRequired[
        "capo_quicksight.types.q_business_insights_status.QBusinessInsightsStatus"
    ]
    """<p>Determines whether insight summaries from Amazon Q Business are allowed in Dashboard Q&A.</p>"""
    excluded_data_set_arns: NotRequired[
        "capo_quicksight.types.data_set_arns_list.DataSetArnsList"
    ]
    """<p>A list of dataset ARNS to exclude from Dashboard Q&A.</p>"""
    custom_action_defaults: NotRequired[
        "capo_quicksight.types.visual_custom_action_defaults.VisualCustomActionDefaults"
    ]
    """<p>A list of visual custom actions for the analysis.</p>"""
    visual_messages: NotRequired["capo_quicksight.types.visual_messages.VisualMessages"]
    """<p>The configuration options for the messages that are displayed on visuals in the analysis.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssetOptions) -> dict:
    out: dict = {}
    if "timezone" in value:
        out["Timezone"] = value["timezone"]
    if "week_start" in value:
        import capo_quicksight.types.day_of_the_week

        out["WeekStart"] = capo_quicksight.types.day_of_the_week._serialize_json(
            value["week_start"]
        )
    if "q_business_insights_status" in value:
        import capo_quicksight.types.q_business_insights_status

        out["QBusinessInsightsStatus"] = (
            capo_quicksight.types.q_business_insights_status._serialize_json(
                value["q_business_insights_status"]
            )
        )
    if "excluded_data_set_arns" in value:
        import capo_quicksight.types.data_set_arns_list

        out["ExcludedDataSetArns"] = (
            capo_quicksight.types.data_set_arns_list._serialize_json(
                value["excluded_data_set_arns"]
            )
        )
    if "custom_action_defaults" in value:
        import capo_quicksight.types.visual_custom_action_defaults

        out["CustomActionDefaults"] = (
            capo_quicksight.types.visual_custom_action_defaults._serialize_json(
                value["custom_action_defaults"]
            )
        )
    if "visual_messages" in value:
        import capo_quicksight.types.visual_messages

        out["VisualMessages"] = capo_quicksight.types.visual_messages._serialize_json(
            value["visual_messages"]
        )
    return out


def _deserialize_json(data: dict) -> AssetOptions:
    out: AssetOptions = {}  # type: ignore[typeddict-item]
    if data.get("Timezone") is not None:
        out["timezone"] = data["Timezone"]
    if data.get("WeekStart") is not None:
        import capo_quicksight.types.day_of_the_week

        out["week_start"] = capo_quicksight.types.day_of_the_week._deserialize_json(
            data["WeekStart"]
        )
    if data.get("QBusinessInsightsStatus") is not None:
        import capo_quicksight.types.q_business_insights_status

        out["q_business_insights_status"] = (
            capo_quicksight.types.q_business_insights_status._deserialize_json(
                data["QBusinessInsightsStatus"]
            )
        )
    if data.get("ExcludedDataSetArns") is not None:
        import capo_quicksight.types.data_set_arns_list

        out["excluded_data_set_arns"] = (
            capo_quicksight.types.data_set_arns_list._deserialize_json(
                data["ExcludedDataSetArns"]
            )
        )
    if data.get("CustomActionDefaults") is not None:
        import capo_quicksight.types.visual_custom_action_defaults

        out["custom_action_defaults"] = (
            capo_quicksight.types.visual_custom_action_defaults._deserialize_json(
                data["CustomActionDefaults"]
            )
        )
    if data.get("VisualMessages") is not None:
        import capo_quicksight.types.visual_messages

        out["visual_messages"] = (
            capo_quicksight.types.visual_messages._deserialize_json(
                data["VisualMessages"]
            )
        )
    return out
