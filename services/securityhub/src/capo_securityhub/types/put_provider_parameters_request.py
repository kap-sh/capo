"""Generated from Smithy shape ``com.amazonaws.securityhub#PutProviderParametersRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.client_token
    import capo_securityhub.types.customer_account_id
    import capo_securityhub.types.failed_reason
    import capo_securityhub.types.message_id
    import capo_securityhub.types.provider_parameter_list
    import capo_securityhub.types.provisioning_status


class PutProviderParametersRequest(TypedDict, closed=True):
    message_id: "capo_securityhub.types.message_id.MessageId"
    """<p>The identifier of the provisioning request that Security Hub sent to the provider. Use the value from the provisioning request.</p>"""
    customer_account_id: NotRequired[
        "capo_securityhub.types.customer_account_id.CustomerAccountId"
    ]
    """<p>The Amazon Web Services account ID of the customer that the provisioning request is for. The value must match the account in the provisioning request.</p>"""
    provisioning_status: NotRequired[
        "capo_securityhub.types.provisioning_status.ProvisioningStatus"
    ]
    """<p>The status of the provisioning.</p> <p>Send <code>ACKNOWLEDGED</code> first, then <code>IN_PROGRESS</code> zero or more times, and then <code>COMPLETED</code> or <code>FAILED</code>. <code>COMPLETED</code> and <code>FAILED</code> are final, and you can't change one to the other. If you send any other status that doesn't follow the current status, Security Hub ignores the request and returns a successful response.</p>"""
    failed_reason: NotRequired["capo_securityhub.types.failed_reason.FailedReason"]
    """<p>The reason that the provisioning failed. Specify this parameter only if <code>ProvisioningStatus</code> is <code>FAILED</code>. Your customer can see this value. The value can be up to 1,024 characters. It can't contain control characters, for example, tabs or line breaks.</p>"""
    provider_parameters: NotRequired[
        "capo_securityhub.types.provider_parameter_list.ProviderParameterList"
    ]
    """<p>The values of the provider parameters that the capability template declares, as key-value pairs. You can specify up to 100 parameters. Security Hub doesn't store a key that the template doesn't declare. If you specify such a key, the response includes <code>Error</code>, which names the key.</p>"""
    client_token: NotRequired["capo_securityhub.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutProviderParametersRequest) -> dict:
    out: dict = {}
    if "customer_account_id" in value:
        out["CustomerAccountId"] = value["customer_account_id"]
    if "provisioning_status" in value:
        import capo_securityhub.types.provisioning_status

        out["ProvisioningStatus"] = (
            capo_securityhub.types.provisioning_status.serialize_json(
                value["provisioning_status"]
            )
        )
    if "failed_reason" in value:
        out["FailedReason"] = value["failed_reason"]
    if "provider_parameters" in value:
        import capo_securityhub.types.provider_parameter_list

        out["ProviderParameters"] = (
            capo_securityhub.types.provider_parameter_list.serialize_json(
                value["provider_parameters"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> PutProviderParametersRequest:
    out: PutProviderParametersRequest = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    else:
        out["message_id"] = ""
    if data.get("CustomerAccountId") is not None:
        out["customer_account_id"] = data["CustomerAccountId"]
    if data.get("ProvisioningStatus") is not None:
        import capo_securityhub.types.provisioning_status

        out["provisioning_status"] = (
            capo_securityhub.types.provisioning_status.deserialize_json(
                data["ProvisioningStatus"]
            )
        )
    if data.get("FailedReason") is not None:
        out["failed_reason"] = data["FailedReason"]
    if data.get("ProviderParameters") is not None:
        import capo_securityhub.types.provider_parameter_list

        out["provider_parameters"] = (
            capo_securityhub.types.provider_parameter_list.deserialize_json(
                data["ProviderParameters"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out


def redact_sensitive(value: PutProviderParametersRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "provider_parameters" in value:
        import capo_securityhub.types.provider_parameter_list

        out["provider_parameters"] = (
            capo_securityhub.types.provider_parameter_list.redact_sensitive(
                value["provider_parameters"]
            )
        )
    return out
