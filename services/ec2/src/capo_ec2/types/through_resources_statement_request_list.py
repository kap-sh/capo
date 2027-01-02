"""Generated from Smithy shape ``com.amazonaws.ec2#ThroughResourcesStatementRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.through_resources_statement_request

ThroughResourcesStatementRequestList: TypeAlias = list[
    "capo_ec2.types.through_resources_statement_request.ThroughResourcesStatementRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ThroughResourcesStatementRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.through_resources_statement_request

        capo_ec2.types.through_resources_statement_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
