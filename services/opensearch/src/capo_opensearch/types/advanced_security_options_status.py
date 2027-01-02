"""Generated from Smithy shape ``com.amazonaws.opensearch#AdvancedSecurityOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.advanced_security_options
    import capo_opensearch.types.option_status


class AdvancedSecurityOptionsStatus(TypedDict, closed=True):
    options: "capo_opensearch.types.advanced_security_options.AdvancedSecurityOptions"
    """<p>Container for fine-grained access control settings.</p>"""
    status: "capo_opensearch.types.option_status.OptionStatus"
    """<p>Status of the fine-grained access control settings for a domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdvancedSecurityOptionsStatus:
    out: AdvancedSecurityOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.advanced_security_options

        out["options"] = (
            capo_opensearch.types.advanced_security_options._deserialize_json(
                data["Options"]
            )
        )
    else:
        raise DeserializationError("AdvancedSecurityOptionsStatus.options required")
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    else:
        raise DeserializationError("AdvancedSecurityOptionsStatus.status required")
    return out
