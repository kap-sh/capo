"""Generated from Smithy shape ``com.amazonaws.appstream#Entitlement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.app_visibility
    import capo_appstream.types.description
    import capo_appstream.types.entitlement_attribute_list
    import capo_appstream.types.name
    import capo_appstream.types.timestamp


class Entitlement(TypedDict, closed=True):
    name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the entitlement.</p>"""
    stack_name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the stack with which the entitlement is associated.</p>"""
    description: NotRequired["capo_appstream.types.description.Description"]
    """<p>The description of the entitlement.</p>"""
    app_visibility: NotRequired["capo_appstream.types.app_visibility.AppVisibility"]
    """<p>Specifies whether all or selected apps are entitled.</p>"""
    attributes: NotRequired[
        "capo_appstream.types.entitlement_attribute_list.EntitlementAttributeList"
    ]
    """<p>The attributes of the entitlement.</p>"""
    created_time: NotRequired["capo_appstream.types.timestamp.Timestamp"]
    """<p>The time when the entitlement was created.</p>"""
    last_modified_time: NotRequired["capo_appstream.types.timestamp.Timestamp"]
    """<p>The time when the entitlement was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Entitlement:
    out: Entitlement = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("StackName") is not None:
        out["stack_name"] = data["StackName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("AppVisibility") is not None:
        import capo_appstream.types.app_visibility

        out["app_visibility"] = (
            capo_appstream.types.app_visibility._deserialize_aws_json_1_1(
                data["AppVisibility"]
            )
        )
    if data.get("Attributes") is not None:
        import capo_appstream.types.entitlement_attribute_list

        out["attributes"] = (
            capo_appstream.types.entitlement_attribute_list._deserialize_aws_json_1_1(
                data["Attributes"]
            )
        )
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_appstream.types.timestamp

        out["last_modified_time"] = (
            capo_appstream.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Entitlement:
    out: Entitlement = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("StackName") is not None:
        out["stack_name"] = data["StackName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("AppVisibility") is not None:
        import capo_appstream.types.app_visibility

        out["app_visibility"] = capo_appstream.types.app_visibility._deserialize_cbor(
            data["AppVisibility"]
        )
    if data.get("Attributes") is not None:
        import capo_appstream.types.entitlement_attribute_list

        out["attributes"] = (
            capo_appstream.types.entitlement_attribute_list._deserialize_cbor(
                data["Attributes"]
            )
        )
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_cbor(
            data["CreatedTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_appstream.types.timestamp

        out["last_modified_time"] = capo_appstream.types.timestamp._deserialize_cbor(
            data["LastModifiedTime"]
        )
    return out
