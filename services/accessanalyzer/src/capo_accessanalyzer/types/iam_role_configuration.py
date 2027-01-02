"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#IamRoleConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.iam_trust_policy


class IamRoleConfiguration(TypedDict, closed=True):
    trust_policy: NotRequired[
        "capo_accessanalyzer.types.iam_trust_policy.IamTrustPolicy"
    ]
    """<p>The proposed trust policy for the IAM role.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IamRoleConfiguration) -> dict:
    out: dict = {}
    if "trust_policy" in value:
        out["trustPolicy"] = value["trust_policy"]
    return out


def _deserialize_json(data: dict) -> IamRoleConfiguration:
    out: IamRoleConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("trustPolicy") is not None:
        out["trust_policy"] = data["trustPolicy"]
    return out
