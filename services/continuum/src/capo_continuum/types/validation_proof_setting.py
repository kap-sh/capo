"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationProofSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.validation_proof_setting_items
    import capo_continuum.types.validation_proof_setting_text


class ValidationProofSetting(TypedDict, closed=True):
    test_boundary: (
        "capo_continuum.types.validation_proof_setting_text.ValidationProofSettingText"
    )
    """<p>What was exercised for real. Plain text, including literal technical expressions.</p>"""
    conditions: "capo_continuum.types.validation_proof_setting_items.ValidationProofSettingItems"
    """<p>Preconditions the agent declared. Empty means none declared.</p>"""
    substitutions: "capo_continuum.types.validation_proof_setting_items.ValidationProofSettingItems"
    """<p>Mocks or substitutes the agent declared. Empty means none declared.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationProofSetting) -> dict:
    out: dict = {}
    out["testBoundary"] = value["test_boundary"]
    import capo_continuum.types.validation_proof_setting_items

    out["conditions"] = (
        capo_continuum.types.validation_proof_setting_items.serialize_json(
            value["conditions"]
        )
    )
    import capo_continuum.types.validation_proof_setting_items

    out["substitutions"] = (
        capo_continuum.types.validation_proof_setting_items.serialize_json(
            value["substitutions"]
        )
    )
    return out


def deserialize_json(data: dict) -> ValidationProofSetting:
    out: ValidationProofSetting = {}  # type: ignore[typeddict-item]
    if data.get("testBoundary") is not None:
        out["test_boundary"] = data["testBoundary"]
    else:
        out["test_boundary"] = ""
    if data.get("conditions") is not None:
        import capo_continuum.types.validation_proof_setting_items

        out["conditions"] = (
            capo_continuum.types.validation_proof_setting_items.deserialize_json(
                data["conditions"]
            )
        )
    else:
        out["conditions"] = []
    if data.get("substitutions") is not None:
        import capo_continuum.types.validation_proof_setting_items

        out["substitutions"] = (
            capo_continuum.types.validation_proof_setting_items.deserialize_json(
                data["substitutions"]
            )
        )
    else:
        out["substitutions"] = []
    return out
