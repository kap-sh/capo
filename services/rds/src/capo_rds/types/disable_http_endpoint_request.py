"""Generated from Smithy shape ``com.amazonaws.rds#DisableHttpEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string


class DisableHttpEndpointRequest(TypedDict, closed=True):
    resource_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the DB cluster.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DisableHttpEndpointRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
