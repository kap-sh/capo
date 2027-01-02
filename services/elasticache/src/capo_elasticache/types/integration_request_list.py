"""Generated from Smithy shape ``com.amazonaws.elasticache#IntegrationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.integration_request

IntegrationRequestList: TypeAlias = list[
    "capo_elasticache.types.integration_request.IntegrationRequest"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: IntegrationRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.integration_request

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.integration_request._serialize_query(
            item, pairs, f"{prefix}.IntegrationRequest.{n}"
        )


def _serialize_query_flat(
    value: IntegrationRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.integration_request

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.integration_request._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
