"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ReferenceTrackerConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.recommendations_with_references_preference


class ReferenceTrackerConfiguration(TypedDict, closed=True):
    recommendations_with_references: "capo_kiro_admin.types.recommendations_with_references_preference.RecommendationsWithReferencesPreference"
    """Whether Kiro returns code suggestions that match public code and include a reference to it. - `ALLOW` - Return these suggestions, with their references. - `BLOCK` - Don't return these suggestions."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReferenceTrackerConfiguration) -> dict:
    out: dict = {}
    import capo_kiro_admin.types.recommendations_with_references_preference

    out["recommendationsWithReferences"] = (
        capo_kiro_admin.types.recommendations_with_references_preference._serialize_aws_json_1_0(
            value["recommendations_with_references"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReferenceTrackerConfiguration) -> dict:
    out: dict = {}
    import capo_kiro_admin.types.recommendations_with_references_preference

    out["recommendationsWithReferences"] = (
        capo_kiro_admin.types.recommendations_with_references_preference._serialize_cbor(
            value["recommendations_with_references"]
        )
    )
    return out
