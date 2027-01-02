"""Generated from Smithy shape ``com.amazonaws.ec2#AccessScopePathRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.path_statement_request
    import capo_ec2.types.through_resources_statement_request_list


class AccessScopePathRequest(TypedDict, closed=True):
    source: NotRequired["capo_ec2.types.path_statement_request.PathStatementRequest"]
    """<p>The source.</p>"""
    destination: NotRequired[
        "capo_ec2.types.path_statement_request.PathStatementRequest"
    ]
    """<p>The destination.</p>"""
    through_resources: NotRequired[
        "capo_ec2.types.through_resources_statement_request_list.ThroughResourcesStatementRequestList"
    ]
    """<p>The through resources.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AccessScopePathRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "source" in value:
        import capo_ec2.types.path_statement_request

        capo_ec2.types.path_statement_request._serialize_ec2_query(
            value["source"], pairs, f"{key_prefix}Source"
        )
    if "destination" in value:
        import capo_ec2.types.path_statement_request

        capo_ec2.types.path_statement_request._serialize_ec2_query(
            value["destination"], pairs, f"{key_prefix}Destination"
        )
    if "through_resources" in value:
        import capo_ec2.types.through_resources_statement_request_list

        capo_ec2.types.through_resources_statement_request_list._serialize_ec2_query(
            value["through_resources"], pairs, f"{key_prefix}ThroughResource"
        )
