"""Generated from Smithy shape ``com.amazonaws.ssm#DescribePatchGroupStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.patch_group


class DescribePatchGroupStateRequest(TypedDict, closed=True):
    patch_group: "capo_ssm.types.patch_group.PatchGroup"
    """<p>The name of the patch group whose patch snapshot should be retrieved.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribePatchGroupStateRequest) -> dict:
    out: dict = {}
    out["PatchGroup"] = value["patch_group"]
    return out
