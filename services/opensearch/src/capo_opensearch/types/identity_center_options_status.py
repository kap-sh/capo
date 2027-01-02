"""Generated from Smithy shape ``com.amazonaws.opensearch#IdentityCenterOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.identity_center_options
    import capo_opensearch.types.option_status


class IdentityCenterOptionsStatus(TypedDict, closed=True):
    options: "capo_opensearch.types.identity_center_options.IdentityCenterOptions"
    """<p>Configuration settings for IAM Identity Center integration.</p>"""
    status: "capo_opensearch.types.option_status.OptionStatus"
    """<p>The status of IAM Identity Center configuration settings for a domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdentityCenterOptionsStatus:
    out: IdentityCenterOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.identity_center_options

        out["options"] = (
            capo_opensearch.types.identity_center_options._deserialize_json(
                data["Options"]
            )
        )
    else:
        raise DeserializationError("IdentityCenterOptionsStatus.options required")
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    else:
        raise DeserializationError("IdentityCenterOptionsStatus.status required")
    return out
