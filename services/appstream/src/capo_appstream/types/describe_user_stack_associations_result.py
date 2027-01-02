"""Generated from Smithy shape ``com.amazonaws.appstream#DescribeUserStackAssociationsResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.string
    import capo_appstream.types.user_stack_association_list


class DescribeUserStackAssociationsResult(TypedDict, closed=True):
    user_stack_associations: NotRequired[
        "capo_appstream.types.user_stack_association_list.UserStackAssociationList"
    ]
    """<p>The UserStackAssociation objects.</p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeUserStackAssociationsResult:
    out: DescribeUserStackAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("UserStackAssociations") is not None:
        import capo_appstream.types.user_stack_association_list

        out["user_stack_associations"] = (
            capo_appstream.types.user_stack_association_list._deserialize_aws_json_1_1(
                data["UserStackAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeUserStackAssociationsResult:
    out: DescribeUserStackAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("UserStackAssociations") is not None:
        import capo_appstream.types.user_stack_association_list

        out["user_stack_associations"] = (
            capo_appstream.types.user_stack_association_list._deserialize_cbor(
                data["UserStackAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: DescribeUserStackAssociationsResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_stack_associations" in value:
        import capo_appstream.types.user_stack_association_list

        out["user_stack_associations"] = (
            capo_appstream.types.user_stack_association_list._redact_sensitive(
                value["user_stack_associations"]
            )
        )
    return out
