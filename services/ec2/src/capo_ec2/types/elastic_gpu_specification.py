"""Generated from Smithy shape ``com.amazonaws.ec2#ElasticGpuSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class ElasticGpuSpecification(TypedDict, closed=True):
    type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of Elastic Graphics accelerator.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ElasticGpuSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        pairs.append((f"{key_prefix}Type", str(value["type"])))
