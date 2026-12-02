"""Generated from Smithy shape ``com.amazonaws.lakeformation#RLSPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.column_list
    import capo_lakeformation.types.name_string
    import capo_lakeformation.types.predicate_string
    import capo_lakeformation.types.rls_policy_status
    import capo_lakeformation.types.rls_policy_status_reason


class RLSPolicy(TypedDict, closed=True):
    catalog_id: NotRequired[
        "capo_lakeformation.types.catalog_id_string.CatalogIdString"
    ]
    """<p>The identifier for the Data Catalog that contains the policy. By default, the account ID.</p>"""
    name: NotRequired["capo_lakeformation.types.name_string.NameString"]
    """<p>The name of the row-level security policy.</p>"""
    attachment_columns: NotRequired["capo_lakeformation.types.column_list.ColumnList"]
    """<p>The list of columns that the filter expression references.</p>"""
    filter_expression: NotRequired[
        "capo_lakeformation.types.predicate_string.PredicateString"
    ]
    """<p>The filter predicate, written in a SQL-like syntax, that determines which rows are returned to the principal.</p>"""
    status: NotRequired["capo_lakeformation.types.rls_policy_status.RLSPolicyStatus"]
    """<p>Whether the row-level security policy can be evaluated. <code>VALID</code> means that every lookup table and user-defined function the filter expression references exists. <code>INVALID</code> means that a lookup table or user-defined function the filter expression references was deleted.</p>"""
    status_reason: NotRequired[
        "capo_lakeformation.types.rls_policy_status_reason.RLSPolicyStatusReason"
    ]
    """<p>The reason the row-level security policy is <code>INVALID</code>. <code>REFERENCED_LOOKUP_TABLE_DELETED</code> means that a lookup table the filter expression references was deleted. <code>REFERENCED_UDF_DELETED</code> means that a user-defined function the filter expression references was deleted. Not returned when the status is <code>VALID</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RLSPolicy) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "attachment_columns" in value:
        import capo_lakeformation.types.column_list

        out["AttachmentColumns"] = capo_lakeformation.types.column_list.serialize_json(
            value["attachment_columns"]
        )
    if "filter_expression" in value:
        out["FilterExpression"] = value["filter_expression"]
    if "status" in value:
        import capo_lakeformation.types.rls_policy_status

        out["Status"] = capo_lakeformation.types.rls_policy_status.serialize_json(
            value["status"]
        )
    if "status_reason" in value:
        import capo_lakeformation.types.rls_policy_status_reason

        out["StatusReason"] = (
            capo_lakeformation.types.rls_policy_status_reason.serialize_json(
                value["status_reason"]
            )
        )
    return out


def deserialize_json(data: dict) -> RLSPolicy:
    out: RLSPolicy = {}  # type: ignore[typeddict-item]
    if data.get("CatalogId") is not None:
        out["catalog_id"] = data["CatalogId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("AttachmentColumns") is not None:
        import capo_lakeformation.types.column_list

        out["attachment_columns"] = (
            capo_lakeformation.types.column_list.deserialize_json(
                data["AttachmentColumns"]
            )
        )
    if data.get("FilterExpression") is not None:
        out["filter_expression"] = data["FilterExpression"]
    if data.get("Status") is not None:
        import capo_lakeformation.types.rls_policy_status

        out["status"] = capo_lakeformation.types.rls_policy_status.deserialize_json(
            data["Status"]
        )
    if data.get("StatusReason") is not None:
        import capo_lakeformation.types.rls_policy_status_reason

        out["status_reason"] = (
            capo_lakeformation.types.rls_policy_status_reason.deserialize_json(
                data["StatusReason"]
            )
        )
    return out
