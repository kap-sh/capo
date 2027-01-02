"""Generated from Smithy shape ``com.amazonaws.macie2#UpdateRevealConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.reveal_configuration
    import capo_macie2.types.update_retrieval_configuration


class UpdateRevealConfigurationRequest(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_macie2.types.reveal_configuration.RevealConfiguration"
    ]
    """<p>The KMS key to use to encrypt the sensitive data, and the status of the configuration for the Amazon Macie account.</p>"""
    retrieval_configuration: NotRequired[
        "capo_macie2.types.update_retrieval_configuration.UpdateRetrievalConfiguration"
    ]
    """<p>The access method and settings to use when retrieving the sensitive data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateRevealConfigurationRequest) -> dict:
    out: dict = {}
    if "configuration" in value:
        import capo_macie2.types.reveal_configuration

        out["configuration"] = capo_macie2.types.reveal_configuration._serialize_json(
            value["configuration"]
        )
    if "retrieval_configuration" in value:
        import capo_macie2.types.update_retrieval_configuration

        out["retrievalConfiguration"] = (
            capo_macie2.types.update_retrieval_configuration._serialize_json(
                value["retrieval_configuration"]
            )
        )
    return out
