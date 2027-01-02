"""Generated from Smithy shape ``com.amazonaws.rds#DeleteIntegrationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.integration_identifier


class DeleteIntegrationMessage(TypedDict, closed=True):
    integration_identifier: NotRequired[
        "capo_rds.types.integration_identifier.IntegrationIdentifier"
    ]
    """<p>The unique identifier of the integration.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteIntegrationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "integration_identifier" in value:
        pairs.append(
            (f"{key_prefix}IntegrationIdentifier", str(value["integration_identifier"]))
        )
