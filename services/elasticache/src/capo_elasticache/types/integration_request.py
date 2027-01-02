"""Generated from Smithy shape ``com.amazonaws.elasticache#IntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.integration_type


class IntegrationRequest(TypedDict, closed=True):
    integration_type: NotRequired[
        "capo_elasticache.types.integration_type.IntegrationType"
    ]
    """<p>The integration type to enable. Must be <code>dynamodb</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: IntegrationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "integration_type" in value:
        import capo_elasticache.types.integration_type

        capo_elasticache.types.integration_type._serialize_query(
            value["integration_type"], pairs, f"{key_prefix}IntegrationType"
        )
