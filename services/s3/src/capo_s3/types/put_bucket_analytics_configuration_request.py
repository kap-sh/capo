"""Generated from Smithy shape ``com.amazonaws.s3#PutBucketAnalyticsConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.account_id
    import capo_s3.types.analytics_configuration
    import capo_s3.types.analytics_id
    import capo_s3.types.bucket_name


class PutBucketAnalyticsConfigurationRequest(TypedDict, closed=True):
    bucket: "capo_s3.types.bucket_name.BucketName"
    """<p>The name of the bucket to which an analytics configuration is stored.</p>"""
    id: "capo_s3.types.analytics_id.AnalyticsId"
    """<p>The ID that identifies the analytics configuration.</p>"""
    analytics_configuration: (
        "capo_s3.types.analytics_configuration.AnalyticsConfiguration"
    )
    """<p>The configuration and any analyses for the analytics filter.</p>"""
    expected_bucket_owner: NotRequired["capo_s3.types.account_id.AccountId"]
    """<p>The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code <code>403 Forbidden</code> (access denied).</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: PutBucketAnalyticsConfigurationRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.analytics_configuration

    capo_s3.types.analytics_configuration._serialize_xml(
        value["analytics_configuration"], el, "AnalyticsConfiguration"
    )
