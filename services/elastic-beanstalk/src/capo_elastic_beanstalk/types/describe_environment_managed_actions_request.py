"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DescribeEnvironmentManagedActionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.action_status
    import capo_elastic_beanstalk.types.string


class DescribeEnvironmentManagedActionsRequest(TypedDict, closed=True):
    environment_name: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>The name of the target environment.</p>"""
    environment_id: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>The environment ID of the target environment.</p>"""
    status: NotRequired["capo_elastic_beanstalk.types.action_status.ActionStatus"]
    """<p>To show only actions with a particular status, specify a status.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeEnvironmentManagedActionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "environment_name" in value:
        pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))
    if "environment_id" in value:
        pairs.append((f"{key_prefix}EnvironmentId", str(value["environment_id"])))
    if "status" in value:
        import capo_elastic_beanstalk.types.action_status

        capo_elastic_beanstalk.types.action_status._serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
