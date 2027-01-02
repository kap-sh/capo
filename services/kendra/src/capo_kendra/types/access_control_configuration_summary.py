"""Generated from Smithy shape ``com.amazonaws.kendra#AccessControlConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.access_control_configuration_id


class AccessControlConfigurationSummary(TypedDict, closed=True):
    id: "capo_kendra.types.access_control_configuration_id.AccessControlConfigurationId"
    """<p>The identifier of the access control configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AccessControlConfigurationSummary:
    out: AccessControlConfigurationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    return out
