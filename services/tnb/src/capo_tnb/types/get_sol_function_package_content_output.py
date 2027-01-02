"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolFunctionPackageContentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.package_content_type


class GetSolFunctionPackageContentOutput(TypedDict, closed=True):
    content_type: NotRequired["capo_tnb.types.package_content_type.PackageContentType"]
    """<p>Indicates the media type of the resource.</p>"""
    package_content: NotRequired["bytes"]
    """<p>Contents of the function package.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSolFunctionPackageContentOutput:
    out: GetSolFunctionPackageContentOutput = {}  # type: ignore[typeddict-item]
    if data.get("packageContent") is not None:
        import capo_tnb.types._prelude.blob

        out["package_content"] = capo_tnb.types._prelude.blob._deserialize_json(
            data["packageContent"]
        )
    return out
