"""Generated from Smithy shape ``com.amazonaws.s3control#GetAccessGrantsInstanceForPrefixResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.access_grants_instance_arn
    import capo_s3_control.types.access_grants_instance_id


class GetAccessGrantsInstanceForPrefixResult(TypedDict, closed=True):
    access_grants_instance_arn: NotRequired[
        "capo_s3_control.types.access_grants_instance_arn.AccessGrantsInstanceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the S3 Access Grants instance. </p>"""
    access_grants_instance_id: NotRequired[
        "capo_s3_control.types.access_grants_instance_id.AccessGrantsInstanceId"
    ]
    """<p>The ID of the S3 Access Grants instance. The ID is <code>default</code>. You can have one S3 Access Grants instance per Region per account. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetAccessGrantsInstanceForPrefixResult:
    out: GetAccessGrantsInstanceForPrefixResult = {}  # type: ignore[typeddict-item]
    child_access_grants_instance_arn = el.find("AccessGrantsInstanceArn")
    if child_access_grants_instance_arn is not None:
        out["access_grants_instance_arn"] = str(
            child_access_grants_instance_arn.text or ""
        )
    child_access_grants_instance_id = el.find("AccessGrantsInstanceId")
    if child_access_grants_instance_id is not None:
        out["access_grants_instance_id"] = str(
            child_access_grants_instance_id.text or ""
        )
    return out
