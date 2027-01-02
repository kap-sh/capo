"""Generated from Smithy shape ``com.amazonaws.redshift#PutResourcePolicyMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class PutResourcePolicyMessage(TypedDict, closed=True):
    resource_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the resource of which its resource policy is updated.</p>"""
    policy: NotRequired["capo_redshift.types.string.String"]
    """<p>The content of the resource policy being updated.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: PutResourcePolicyMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))
    if "policy" in value:
        pairs.append((f"{key_prefix}Policy", str(value["policy"])))
