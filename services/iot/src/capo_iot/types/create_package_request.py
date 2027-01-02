"""Generated from Smithy shape ``com.amazonaws.iot#CreatePackageRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.client_token
    import capo_iot.types.package_name
    import capo_iot.types.resource_description
    import capo_iot.types.tag_map


class CreatePackageRequest(TypedDict, closed=True):
    package_name: "capo_iot.types.package_name.PackageName"
    """<p>The name of the new software package.</p>"""
    description: NotRequired["capo_iot.types.resource_description.ResourceDescription"]
    """<p>A summary of the package being created. This can be used to outline the package's contents or purpose.</p>"""
    tags: NotRequired["capo_iot.types.tag_map.TagMap"]
    """<p>Metadata that can be used to manage the package.</p>"""
    client_token: NotRequired["capo_iot.types.client_token.ClientToken"]
    """<p>A unique case-sensitive identifier that you can provide to ensure the idempotency of the request. Don't reuse this client token if a new idempotent request is required.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePackageRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "tags" in value:
        import capo_iot.types.tag_map

        out["tags"] = capo_iot.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreatePackageRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
