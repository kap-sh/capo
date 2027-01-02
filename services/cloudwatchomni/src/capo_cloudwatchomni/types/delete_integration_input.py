"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteIntegrationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.integration_identifier


class DeleteIntegrationInput(TypedDict, closed=True):
    identifier: "capo_cloudwatchomni.types.integration_identifier.IntegrationIdentifier"
    """Identifies the integration to delete — exactly one of integrationId, integrationArn, or integrationName."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteIntegrationInput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.integration_identifier

    out["identifier"] = (
        capo_cloudwatchomni.types.integration_identifier._serialize_cbor(
            value["identifier"]
        )
    )
    return out
