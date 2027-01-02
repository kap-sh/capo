"""Generated from Smithy shape ``com.amazonaws.iam#GetMFADeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.certification_map_type
    import capo_iam.types.date_type
    import capo_iam.types.serial_number_type
    import capo_iam.types.user_name_type


class GetMFADeviceResponse(TypedDict, closed=True):
    user_name: NotRequired["capo_iam.types.user_name_type.userNameType"]
    """<p>The friendly name identifying the user.</p>"""
    serial_number: "capo_iam.types.serial_number_type.serialNumberType"
    """<p>Serial number that uniquely identifies the MFA device. For this API, we only accept FIDO security key <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html">ARNs</a>.</p>"""
    enable_date: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The date that a specified user's MFA device was first enabled.</p>"""
    certifications: NotRequired[
        "capo_iam.types.certification_map_type.CertificationMapType"
    ]
    """<p>The certifications of a specified user's MFA device. We currently provide FIPS-140-2, FIPS-140-3, and FIDO certification levels obtained from <a href="https://fidoalliance.org/metadata/"> FIDO Alliance Metadata Service (MDS)</a>.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetMFADeviceResponse:
    out: GetMFADeviceResponse = {}  # type: ignore[typeddict-item]
    child_user_name = el.find("UserName")
    if child_user_name is not None:
        out["user_name"] = str(child_user_name.text or "")
    child_serial_number = el.find("SerialNumber")
    if child_serial_number is not None:
        out["serial_number"] = str(child_serial_number.text or "")
    else:
        out["serial_number"] = ""
    child_enable_date = el.find("EnableDate")
    if child_enable_date is not None:
        import capo_iam.types.date_type

        out["enable_date"] = capo_iam.types.date_type._deserialize_query(
            child_enable_date
        )
    child_certifications = el.find("Certifications")
    if child_certifications is not None:
        import capo_iam.types.certification_map_type

        out["certifications"] = (
            capo_iam.types.certification_map_type._deserialize_query(
                child_certifications
            )
        )
    return out
