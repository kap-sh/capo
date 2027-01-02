"""Generated from Smithy shape ``com.amazonaws.applicationinsights#UpdateComponentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.custom_component_name
    import capo_application_insights.types.resource_group_name
    import capo_application_insights.types.resource_list


class UpdateComponentRequest(TypedDict, closed=True):
    resource_group_name: (
        "capo_application_insights.types.resource_group_name.ResourceGroupName"
    )
    """<p>The name of the resource group.</p>"""
    component_name: (
        "capo_application_insights.types.custom_component_name.CustomComponentName"
    )
    """<p>The name of the component.</p>"""
    new_component_name: NotRequired[
        "capo_application_insights.types.custom_component_name.CustomComponentName"
    ]
    """<p>The new name of the component.</p>"""
    resource_list: NotRequired[
        "capo_application_insights.types.resource_list.ResourceList"
    ]
    """<p>The list of resource ARNs that belong to the component.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateComponentRequest) -> dict:
    out: dict = {}
    out["ResourceGroupName"] = value["resource_group_name"]
    out["ComponentName"] = value["component_name"]
    if "new_component_name" in value:
        out["NewComponentName"] = value["new_component_name"]
    if "resource_list" in value:
        import capo_application_insights.types.resource_list

        out["ResourceList"] = (
            capo_application_insights.types.resource_list._serialize_aws_json_1_1(
                value["resource_list"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateComponentRequest) -> dict:
    out: dict = {}
    out["ResourceGroupName"] = value["resource_group_name"]
    out["ComponentName"] = value["component_name"]
    if "new_component_name" in value:
        out["NewComponentName"] = value["new_component_name"]
    if "resource_list" in value:
        import capo_application_insights.types.resource_list

        out["ResourceList"] = (
            capo_application_insights.types.resource_list._serialize_cbor(
                value["resource_list"]
            )
        )
    return out
