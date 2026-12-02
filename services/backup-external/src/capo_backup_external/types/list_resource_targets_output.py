"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListResourceTargetsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_target_list


class ListResourceTargetsOutput(TypedDict, closed=True):
    items: "capo_backup_external.types.resource_target_list.ResourceTargetList"
    """The list of resource target summaries."""
    next_token: NotRequired["str"]
    """The token to use to retrieve the next page of results. If there are no additional results, this value is not returned."""


# --- restJson1 ser/de ---
def serialize_json(value: ListResourceTargetsOutput) -> dict:
    out: dict = {}
    import capo_backup_external.types.resource_target_list

    out["Items"] = capo_backup_external.types.resource_target_list.serialize_json(
        value["items"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListResourceTargetsOutput:
    out: ListResourceTargetsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_backup_external.types.resource_target_list

        out["items"] = capo_backup_external.types.resource_target_list.deserialize_json(
            data["Items"]
        )
    else:
        out["items"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
