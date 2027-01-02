"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateConfiguredAudienceModelAssociationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_audience_model_association


class UpdateConfiguredAudienceModelAssociationOutput(TypedDict, closed=True):
    configured_audience_model_association: "capo_cleanrooms.types.configured_audience_model_association.ConfiguredAudienceModelAssociation"
    """<p>Details about the configured audience model association that you updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConfiguredAudienceModelAssociationOutput:
    out: UpdateConfiguredAudienceModelAssociationOutput = {}  # type: ignore[typeddict-item]
    if data.get("configuredAudienceModelAssociation") is not None:
        import capo_cleanrooms.types.configured_audience_model_association

        out["configured_audience_model_association"] = (
            capo_cleanrooms.types.configured_audience_model_association._deserialize_json(
                data["configuredAudienceModelAssociation"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateConfiguredAudienceModelAssociationOutput.configured_audience_model_association required"
        )
    return out
