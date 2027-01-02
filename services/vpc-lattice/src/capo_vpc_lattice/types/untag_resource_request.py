"""Generated from Smithy shape ``com.amazonaws.vpclattice#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.arn
    import capo_vpc_lattice.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_vpc_lattice.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: "capo_vpc_lattice.types.tag_keys.TagKeys"
    """<p>The tag keys of the tags to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
