"""Generated from Smithy shape ``com.amazonaws.kendra#DataSourceGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.data_source_id
    import capo_kendra.types.principal_name


class DataSourceGroup(TypedDict, closed=True):
    group_id: "capo_kendra.types.principal_name.PrincipalName"
    """<p>The identifier of the group you want to add to your list of groups. This is for filtering search results based on the groups' access to documents.</p>"""
    data_source_id: "capo_kendra.types.data_source_id.DataSourceId"
    """<p>The identifier of the data source group you want to add to your list of data source groups. This is for filtering search results based on the groups' access to documents in that data source.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataSourceGroup) -> dict:
    out: dict = {}
    out["GroupId"] = value["group_id"]
    out["DataSourceId"] = value["data_source_id"]
    return out
