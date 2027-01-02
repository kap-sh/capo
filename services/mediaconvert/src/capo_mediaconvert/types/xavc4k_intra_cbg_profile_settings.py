"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Xavc4kIntraCbgProfileSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.xavc4k_intra_cbg_profile_class


class Xavc4kIntraCbgProfileSettings(TypedDict, closed=True):
    xavc_class: NotRequired[
        "capo_mediaconvert.types.xavc4k_intra_cbg_profile_class.Xavc4kIntraCbgProfileClass"
    ]
    """Specify the XAVC Intra 4k (CBG) Class to set the bitrate of your output. Outputs of the same class have similar image quality over the operating points that are valid for that class."""


# --- restJson1 ser/de ---
def _serialize_json(value: Xavc4kIntraCbgProfileSettings) -> dict:
    out: dict = {}
    if "xavc_class" in value:
        import capo_mediaconvert.types.xavc4k_intra_cbg_profile_class

        out["xavcClass"] = (
            capo_mediaconvert.types.xavc4k_intra_cbg_profile_class._serialize_json(
                value["xavc_class"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Xavc4kIntraCbgProfileSettings:
    out: Xavc4kIntraCbgProfileSettings = {}  # type: ignore[typeddict-item]
    if data.get("xavcClass") is not None:
        import capo_mediaconvert.types.xavc4k_intra_cbg_profile_class

        out["xavc_class"] = (
            capo_mediaconvert.types.xavc4k_intra_cbg_profile_class._deserialize_json(
                data["xavcClass"]
            )
        )
    return out
