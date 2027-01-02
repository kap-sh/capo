"""Generated from Smithy shape ``com.amazonaws.glue#GetSecurityConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class GetSecurityConfigurationRequest(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>The name of the security configuration to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetSecurityConfigurationRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
