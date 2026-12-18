"""Generated from Smithy shape ``com.amazonaws.iot#DisassociateSbomFromPackageVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.client_token
    import capo_iot.types.package_name
    import capo_iot.types.version_name


class DisassociateSbomFromPackageVersionRequest(TypedDict, closed=True):
    package_name: "capo_iot.types.package_name.PackageName"
    """<p>The name of the new software package.</p>"""
    version_name: "capo_iot.types.version_name.VersionName"
    """<p>The name of the new package version.</p>"""
    client_token: NotRequired["capo_iot.types.client_token.ClientToken"]
    """<p>A unique case-sensitive identifier that you can provide to ensure the idempotency of the request. Don't reuse this client token if a new idempotent request is required.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateSbomFromPackageVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateSbomFromPackageVersionRequest:
    out: DisassociateSbomFromPackageVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("packageName") is not None:
        out["package_name"] = data["packageName"]
    else:
        out["package_name"] = ""
    if data.get("versionName") is not None:
        out["version_name"] = data["versionName"]
    else:
        out["version_name"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
