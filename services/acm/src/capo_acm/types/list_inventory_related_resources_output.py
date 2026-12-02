"""Generated from Smithy shape ``com.amazonaws.acm#ListInventoryRelatedResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_related_resource_list
    import capo_acm.types.total_count_relation


class ListInventoryRelatedResourcesOutput(TypedDict, closed=True):
    related_resources: (
        "capo_acm.types.inventory_related_resource_list.InventoryRelatedResourceList"
    )
    """The related resources on this page, sorted by ResourceArn in ascending order."""
    next_token: NotRequired["str"]
    """Pass this value as NextToken to read the next page. Absent on the last page."""
    total_count: "int"
    """How many related resources the certificate has in total, not only on this page. Counted when each page is read, so it can change between pages if the inventory changes."""
    total_count_relation: "capo_acm.types.total_count_relation.TotalCountRelation"
    """Whether TotalCount is exact or a lower bound."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListInventoryRelatedResourcesOutput) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_related_resource_list

    out["RelatedResources"] = (
        capo_acm.types.inventory_related_resource_list.serialize_aws_json_1_1(
            value["related_resources"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["TotalCount"] = value["total_count"]
    import capo_acm.types.total_count_relation

    out["TotalCountRelation"] = (
        capo_acm.types.total_count_relation.serialize_aws_json_1_1(
            value["total_count_relation"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListInventoryRelatedResourcesOutput:
    out: ListInventoryRelatedResourcesOutput = {}  # type: ignore[typeddict-item]
    if data.get("RelatedResources") is not None:
        import capo_acm.types.inventory_related_resource_list

        out["related_resources"] = (
            capo_acm.types.inventory_related_resource_list.deserialize_aws_json_1_1(
                data["RelatedResources"]
            )
        )
    else:
        out["related_resources"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    else:
        out["total_count"] = 0
    if data.get("TotalCountRelation") is not None:
        import capo_acm.types.total_count_relation

        out["total_count_relation"] = (
            capo_acm.types.total_count_relation.deserialize_aws_json_1_1(
                data["TotalCountRelation"]
            )
        )
    else:
        import typing

        out["total_count_relation"] = typing.cast(
            "capo_acm.types.total_count_relation.TotalCountRelation", ""
        )
    return out
