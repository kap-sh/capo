"""Generated from Smithy shape ``com.amazonaws.mediaconvert#MxfAs10ProfileSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.mxf_as10_shim_name


class MxfAs10ProfileSettings(TypedDict, closed=True):
    shim_name: NotRequired["capo_mediaconvert.types.mxf_as10_shim_name.MxfAs10ShimName"]
    """Specify the AMWA AS-10 shim (constraint set) for this output. HIGH_HD_2014 is the only supported shim."""


# --- restJson1 ser/de ---
def _serialize_json(value: MxfAs10ProfileSettings) -> dict:
    out: dict = {}
    if "shim_name" in value:
        import capo_mediaconvert.types.mxf_as10_shim_name

        out["shimName"] = capo_mediaconvert.types.mxf_as10_shim_name._serialize_json(
            value["shim_name"]
        )
    return out


def _deserialize_json(data: dict) -> MxfAs10ProfileSettings:
    out: MxfAs10ProfileSettings = {}  # type: ignore[typeddict-item]
    if data.get("shimName") is not None:
        import capo_mediaconvert.types.mxf_as10_shim_name

        out["shim_name"] = capo_mediaconvert.types.mxf_as10_shim_name._deserialize_json(
            data["shimName"]
        )
    return out
