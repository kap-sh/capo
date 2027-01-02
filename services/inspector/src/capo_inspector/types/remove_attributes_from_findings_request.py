"""Generated from Smithy shape ``com.amazonaws.inspector#RemoveAttributesFromFindingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.add_remove_attributes_finding_arn_list
    import capo_inspector.types.user_attribute_key_list


class RemoveAttributesFromFindingsRequest(TypedDict, closed=True):
    finding_arns: "capo_inspector.types.add_remove_attributes_finding_arn_list.AddRemoveAttributesFindingArnList"
    """<p>The ARNs that specify the findings that you want to remove attributes from.</p>"""
    attribute_keys: "capo_inspector.types.user_attribute_key_list.UserAttributeKeyList"
    """<p>The array of attribute keys that you want to remove from specified findings.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveAttributesFromFindingsRequest) -> dict:
    out: dict = {}
    import capo_inspector.types.add_remove_attributes_finding_arn_list

    out["findingArns"] = (
        capo_inspector.types.add_remove_attributes_finding_arn_list._serialize_aws_json_1_1(
            value["finding_arns"]
        )
    )
    import capo_inspector.types.user_attribute_key_list

    out["attributeKeys"] = (
        capo_inspector.types.user_attribute_key_list._serialize_aws_json_1_1(
            value["attribute_keys"]
        )
    )
    return out
