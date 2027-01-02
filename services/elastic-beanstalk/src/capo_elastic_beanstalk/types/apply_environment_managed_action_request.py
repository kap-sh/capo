"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ApplyEnvironmentManagedActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.string


class ApplyEnvironmentManagedActionRequest(TypedDict, closed=True):
    environment_name: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>The name of the target environment.</p>"""
    environment_id: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>The environment ID of the target environment.</p>"""
    action_id: "capo_elastic_beanstalk.types.string.String"
    """<p>The action ID of the scheduled managed action to execute.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ApplyEnvironmentManagedActionRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "environment_name" in value:
        pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))
    if "environment_id" in value:
        pairs.append((f"{key_prefix}EnvironmentId", str(value["environment_id"])))
    pairs.append((f"{key_prefix}ActionId", str(value["action_id"])))
