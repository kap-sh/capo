"""Generated from Smithy shape ``com.amazonaws.s3control#CreateBucketConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.bucket_location_constraint


class CreateBucketConfiguration(TypedDict, closed=True):
    location_constraint: NotRequired[
        "capo_s3_control.types.bucket_location_constraint.BucketLocationConstraint"
    ]
    """<p>Specifies the Region where the bucket will be created. If you are creating a bucket on the US East (N. Virginia) Region (us-east-1), you do not need to specify the location. </p> <note> <p>This is not supported by Amazon S3 on Outposts buckets.</p> </note>"""


# --- restXml ser/de ---
def _serialize_xml(value: CreateBucketConfiguration, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "location_constraint" in value:
        import capo_s3_control.types.bucket_location_constraint

        capo_s3_control.types.bucket_location_constraint._serialize_xml(
            value["location_constraint"], el, "LocationConstraint"
        )
