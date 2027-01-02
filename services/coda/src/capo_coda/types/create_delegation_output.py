"""Generated from Smithy shape ``com.amazonaws.coda#CreateDelegationOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.delegation_detail


class CreateDelegationOutput(TypedDict, closed=True):
    delegation: "capo_coda.types.delegation_detail.DelegationDetail"
    """<p>The created delegation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateDelegationOutput:
    out: CreateDelegationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Delegation") is not None:
        import capo_coda.types.delegation_detail

        out["delegation"] = capo_coda.types.delegation_detail._deserialize_aws_json_1_0(
            data["Delegation"]
        )
    else:
        raise DeserializationError("CreateDelegationOutput.delegation required")
    return out


def _redact_sensitive(value: CreateDelegationOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "delegation" in value:
        import capo_coda.types.delegation_detail

        out["delegation"] = capo_coda.types.delegation_detail._redact_sensitive(
            value["delegation"]
        )
    return out
