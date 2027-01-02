"""Generated from Smithy shape ``com.amazonaws.macie2#GetRevealConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.retrieval_configuration
    import capo_macie2.types.reveal_configuration


class GetRevealConfigurationResponse(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_macie2.types.reveal_configuration.RevealConfiguration"
    ]
    """<p>The KMS key that's used to encrypt the sensitive data, and the status of the configuration for the Amazon Macie account.</p>"""
    retrieval_configuration: NotRequired[
        "capo_macie2.types.retrieval_configuration.RetrievalConfiguration"
    ]
    """<p>The access method and settings that are used to retrieve the sensitive data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRevealConfigurationResponse:
    out: GetRevealConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_macie2.types.reveal_configuration

        out["configuration"] = capo_macie2.types.reveal_configuration._deserialize_json(
            data["configuration"]
        )
    if data.get("retrievalConfiguration") is not None:
        import capo_macie2.types.retrieval_configuration

        out["retrieval_configuration"] = (
            capo_macie2.types.retrieval_configuration._deserialize_json(
                data["retrievalConfiguration"]
            )
        )
    return out
