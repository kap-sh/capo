"""Generated from Smithy shape ``com.amazonaws.coda#CancelDelegationOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.delegation_detail


class CancelDelegationOutput(TypedDict, closed=True):
    delegation: "capo_coda.types.delegation_detail.DelegationDetail"
    """<p>The updated delegation.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CancelDelegationOutput) -> dict:
    out: dict = {}
    import capo_coda.types.delegation_detail

    out["Delegation"] = capo_coda.types.delegation_detail.serialize_aws_json_1_0(
        value["delegation"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> CancelDelegationOutput:
    out: CancelDelegationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Delegation") is not None:
        import capo_coda.types.delegation_detail

        out["delegation"] = capo_coda.types.delegation_detail.deserialize_aws_json_1_0(
            data["Delegation"]
        )
    else:
        raise DeserializationError("CancelDelegationOutput.delegation required")
    return out


def redact_sensitive(value: CancelDelegationOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "delegation" in value:
        import capo_coda.types.delegation_detail

        out["delegation"] = capo_coda.types.delegation_detail.redact_sensitive(
            value["delegation"]
        )
    return out
