"""Generated from Smithy shape ``com.amazonaws.ram#PromoteResourceShareCreatedFromPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ram.types.string


class PromoteResourceShareCreatedFromPolicyRequest(TypedDict, closed=True):
    resource_share_arn: "capo_ram.types.string.String"
    """<p>Specifies the <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Name (ARN)</a> of the resource share to promote.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PromoteResourceShareCreatedFromPolicyRequest) -> dict:
    out: dict = {}
    return out
