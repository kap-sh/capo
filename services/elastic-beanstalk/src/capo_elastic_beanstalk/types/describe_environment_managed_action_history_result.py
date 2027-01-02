"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeEnvironmentManagedActionHistoryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.managed_action_history_items
    import capo_elastic_beanstalk.types.string


class DescribeEnvironmentManagedActionHistoryResult(TypedDict, closed=True):
    managed_action_history_items: NotRequired[
        "capo_elastic_beanstalk.types.managed_action_history_items.ManagedActionHistoryItems"
    ]
    """<p>A list of completed and failed managed actions.</p>"""
    next_token: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>A pagination token that you pass to <a>DescribeEnvironmentManagedActionHistory</a> to get the next page of results.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeEnvironmentManagedActionHistoryResult:
    out: DescribeEnvironmentManagedActionHistoryResult = {}  # type: ignore[typeddict-item]
    child_managed_action_history_items = el.find("ManagedActionHistoryItems")
    if child_managed_action_history_items is not None:
        import capo_elastic_beanstalk.types.managed_action_history_items

        out["managed_action_history_items"] = (
            capo_elastic_beanstalk.types.managed_action_history_items._deserialize_query(
                child_managed_action_history_items
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
