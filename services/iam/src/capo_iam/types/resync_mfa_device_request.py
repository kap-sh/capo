"""Generated from Smithy shape ``com.amazonaws.iam#ResyncMFADeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.authentication_code_type
    import capo_iam.types.existing_user_name_type
    import capo_iam.types.serial_number_type


class ResyncMFADeviceRequest(TypedDict, closed=True):
    user_name: "capo_iam.types.existing_user_name_type.existingUserNameType"
    """<p>The name of the user whose MFA device you want to resynchronize.</p> <p>This parameter allows (through its <a href="http://wikipedia.org/wiki/regex">regex pattern</a>) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: _+=,.@-</p>"""
    serial_number: "capo_iam.types.serial_number_type.serialNumberType"
    """<p>Serial number that uniquely identifies the MFA device.</p> <p>This parameter allows (through its <a href="http://wikipedia.org/wiki/regex">regex pattern</a>) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: _+=,.@-</p>"""
    authentication_code1: (
        "capo_iam.types.authentication_code_type.authenticationCodeType"
    )
    """<p>An authentication code emitted by the device.</p> <p>The format for this parameter is a sequence of six digits.</p>"""
    authentication_code2: (
        "capo_iam.types.authentication_code_type.authenticationCodeType"
    )
    """<p>A subsequent authentication code emitted by the device.</p> <p>The format for this parameter is a sequence of six digits.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResyncMFADeviceRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}UserName", str(value["user_name"])))
    pairs.append((f"{key_prefix}SerialNumber", str(value["serial_number"])))
    pairs.append(
        (f"{key_prefix}AuthenticationCode1", str(value["authentication_code1"]))
    )
    pairs.append(
        (f"{key_prefix}AuthenticationCode2", str(value["authentication_code2"]))
    )
