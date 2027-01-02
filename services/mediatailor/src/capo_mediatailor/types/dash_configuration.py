"""Generated from Smithy shape ``com.amazonaws.mediatailor#DashConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.origin_manifest_type


class DashConfiguration(TypedDict, closed=True):
    manifest_endpoint_prefix: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The URL that MediaTailor generates to initiate a playback session. The session uses server-side reporting.</p>"""
    dual_stack_manifest_endpoint_prefix: NotRequired[
        "capo_mediatailor.types.__string.__string"
    ]
    """<p>The dual-stack (IPv4 and IPv6) URL that MediaTailor generates to initiate a playback session. The session uses server-side reporting.</p>"""
    mpd_location: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The setting that controls whether MediaTailor includes the Location tag in DASH manifests. MediaTailor populates the Location tag with the URL for manifest update requests, to be used by players that don't support sticky redirects. Disable this if you have CDN routing rules set up for accessing MediaTailor manifests, and you are either using client-side reporting or your players support sticky HTTP redirects. Valid values are <code>DISABLED</code> and <code>EMT_DEFAULT</code>. The <code>EMT_DEFAULT</code> setting enables the inclusion of the tag and is the default value.</p>"""
    origin_manifest_type: NotRequired[
        "capo_mediatailor.types.origin_manifest_type.OriginManifestType"
    ]
    """<p>The setting that controls whether MediaTailor handles manifests from the origin server as multi-period manifests or single-period manifests. If your origin server produces single-period manifests, set this to <code>SINGLE_PERIOD</code>. The default setting is <code>MULTI_PERIOD</code>. For multi-period manifests, omit this setting or set it to <code>MULTI_PERIOD</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DashConfiguration:
    out: DashConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ManifestEndpointPrefix") is not None:
        out["manifest_endpoint_prefix"] = data["ManifestEndpointPrefix"]
    if data.get("DualStackManifestEndpointPrefix") is not None:
        out["dual_stack_manifest_endpoint_prefix"] = data[
            "DualStackManifestEndpointPrefix"
        ]
    if data.get("MpdLocation") is not None:
        out["mpd_location"] = data["MpdLocation"]
    if data.get("OriginManifestType") is not None:
        import capo_mediatailor.types.origin_manifest_type

        out["origin_manifest_type"] = (
            capo_mediatailor.types.origin_manifest_type._deserialize_json(
                data["OriginManifestType"]
            )
        )
    return out
