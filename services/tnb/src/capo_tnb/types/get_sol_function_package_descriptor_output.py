"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolFunctionPackageDescriptorOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.descriptor_content_type


class GetSolFunctionPackageDescriptorOutput(TypedDict, closed=True):
    content_type: NotRequired[
        "capo_tnb.types.descriptor_content_type.DescriptorContentType"
    ]
    """<p>Indicates the media type of the resource.</p>"""
    vnfd: NotRequired["bytes"]
    """<p>Contents of the function package descriptor.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSolFunctionPackageDescriptorOutput:
    out: GetSolFunctionPackageDescriptorOutput = {}  # type: ignore[typeddict-item]
    if data.get("vnfd") is not None:
        import capo_tnb.types._prelude.blob

        out["vnfd"] = capo_tnb.types._prelude.blob._deserialize_json(data["vnfd"])
    return out
