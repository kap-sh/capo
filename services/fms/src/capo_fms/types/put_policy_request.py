"""Generated from Smithy shape ``com.amazonaws.fms#PutPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.policy
    import capo_fms.types.tag_list


class PutPolicyRequest(TypedDict, closed=True):
    policy: "capo_fms.types.policy.Policy"
    """<p>The details of the Firewall Manager policy to be created.</p>"""
    tag_list: NotRequired["capo_fms.types.tag_list.TagList"]
    """<p>The tags to add to the Amazon Web Services resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutPolicyRequest) -> dict:
    out: dict = {}
    import capo_fms.types.policy

    out["Policy"] = capo_fms.types.policy._serialize_aws_json_1_1(value["policy"])
    if "tag_list" in value:
        import capo_fms.types.tag_list

        out["TagList"] = capo_fms.types.tag_list._serialize_aws_json_1_1(
            value["tag_list"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutPolicyRequest) -> dict:
    out: dict = {}
    import capo_fms.types.policy

    out["Policy"] = capo_fms.types.policy._serialize_cbor(value["policy"])
    if "tag_list" in value:
        import capo_fms.types.tag_list

        out["TagList"] = capo_fms.types.tag_list._serialize_cbor(value["tag_list"])
    return out
