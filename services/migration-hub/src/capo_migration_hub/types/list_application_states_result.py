"""Generated from Smithy shape ``com.amazonaws.migrationhub#ListApplicationStatesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub.types.application_state_list
    import capo_migration_hub.types.token


class ListApplicationStatesResult(TypedDict, closed=True):
    application_state_list: NotRequired[
        "capo_migration_hub.types.application_state_list.ApplicationStateList"
    ]
    """<p>A list of Applications that exist in Application Discovery Service.</p>"""
    next_token: NotRequired["capo_migration_hub.types.token.Token"]
    """<p>If a <code>NextToken</code> was returned by a previous call, there are more results available. To retrieve the next page of results, make the call again using the returned token in <code>NextToken</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListApplicationStatesResult:
    out: ListApplicationStatesResult = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationStateList") is not None:
        import capo_migration_hub.types.application_state_list

        out["application_state_list"] = (
            capo_migration_hub.types.application_state_list._deserialize_aws_json_1_1(
                data["ApplicationStateList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
