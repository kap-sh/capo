"""Generated from Smithy shape ``com.amazonaws.ec2#CreateDefaultVpcResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc


class CreateDefaultVpcResult(TypedDict, closed=True):
    vpc: NotRequired["capo_ec2.types.vpc.Vpc"]
    """<p>Information about the VPC.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateDefaultVpcResult:
    out: CreateDefaultVpcResult = {}  # type: ignore[typeddict-item]
    child_vpc = el.find("vpc")
    if child_vpc is not None:
        import capo_ec2.types.vpc

        out["vpc"] = capo_ec2.types.vpc._deserialize_ec2_query(child_vpc)
    return out
