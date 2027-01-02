"""Generated from Smithy shape ``com.amazonaws.redshift#AcceptReservedNodeExchangeInputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class AcceptReservedNodeExchangeInputMessage(TypedDict, closed=True):
    reserved_node_id: NotRequired["capo_redshift.types.string.String"]
    """<p>A string representing the node identifier of the DC1 Reserved Node to be exchanged.</p>"""
    target_reserved_node_offering_id: NotRequired["capo_redshift.types.string.String"]
    """<p>The unique identifier of the DC2 Reserved Node offering to be used for the exchange. You can obtain the value for the parameter by calling <a>GetReservedNodeExchangeOfferings</a> </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AcceptReservedNodeExchangeInputMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "reserved_node_id" in value:
        pairs.append((f"{key_prefix}ReservedNodeId", str(value["reserved_node_id"])))
    if "target_reserved_node_offering_id" in value:
        pairs.append(
            (
                f"{key_prefix}TargetReservedNodeOfferingId",
                str(value["target_reserved_node_offering_id"]),
            )
        )
