"""Generated from Smithy shape ``com.amazonaws.s3#PutBucketNotificationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.account_id
    import capo_s3.types.bucket_name
    import capo_s3.types.notification_configuration
    import capo_s3.types.skip_validation


class PutBucketNotificationConfigurationRequest(TypedDict, closed=True):
    bucket: "capo_s3.types.bucket_name.BucketName"
    """<p>The name of the bucket.</p>"""
    notification_configuration: (
        "capo_s3.types.notification_configuration.NotificationConfiguration"
    )
    expected_bucket_owner: NotRequired["capo_s3.types.account_id.AccountId"]
    """<p>The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code <code>403 Forbidden</code> (access denied).</p>"""
    skip_destination_validation: NotRequired[
        "capo_s3.types.skip_validation.SkipValidation"
    ]
    """<p>Skips validation of Amazon SQS, Amazon SNS, and Lambda destinations. True or false value.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: PutBucketNotificationConfigurationRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.notification_configuration

    capo_s3.types.notification_configuration._serialize_xml(
        value["notification_configuration"], el, "NotificationConfiguration"
    )
