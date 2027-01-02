"""Generated from Smithy shape ``com.amazonaws.ec2#ImageWatermarkFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.string


class ImageWatermarkFilterRequest(TypedDict, closed=True):
    watermark_key: NotRequired["capo_ec2.types.string.String"]
    """<p>The <code>accountId:name</code> of the watermark. Supports wildcards (<code>*</code>, <code>?</code>).</p>"""
    source_image_region: NotRequired["capo_ec2.types.string.String"]
    """<p>The Region where the watermark was originally created. Supports wildcards (<code>*</code>, <code>?</code>).</p>"""
    maximum_days_since_source_image_created: NotRequired[
        "capo_ec2.types.integer.Integer"
    ]
    """<p>The maximum number of days that have elapsed since the source image was created.</p> <p>Constraints: Minimum value of 0. Maximum value of 2147483647.</p>"""
    maximum_days_since_watermark_created: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The maximum number of days that have elapsed since the watermark was attached to the image.</p> <p>Constraints: Minimum value of 0. Maximum value of 2147483647.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImageWatermarkFilterRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "watermark_key" in value:
        pairs.append((f"{key_prefix}WatermarkKey", str(value["watermark_key"])))
    if "source_image_region" in value:
        pairs.append(
            (f"{key_prefix}SourceImageRegion", str(value["source_image_region"]))
        )
    if "maximum_days_since_source_image_created" in value:
        pairs.append(
            (
                f"{key_prefix}MaximumDaysSinceSourceImageCreated",
                str(value["maximum_days_since_source_image_created"]),
            )
        )
    if "maximum_days_since_watermark_created" in value:
        pairs.append(
            (
                f"{key_prefix}MaximumDaysSinceWatermarkCreated",
                str(value["maximum_days_since_watermark_created"]),
            )
        )
