"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeEnvironmentManagedActionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.managed_actions


class DescribeEnvironmentManagedActionsResult(TypedDict, closed=True):
    managed_actions: NotRequired[
        "capo_elastic_beanstalk.types.managed_actions.ManagedActions"
    ]
    """<p>A list of upcoming and in-progress managed actions.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeEnvironmentManagedActionsResult:
    out: DescribeEnvironmentManagedActionsResult = {}  # type: ignore[typeddict-item]
    child_managed_actions = el.find("ManagedActions")
    if child_managed_actions is not None:
        import capo_elastic_beanstalk.types.managed_actions

        out["managed_actions"] = (
            capo_elastic_beanstalk.types.managed_actions._deserialize_query(
                child_managed_actions
            )
        )
    return out
