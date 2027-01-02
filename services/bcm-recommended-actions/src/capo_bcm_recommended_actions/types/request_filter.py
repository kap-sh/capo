"""Generated from Smithy shape ``com.amazonaws.bcmrecommendedactions#RequestFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_recommended_actions.types.action_filter_list


class RequestFilter(TypedDict, closed=True):
    actions: NotRequired[
        "capo_bcm_recommended_actions.types.action_filter_list.ActionFilterList"
    ]
    """<p>A list of action filters that define criteria for filtering results. Each filter specifies a key, match option, and corresponding values to filter on.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RequestFilter) -> dict:
    out: dict = {}
    if "actions" in value:
        import capo_bcm_recommended_actions.types.action_filter_list

        out["actions"] = (
            capo_bcm_recommended_actions.types.action_filter_list._serialize_aws_json_1_0(
                value["actions"]
            )
        )
    return out
