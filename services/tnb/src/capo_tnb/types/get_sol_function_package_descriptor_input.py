"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolFunctionPackageDescriptorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.descriptor_content_type
    import capo_tnb.types.vnf_pkg_id


class GetSolFunctionPackageDescriptorInput(TypedDict, closed=True):
    vnf_pkg_id: "capo_tnb.types.vnf_pkg_id.VnfPkgId"
    """<p>ID of the function package.</p>"""
    accept: "capo_tnb.types.descriptor_content_type.DescriptorContentType"
    """<p>Indicates which content types, expressed as MIME types, the client is able to understand.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSolFunctionPackageDescriptorInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSolFunctionPackageDescriptorInput:
    out: GetSolFunctionPackageDescriptorInput = {}  # type: ignore[typeddict-item]
    if data.get("vnfPkgId") is not None:
        out["vnf_pkg_id"] = data["vnfPkgId"]
    else:
        out["vnf_pkg_id"] = ""
    return out
