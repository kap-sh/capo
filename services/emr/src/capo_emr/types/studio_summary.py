"""Generated from Smithy shape ``com.amazonaws.emr#StudioSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.auth_mode
    import capo_emr.types.date
    import capo_emr.types.xml_string_max_len256


class StudioSummary(TypedDict, closed=True):
    studio_id: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The ID of the Amazon EMR Studio.</p>"""
    name: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The name of the Amazon EMR Studio.</p>"""
    vpc_id: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The ID of the Virtual Private Cloud (Amazon VPC) associated with the Amazon EMR Studio.</p>"""
    description: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The detailed description of the Amazon EMR Studio.</p>"""
    url: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The unique access URL of the Amazon EMR Studio.</p>"""
    auth_mode: NotRequired["capo_emr.types.auth_mode.AuthMode"]
    """<p>Specifies whether the Studio authenticates users using IAM or IAM Identity Center.</p>"""
    creation_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The time when the Amazon EMR Studio was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StudioSummary:
    out: StudioSummary = {}  # type: ignore[typeddict-item]
    if data.get("StudioId") is not None:
        out["studio_id"] = data["StudioId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("AuthMode") is not None:
        import capo_emr.types.auth_mode

        out["auth_mode"] = capo_emr.types.auth_mode._deserialize_aws_json_1_1(
            data["AuthMode"]
        )
    if data.get("CreationTime") is not None:
        import capo_emr.types.date

        out["creation_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
