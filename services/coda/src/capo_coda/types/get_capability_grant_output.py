"""Generated from Smithy shape ``com.amazonaws.coda#GetCapabilityGrantOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.capability_grant_detail


class GetCapabilityGrantOutput(TypedDict, closed=True):
    capability_grant: "capo_coda.types.capability_grant_detail.CapabilityGrantDetail"
    """<p>The capability grant.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetCapabilityGrantOutput:
    out: GetCapabilityGrantOutput = {}  # type: ignore[typeddict-item]
    if data.get("CapabilityGrant") is not None:
        import capo_coda.types.capability_grant_detail

        out["capability_grant"] = (
            capo_coda.types.capability_grant_detail._deserialize_aws_json_1_0(
                data["CapabilityGrant"]
            )
        )
    else:
        raise DeserializationError("GetCapabilityGrantOutput.capability_grant required")
    return out


def _redact_sensitive(value: GetCapabilityGrantOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "capability_grant" in value:
        import capo_coda.types.capability_grant_detail

        out["capability_grant"] = (
            capo_coda.types.capability_grant_detail._redact_sensitive(
                value["capability_grant"]
            )
        )
    return out
