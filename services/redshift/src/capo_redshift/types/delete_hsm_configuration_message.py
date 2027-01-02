"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteHsmConfigurationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeleteHsmConfigurationMessage(TypedDict, closed=True):
    hsm_configuration_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the Amazon Redshift HSM configuration to be deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteHsmConfigurationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "hsm_configuration_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}HsmConfigurationIdentifier",
                str(value["hsm_configuration_identifier"]),
            )
        )
