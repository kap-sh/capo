"""Generated from Smithy shape ``com.amazonaws.emr#DescribeSecurityConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.xml_string


class DescribeSecurityConfigurationInput(TypedDict, closed=True):
    name: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The name of the security configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeSecurityConfigurationInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out
