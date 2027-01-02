"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsOpenSearchServiceDomainMasterUserOptionsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsOpenSearchServiceDomainMasterUserOptionsDetails(TypedDict, closed=True):
    master_user_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Amazon Resource Name (ARN) for the master user. </p>"""
    master_user_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The username for the master user. </p>"""
    master_user_password: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The password for the master user. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsOpenSearchServiceDomainMasterUserOptionsDetails) -> dict:
    out: dict = {}
    if "master_user_arn" in value:
        out["MasterUserArn"] = value["master_user_arn"]
    if "master_user_name" in value:
        out["MasterUserName"] = value["master_user_name"]
    if "master_user_password" in value:
        out["MasterUserPassword"] = value["master_user_password"]
    return out


def _deserialize_json(data: dict) -> AwsOpenSearchServiceDomainMasterUserOptionsDetails:
    out: AwsOpenSearchServiceDomainMasterUserOptionsDetails = {}  # type: ignore[typeddict-item]
    if data.get("MasterUserArn") is not None:
        out["master_user_arn"] = data["MasterUserArn"]
    if data.get("MasterUserName") is not None:
        out["master_user_name"] = data["MasterUserName"]
    if data.get("MasterUserPassword") is not None:
        out["master_user_password"] = data["MasterUserPassword"]
    return out
