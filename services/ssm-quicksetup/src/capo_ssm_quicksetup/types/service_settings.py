"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ServiceSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.iam_role_arn


class ServiceSettings(TypedDict, closed=True):
    explorer_enabling_role_arn: NotRequired[
        "capo_ssm_quicksetup.types.iam_role_arn.IAMRoleArn"
    ]
    """<p>The IAM role used to enable Explorer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceSettings:
    out: ServiceSettings = {}  # type: ignore[typeddict-item]
    if data.get("ExplorerEnablingRoleArn") is not None:
        out["explorer_enabling_role_arn"] = data["ExplorerEnablingRoleArn"]
    return out
