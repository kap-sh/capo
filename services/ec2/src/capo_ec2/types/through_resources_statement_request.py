"""Generated from Smithy shape ``com.amazonaws.ec2#ThroughResourcesStatementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.resource_statement_request


class ThroughResourcesStatementRequest(TypedDict, closed=True):
    resource_statement: NotRequired[
        "capo_ec2.types.resource_statement_request.ResourceStatementRequest"
    ]
    """<p>The resource statement.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ThroughResourcesStatementRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_statement" in value:
        import capo_ec2.types.resource_statement_request

        capo_ec2.types.resource_statement_request._serialize_ec2_query(
            value["resource_statement"], pairs, f"{key_prefix}ResourceStatement"
        )
