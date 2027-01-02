"""Generated from Smithy shape ``com.amazonaws.appstream#UpdateEntitlementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.app_visibility
    import capo_appstream.types.description
    import capo_appstream.types.entitlement_attribute_list
    import capo_appstream.types.name


class UpdateEntitlementRequest(TypedDict, closed=True):
    name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the entitlement.</p>"""
    stack_name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the stack with which the entitlement is associated.</p>"""
    description: NotRequired["capo_appstream.types.description.Description"]
    """<p>The description of the entitlement.</p>"""
    app_visibility: NotRequired["capo_appstream.types.app_visibility.AppVisibility"]
    """<p>Specifies whether all or only selected apps are entitled.</p>"""
    attributes: NotRequired[
        "capo_appstream.types.entitlement_attribute_list.EntitlementAttributeList"
    ]
    """<p>The attributes of the entitlement.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateEntitlementRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "stack_name" in value:
        out["StackName"] = value["stack_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "app_visibility" in value:
        import capo_appstream.types.app_visibility

        out["AppVisibility"] = (
            capo_appstream.types.app_visibility._serialize_aws_json_1_1(
                value["app_visibility"]
            )
        )
    if "attributes" in value:
        import capo_appstream.types.entitlement_attribute_list

        out["Attributes"] = (
            capo_appstream.types.entitlement_attribute_list._serialize_aws_json_1_1(
                value["attributes"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateEntitlementRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "stack_name" in value:
        out["StackName"] = value["stack_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "app_visibility" in value:
        import capo_appstream.types.app_visibility

        out["AppVisibility"] = capo_appstream.types.app_visibility._serialize_cbor(
            value["app_visibility"]
        )
    if "attributes" in value:
        import capo_appstream.types.entitlement_attribute_list

        out["Attributes"] = (
            capo_appstream.types.entitlement_attribute_list._serialize_cbor(
                value["attributes"]
            )
        )
    return out
