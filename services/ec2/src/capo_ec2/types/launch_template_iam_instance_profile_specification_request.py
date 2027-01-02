"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateIamInstanceProfileSpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class LaunchTemplateIamInstanceProfileSpecificationRequest(TypedDict, closed=True):
    arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the instance profile.</p>"""
    name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the instance profile.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateIamInstanceProfileSpecificationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "arn" in value:
        pairs.append((f"{key_prefix}Arn", str(value["arn"])))
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
