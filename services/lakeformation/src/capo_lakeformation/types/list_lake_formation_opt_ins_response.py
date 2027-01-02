"""Generated from Smithy shape ``com.amazonaws.lakeformation#ListLakeFormationOptInsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.lake_formation_opt_ins_info_list
    import capo_lakeformation.types.token


class ListLakeFormationOptInsResponse(TypedDict, closed=True):
    lake_formation_opt_ins_info_list: NotRequired[
        "capo_lakeformation.types.lake_formation_opt_ins_info_list.LakeFormationOptInsInfoList"
    ]
    """<p>A list of principal-resource pairs that have Lake Formation permissins enforced.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token.Token"]
    """<p>A continuation token, if this is not the first call to retrieve this list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLakeFormationOptInsResponse:
    out: ListLakeFormationOptInsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LakeFormationOptInsInfoList") is not None:
        import capo_lakeformation.types.lake_formation_opt_ins_info_list

        out["lake_formation_opt_ins_info_list"] = (
            capo_lakeformation.types.lake_formation_opt_ins_info_list._deserialize_json(
                data["LakeFormationOptInsInfoList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
