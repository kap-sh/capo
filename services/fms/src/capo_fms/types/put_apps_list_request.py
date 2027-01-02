"""Generated from Smithy shape ``com.amazonaws.fms#PutAppsListRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.apps_list_data
    import capo_fms.types.tag_list


class PutAppsListRequest(TypedDict, closed=True):
    apps_list: "capo_fms.types.apps_list_data.AppsListData"
    """<p>The details of the Firewall Manager applications list to be created.</p>"""
    tag_list: NotRequired["capo_fms.types.tag_list.TagList"]
    """<p>The tags associated with the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutAppsListRequest) -> dict:
    out: dict = {}
    import capo_fms.types.apps_list_data

    out["AppsList"] = capo_fms.types.apps_list_data._serialize_aws_json_1_1(
        value["apps_list"]
    )
    if "tag_list" in value:
        import capo_fms.types.tag_list

        out["TagList"] = capo_fms.types.tag_list._serialize_aws_json_1_1(
            value["tag_list"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutAppsListRequest) -> dict:
    out: dict = {}
    import capo_fms.types.apps_list_data

    out["AppsList"] = capo_fms.types.apps_list_data._serialize_cbor(value["apps_list"])
    if "tag_list" in value:
        import capo_fms.types.tag_list

        out["TagList"] = capo_fms.types.tag_list._serialize_cbor(value["tag_list"])
    return out
