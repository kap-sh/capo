"""Generated from Smithy shape ``com.amazonaws.iam#UntagWorkloadIdentityTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.tag_key_list_type


class UntagWorkloadIdentityTemplateRequest(TypedDict, closed=True):
    workload_identity_template_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity template from which you want to remove tags.</p>"""
    tag_keys: "capo_iam.types.tag_key_list_type.tagKeyListType"
    """<p>A list of key names as a simple array of strings. The tags with matching keys are removed from the specified workload identity template. No member can be null.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: UntagWorkloadIdentityTemplateRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityTemplateArn",
            str(value["workload_identity_template_arn"]),
        )
    )
    import capo_iam.types.tag_key_list_type

    capo_iam.types.tag_key_list_type.serialize_query(
        value["tag_keys"], pairs, f"{key_prefix}TagKeys"
    )


def deserialize_query(el: Element) -> UntagWorkloadIdentityTemplateRequest:
    out: UntagWorkloadIdentityTemplateRequest = {}  # type: ignore[typeddict-item]
    child_workload_identity_template_arn = el.find("WorkloadIdentityTemplateArn")
    if child_workload_identity_template_arn is not None:
        out["workload_identity_template_arn"] = str(
            child_workload_identity_template_arn.text or ""
        )
    else:
        out["workload_identity_template_arn"] = ""
    child_tag_keys = el.find("TagKeys")
    if child_tag_keys is not None:
        import capo_iam.types.tag_key_list_type

        out["tag_keys"] = capo_iam.types.tag_key_list_type.deserialize_query(
            child_tag_keys
        )
    else:
        out["tag_keys"] = []
    return out
