"""Generated from Smithy shape ``com.amazonaws.opensearch#VPCDerivedInfoStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.option_status
    import capo_opensearch.types.vpc_derived_info


class VPCDerivedInfoStatus(TypedDict, closed=True):
    options: "capo_opensearch.types.vpc_derived_info.VPCDerivedInfo"
    """<p>The VPC options for the specified domain.</p>"""
    status: "capo_opensearch.types.option_status.OptionStatus"
    """<p>The status of the VPC options for the specified domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VPCDerivedInfoStatus:
    out: VPCDerivedInfoStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.vpc_derived_info

        out["options"] = capo_opensearch.types.vpc_derived_info._deserialize_json(
            data["Options"]
        )
    else:
        raise DeserializationError("VPCDerivedInfoStatus.options required")
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    else:
        raise DeserializationError("VPCDerivedInfoStatus.status required")
    return out
