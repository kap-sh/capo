"""Generated from Smithy shape ``com.amazonaws.organizations#DisablePolicyTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.root


class DisablePolicyTypeResponse(TypedDict, closed=True):
    root: NotRequired["capo_organizations.types.root.Root"]
    """<p>A structure that shows the root with the updated list of enabled policy types.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisablePolicyTypeResponse:
    out: DisablePolicyTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Root") is not None:
        import capo_organizations.types.root

        out["root"] = capo_organizations.types.root._deserialize_aws_json_1_1(
            data["Root"]
        )
    return out
