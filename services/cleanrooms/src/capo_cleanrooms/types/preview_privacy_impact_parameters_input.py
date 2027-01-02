"""Generated from Smithy shape ``com.amazonaws.cleanrooms#PreviewPrivacyImpactParametersInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.differential_privacy_preview_parameters_input


class PreviewPrivacyImpactParametersInputDifferentialPrivacyMember(
    TypedDict, closed=True
):
    differentialPrivacy: "capo_cleanrooms.types.differential_privacy_preview_parameters_input.DifferentialPrivacyPreviewParametersInput"


PreviewPrivacyImpactParametersInput: TypeAlias = (
    PreviewPrivacyImpactParametersInputDifferentialPrivacyMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PreviewPrivacyImpactParametersInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PreviewPrivacyImpactParametersInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "differentialPrivacy" in value:
        import capo_cleanrooms.types.differential_privacy_preview_parameters_input

        return {
            "differentialPrivacy": capo_cleanrooms.types.differential_privacy_preview_parameters_input._serialize_json(
                value["differentialPrivacy"]
            )
        }
    else:
        raise SerializationError(
            "PreviewPrivacyImpactParametersInput: no variant present"
        )
