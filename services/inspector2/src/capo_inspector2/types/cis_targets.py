"""Generated from Smithy shape ``com.amazonaws.inspector2#CisTargets``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_account_id_list
    import capo_inspector2.types.target_resource_tags


class CisTargets(TypedDict, closed=True):
    account_ids: NotRequired[
        "capo_inspector2.types.cis_account_id_list.CisAccountIdList"
    ]
    """<p>The CIS target account ids.</p>"""
    target_resource_tags: NotRequired[
        "capo_inspector2.types.target_resource_tags.TargetResourceTags"
    ]
    """<p>The CIS target resource tags.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CisTargets:
    out: CisTargets = {}  # type: ignore[typeddict-item]
    if data.get("accountIds") is not None:
        import capo_inspector2.types.cis_account_id_list

        out["account_ids"] = (
            capo_inspector2.types.cis_account_id_list._deserialize_json(
                data["accountIds"]
            )
        )
    if data.get("targetResourceTags") is not None:
        import capo_inspector2.types.target_resource_tags

        out["target_resource_tags"] = (
            capo_inspector2.types.target_resource_tags._deserialize_json(
                data["targetResourceTags"]
            )
        )
    return out
