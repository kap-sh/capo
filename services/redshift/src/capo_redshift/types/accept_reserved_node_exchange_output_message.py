"""Generated from Smithy shape ``com.amazonaws.redshift#AcceptReservedNodeExchangeOutputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.reserved_node


class AcceptReservedNodeExchangeOutputMessage(TypedDict, closed=True):
    exchanged_reserved_node: NotRequired[
        "capo_redshift.types.reserved_node.ReservedNode"
    ]
    """<p></p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AcceptReservedNodeExchangeOutputMessage:
    out: AcceptReservedNodeExchangeOutputMessage = {}  # type: ignore[typeddict-item]
    child_exchanged_reserved_node = el.find("ExchangedReservedNode")
    if child_exchanged_reserved_node is not None:
        import capo_redshift.types.reserved_node

        out["exchanged_reserved_node"] = (
            capo_redshift.types.reserved_node._deserialize_query(
                child_exchanged_reserved_node
            )
        )
    return out
