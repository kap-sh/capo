"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetDataAccessorResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.action_configuration_list
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.data_accessor_arn
    import capo_qbusiness.types.data_accessor_authentication_detail
    import capo_qbusiness.types.data_accessor_id
    import capo_qbusiness.types.data_accessor_name
    import capo_qbusiness.types.idc_application_arn
    import capo_qbusiness.types.principal_role_arn
    import capo_qbusiness.types.timestamp


class GetDataAccessorResponse(TypedDict, closed=True):
    display_name: NotRequired[
        "capo_qbusiness.types.data_accessor_name.DataAccessorName"
    ]
    """<p>The friendly name of the data accessor.</p>"""
    data_accessor_id: NotRequired[
        "capo_qbusiness.types.data_accessor_id.DataAccessorId"
    ]
    """<p>The unique identifier of the data accessor.</p>"""
    data_accessor_arn: NotRequired[
        "capo_qbusiness.types.data_accessor_arn.DataAccessorArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the data accessor.</p>"""
    application_id: NotRequired["capo_qbusiness.types.application_id.ApplicationId"]
    """<p>The unique identifier of the Amazon Q Business application associated with this data accessor.</p>"""
    idc_application_arn: NotRequired[
        "capo_qbusiness.types.idc_application_arn.IdcApplicationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM Identity Center application associated with this data accessor.</p>"""
    principal: NotRequired["capo_qbusiness.types.principal_role_arn.PrincipalRoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role for the ISV associated with this data accessor.</p>"""
    action_configurations: NotRequired[
        "capo_qbusiness.types.action_configuration_list.ActionConfigurationList"
    ]
    """<p>The list of action configurations specifying the allowed actions and any associated filters.</p>"""
    authentication_detail: NotRequired[
        "capo_qbusiness.types.data_accessor_authentication_detail.DataAccessorAuthenticationDetail"
    ]
    """<p>The authentication configuration details for the data accessor. This specifies how the ISV authenticates when accessing data through this data accessor.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp when the data accessor was created.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp when the data accessor was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataAccessorResponse:
    out: GetDataAccessorResponse = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("dataAccessorId") is not None:
        out["data_accessor_id"] = data["dataAccessorId"]
    if data.get("dataAccessorArn") is not None:
        out["data_accessor_arn"] = data["dataAccessorArn"]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    if data.get("idcApplicationArn") is not None:
        out["idc_application_arn"] = data["idcApplicationArn"]
    if data.get("principal") is not None:
        out["principal"] = data["principal"]
    if data.get("actionConfigurations") is not None:
        import capo_qbusiness.types.action_configuration_list

        out["action_configurations"] = (
            capo_qbusiness.types.action_configuration_list._deserialize_json(
                data["actionConfigurations"]
            )
        )
    if data.get("authenticationDetail") is not None:
        import capo_qbusiness.types.data_accessor_authentication_detail

        out["authentication_detail"] = (
            capo_qbusiness.types.data_accessor_authentication_detail._deserialize_json(
                data["authenticationDetail"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out


def _redact_sensitive(value: GetDataAccessorResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    return out
