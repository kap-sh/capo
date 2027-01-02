"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeEnvironmentManagedActionHistoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_id
    import capo_elastic_beanstalk.types.environment_name
    import capo_elastic_beanstalk.types.managed_action_history_max_items
    import capo_elastic_beanstalk.types.string


class DescribeEnvironmentManagedActionHistoryRequest(TypedDict, closed=True):
    environment_id: NotRequired[
        "capo_elastic_beanstalk.types.environment_id.EnvironmentId"
    ]
    """<p>The environment ID of the target environment.</p>"""
    environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>The name of the target environment.</p>"""
    next_token: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>The pagination token returned by a previous request.</p>"""
    max_items: NotRequired[
        "capo_elastic_beanstalk.types.managed_action_history_max_items.ManagedActionHistoryMaxItems"
    ]
    """<p>The maximum number of items to return for a single request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeEnvironmentManagedActionHistoryRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "environment_id" in value:
        pairs.append((f"{key_prefix}EnvironmentId", str(value["environment_id"])))
    if "environment_name" in value:
        pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_items" in value:
        pairs.append((f"{key_prefix}MaxItems", str(value["max_items"])))
