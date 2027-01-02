"""Generated from Smithy shape ``com.amazonaws.redshift#GetResourcePolicyMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class GetResourcePolicyMessage(TypedDict, closed=True):
    resource_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the resource of which its resource policy is fetched.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetResourcePolicyMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
