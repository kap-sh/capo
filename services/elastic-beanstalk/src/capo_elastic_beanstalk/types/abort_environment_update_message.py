"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#AbortEnvironmentUpdateMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_id
    import capo_elastic_beanstalk.types.environment_name


class AbortEnvironmentUpdateMessage(TypedDict, closed=True):
    environment_id: NotRequired[
        "capo_elastic_beanstalk.types.environment_id.EnvironmentId"
    ]
    """<p>This specifies the ID of the environment with the in-progress update that you want to cancel.</p>"""
    environment_name: NotRequired[
        "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    ]
    """<p>This specifies the name of the environment with the in-progress update that you want to cancel.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AbortEnvironmentUpdateMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "environment_id" in value:
        pairs.append((f"{key_prefix}EnvironmentId", str(value["environment_id"])))
    if "environment_name" in value:
        pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))
