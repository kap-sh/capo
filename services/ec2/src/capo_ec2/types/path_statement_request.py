"""Generated from Smithy shape ``com.amazonaws.ec2#PathStatementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.packet_header_statement_request
    import capo_ec2.types.resource_statement_request


class PathStatementRequest(TypedDict, closed=True):
    packet_header_statement: NotRequired[
        "capo_ec2.types.packet_header_statement_request.PacketHeaderStatementRequest"
    ]
    """<p>The packet header statement.</p>"""
    resource_statement: NotRequired[
        "capo_ec2.types.resource_statement_request.ResourceStatementRequest"
    ]
    """<p>The resource statement.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PathStatementRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "packet_header_statement" in value:
        import capo_ec2.types.packet_header_statement_request

        capo_ec2.types.packet_header_statement_request._serialize_ec2_query(
            value["packet_header_statement"],
            pairs,
            f"{key_prefix}PacketHeaderStatement",
        )
    if "resource_statement" in value:
        import capo_ec2.types.resource_statement_request

        capo_ec2.types.resource_statement_request._serialize_ec2_query(
            value["resource_statement"], pairs, f"{key_prefix}ResourceStatement"
        )
