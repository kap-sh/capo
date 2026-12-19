"""Generated from Smithy shape ``com.amazonaws.coda#AcceptDelegationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.client_token
    import capo_coda.types.delegation_acknowledgment_list
    import capo_coda.types.delegation_arn
    import capo_coda.types.delegation_capability_parameter_list


class AcceptDelegationInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    delegation_arn: "capo_coda.types.delegation_arn.DelegationArn"
    """<p>The ARN of the delegation to accept.</p>"""
    acknowledgments: (
        "capo_coda.types.delegation_acknowledgment_list.DelegationAcknowledgmentList"
    )
    """<p>The acknowledgments that you make when accepting the delegation. The list must contain <code>POLICY_AND_SCOPE_REVIEWED</code>; otherwise, the request fails. By providing this value, you confirm that you have reviewed the delegation and the underlying policies, and that you understand the scope of access being granted. You understand that you are responsible for all actions taken by the delegated party using credentials issued under this delegation.</p>"""
    capability_parameters: NotRequired[
        "capo_coda.types.delegation_capability_parameter_list.DelegationCapabilityParameterList"
    ]
    """<p>Per-capability inputs, keyed by capability ARN. You can set only <code>RoleName</code>, which replaces the role name set on CreateDelegation. <code>RoleName</code> is required for a capability that provisions an IAM role and has no role name set, and is not allowed for a capability that provisions no IAM role. If an entry sets <code>Parameters</code> or sets neither member, the request fails.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AcceptDelegationInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["DelegationArn"] = value["delegation_arn"]
    import capo_coda.types.delegation_acknowledgment_list

    out["Acknowledgments"] = (
        capo_coda.types.delegation_acknowledgment_list.serialize_aws_json_1_0(
            value["acknowledgments"]
        )
    )
    if "capability_parameters" in value:
        import capo_coda.types.delegation_capability_parameter_list

        out["CapabilityParameters"] = (
            capo_coda.types.delegation_capability_parameter_list.serialize_aws_json_1_0(
                value["capability_parameters"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> AcceptDelegationInput:
    out: AcceptDelegationInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("DelegationArn") is not None:
        out["delegation_arn"] = data["DelegationArn"]
    else:
        out["delegation_arn"] = ""
    if data.get("Acknowledgments") is not None:
        import capo_coda.types.delegation_acknowledgment_list

        out["acknowledgments"] = (
            capo_coda.types.delegation_acknowledgment_list.deserialize_aws_json_1_0(
                data["Acknowledgments"]
            )
        )
    else:
        out["acknowledgments"] = []
    if data.get("CapabilityParameters") is not None:
        import capo_coda.types.delegation_capability_parameter_list

        out["capability_parameters"] = (
            capo_coda.types.delegation_capability_parameter_list.deserialize_aws_json_1_0(
                data["CapabilityParameters"]
            )
        )
    return out


def redact_sensitive(value: AcceptDelegationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "capability_parameters" in value:
        import capo_coda.types.delegation_capability_parameter_list

        out["capability_parameters"] = (
            capo_coda.types.delegation_capability_parameter_list.redact_sensitive(
                value["capability_parameters"]
            )
        )
    return out
