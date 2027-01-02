"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#CreateMssManifestConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.filter_configuration
    import capo_mediapackagev2.types.manifest_name
    import capo_mediapackagev2.types.mss_manifest_layout


class CreateMssManifestConfiguration(TypedDict, closed=True):
    manifest_name: "capo_mediapackagev2.types.manifest_name.ManifestName"
    """<p>A short string that's appended to the endpoint URL to create a unique path to this MSS manifest. The manifest name must be unique within the origin endpoint and can contain letters, numbers, hyphens, and underscores.</p>"""
    manifest_window_seconds: NotRequired["int"]
    """<p>The total duration (in seconds) of the manifest window. This determines how much content is available in the manifest at any given time. The manifest window slides forward as new segments become available, maintaining a consistent duration of content. The minimum value is 30 seconds.</p>"""
    filter_configuration: NotRequired[
        "capo_mediapackagev2.types.filter_configuration.FilterConfiguration"
    ]
    manifest_layout: NotRequired[
        "capo_mediapackagev2.types.mss_manifest_layout.MssManifestLayout"
    ]
    """<p>Determines the layout format of the MSS manifest. This controls how the manifest is structured and presented to client players, affecting compatibility with different MSS-compatible devices and applications.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMssManifestConfiguration) -> dict:
    out: dict = {}
    out["ManifestName"] = value["manifest_name"]
    if "manifest_window_seconds" in value:
        out["ManifestWindowSeconds"] = value["manifest_window_seconds"]
    if "filter_configuration" in value:
        import capo_mediapackagev2.types.filter_configuration

        out["FilterConfiguration"] = (
            capo_mediapackagev2.types.filter_configuration._serialize_json(
                value["filter_configuration"]
            )
        )
    if "manifest_layout" in value:
        import capo_mediapackagev2.types.mss_manifest_layout

        out["ManifestLayout"] = (
            capo_mediapackagev2.types.mss_manifest_layout._serialize_json(
                value["manifest_layout"]
            )
        )
    return out
