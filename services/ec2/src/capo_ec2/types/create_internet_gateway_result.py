"""Generated from Smithy shape ``com.amazonaws.ec2#CreateInternetGatewayResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.internet_gateway


class CreateInternetGatewayResult(TypedDict, closed=True):
    internet_gateway: NotRequired["capo_ec2.types.internet_gateway.InternetGateway"]
    """<p>Information about the internet gateway.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateInternetGatewayResult:
    out: CreateInternetGatewayResult = {}  # type: ignore[typeddict-item]
    child_internet_gateway = el.find("internetGateway")
    if child_internet_gateway is not None:
        import capo_ec2.types.internet_gateway

        out["internet_gateway"] = (
            capo_ec2.types.internet_gateway._deserialize_ec2_query(
                child_internet_gateway
            )
        )
    return out
