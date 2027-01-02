"""Generated from Smithy shape ``com.amazonaws.dlm#CrossRegionCopyAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.cross_region_copy_retain_rule
    import capo_dlm.types.encryption_configuration
    import capo_dlm.types.target


class CrossRegionCopyAction(TypedDict, closed=True):
    target: NotRequired["capo_dlm.types.target.Target"]
    """<p>The target Region.</p>"""
    encryption_configuration: NotRequired[
        "capo_dlm.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The encryption settings for the copied snapshot.</p>"""
    retain_rule: NotRequired[
        "capo_dlm.types.cross_region_copy_retain_rule.CrossRegionCopyRetainRule"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CrossRegionCopyAction) -> dict:
    out: dict = {}
    if "target" in value:
        out["Target"] = value["target"]
    if "encryption_configuration" in value:
        import capo_dlm.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_dlm.types.encryption_configuration._serialize_json(
                value["encryption_configuration"]
            )
        )
    if "retain_rule" in value:
        import capo_dlm.types.cross_region_copy_retain_rule

        out["RetainRule"] = (
            capo_dlm.types.cross_region_copy_retain_rule._serialize_json(
                value["retain_rule"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CrossRegionCopyAction:
    out: CrossRegionCopyAction = {}  # type: ignore[typeddict-item]
    if data.get("Target") is not None:
        out["target"] = data["Target"]
    if data.get("EncryptionConfiguration") is not None:
        import capo_dlm.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_dlm.types.encryption_configuration._deserialize_json(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("RetainRule") is not None:
        import capo_dlm.types.cross_region_copy_retain_rule

        out["retain_rule"] = (
            capo_dlm.types.cross_region_copy_retain_rule._deserialize_json(
                data["RetainRule"]
            )
        )
    return out
