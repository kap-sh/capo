"""Generated from Smithy shape ``com.amazonaws.s3control#Exclude``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.buckets
    import capo_s3_control.types.regions


class Exclude(TypedDict, closed=True):
    buckets: NotRequired["capo_s3_control.types.buckets.Buckets"]
    """<p>A container for the S3 Storage Lens bucket excludes.</p>"""
    regions: NotRequired["capo_s3_control.types.regions.Regions"]
    """<p>A container for the S3 Storage Lens Region excludes.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: Exclude, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "buckets" in value:
        import capo_s3_control.types.buckets

        capo_s3_control.types.buckets._serialize_xml(value["buckets"], el, "Buckets")
    if "regions" in value:
        import capo_s3_control.types.regions

        capo_s3_control.types.regions._serialize_xml(value["regions"], el, "Regions")


def _deserialize_xml(el: Element) -> Exclude:
    out: Exclude = {}  # type: ignore[typeddict-item]
    child_buckets = el.find("Buckets")
    if child_buckets is not None:
        import capo_s3_control.types.buckets

        out["buckets"] = capo_s3_control.types.buckets._deserialize_xml(child_buckets)
    child_regions = el.find("Regions")
    if child_regions is not None:
        import capo_s3_control.types.regions

        out["regions"] = capo_s3_control.types.regions._deserialize_xml(child_regions)
    return out
