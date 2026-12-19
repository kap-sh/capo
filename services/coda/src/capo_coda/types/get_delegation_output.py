"""Generated from Smithy shape ``com.amazonaws.coda#GetDelegationOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.delegation_capability_list
    import capo_coda.types.delegation_detail


class GetDelegationOutput(TypedDict, closed=True):
    delegation: "capo_coda.types.delegation_detail.DelegationDetail"
    """<p>The delegation.</p>"""
    capabilities: NotRequired[
        "capo_coda.types.delegation_capability_list.DelegationCapabilityList"
    ]
    """<p>The permissions that each capability of the delegation provisions.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetDelegationOutput) -> dict:
    out: dict = {}
    import capo_coda.types.delegation_detail

    out["Delegation"] = capo_coda.types.delegation_detail.serialize_aws_json_1_0(
        value["delegation"]
    )
    if "capabilities" in value:
        import capo_coda.types.delegation_capability_list

        out["Capabilities"] = (
            capo_coda.types.delegation_capability_list.serialize_aws_json_1_0(
                value["capabilities"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetDelegationOutput:
    out: GetDelegationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Delegation") is not None:
        import capo_coda.types.delegation_detail

        out["delegation"] = capo_coda.types.delegation_detail.deserialize_aws_json_1_0(
            data["Delegation"]
        )
    else:
        raise DeserializationError("GetDelegationOutput.delegation required")
    if data.get("Capabilities") is not None:
        import capo_coda.types.delegation_capability_list

        out["capabilities"] = (
            capo_coda.types.delegation_capability_list.deserialize_aws_json_1_0(
                data["Capabilities"]
            )
        )
    return out


def redact_sensitive(value: GetDelegationOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "delegation" in value:
        import capo_coda.types.delegation_detail

        out["delegation"] = capo_coda.types.delegation_detail.redact_sensitive(
            value["delegation"]
        )
    if "capabilities" in value:
        import capo_coda.types.delegation_capability_list

        out["capabilities"] = (
            capo_coda.types.delegation_capability_list.redact_sensitive(
                value["capabilities"]
            )
        )
    return out
