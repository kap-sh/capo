"""Generated from Smithy shape ``com.amazonaws.s3control#S3GeneratedManifestDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.generated_manifest_format
    import capo_s3_control.types.job_manifest_location


class S3GeneratedManifestDescriptor(TypedDict, closed=True):
    format: NotRequired[
        "capo_s3_control.types.generated_manifest_format.GeneratedManifestFormat"
    ]
    """<p>The format of the generated manifest.</p>"""
    location: NotRequired[
        "capo_s3_control.types.job_manifest_location.JobManifestLocation"
    ]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> S3GeneratedManifestDescriptor:
    out: S3GeneratedManifestDescriptor = {}  # type: ignore[typeddict-item]
    child_format = el.find("Format")
    if child_format is not None:
        import capo_s3_control.types.generated_manifest_format

        out["format"] = (
            capo_s3_control.types.generated_manifest_format._deserialize_xml(
                child_format
            )
        )
    child_location = el.find("Location")
    if child_location is not None:
        import capo_s3_control.types.job_manifest_location

        out["location"] = capo_s3_control.types.job_manifest_location._deserialize_xml(
            child_location
        )
    return out
