"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DeleteTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configuration_id_list
    import capo_application_discovery_service.types.tag_set


class DeleteTagsRequest(TypedDict, closed=True):
    configuration_ids: "capo_application_discovery_service.types.configuration_id_list.ConfigurationIdList"
    """<p>A list of configuration items with tags that you want to delete.</p>"""
    tags: NotRequired["capo_application_discovery_service.types.tag_set.TagSet"]
    """<p>Tags that you want to delete from one or more configuration items. Specify the tags that you want to delete in a <i>key</i>-<i>value</i> format. For example:</p> <p> <code>{"key": "serverType", "value": "webServer"}</code> </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteTagsRequest) -> dict:
    out: dict = {}
    import capo_application_discovery_service.types.configuration_id_list

    out["configurationIds"] = (
        capo_application_discovery_service.types.configuration_id_list._serialize_aws_json_1_1(
            value["configuration_ids"]
        )
    )
    if "tags" in value:
        import capo_application_discovery_service.types.tag_set

        out["tags"] = (
            capo_application_discovery_service.types.tag_set._serialize_aws_json_1_1(
                value["tags"]
            )
        )
    return out
