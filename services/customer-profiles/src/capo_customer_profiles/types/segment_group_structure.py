"""Generated from Smithy shape ``com.amazonaws.customerprofiles#SegmentGroupStructure``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.include_options
    import capo_customer_profiles.types.segment_group_list


class SegmentGroupStructure(TypedDict, closed=True):
    groups: NotRequired[
        "capo_customer_profiles.types.segment_group_list.SegmentGroupList"
    ]
    """<p>Holds the list of groups within the segment definition.</p>"""
    include: NotRequired["capo_customer_profiles.types.include_options.IncludeOptions"]
    """<p>Define whether to include or exclude the profiles that fit the segment criteria.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentGroupStructure) -> dict:
    out: dict = {}
    if "groups" in value:
        import capo_customer_profiles.types.segment_group_list

        out["Groups"] = capo_customer_profiles.types.segment_group_list._serialize_json(
            value["groups"]
        )
    if "include" in value:
        import capo_customer_profiles.types.include_options

        out["Include"] = capo_customer_profiles.types.include_options._serialize_json(
            value["include"]
        )
    return out


def _redact_sensitive(value: SegmentGroupStructure) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "groups" in value:
        import capo_customer_profiles.types.segment_group_list

        out["groups"] = (
            capo_customer_profiles.types.segment_group_list._redact_sensitive(
                value["groups"]
            )
        )
    return out
