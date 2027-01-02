"""Generated from Smithy shape ``com.amazonaws.appstream#DescribeEntitlementsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.entitlement_list
    import capo_appstream.types.string


class DescribeEntitlementsResult(TypedDict, closed=True):
    entitlements: NotRequired["capo_appstream.types.entitlement_list.EntitlementList"]
    """<p>The entitlements.</p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token used to retrieve the next page of results for this operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEntitlementsResult:
    out: DescribeEntitlementsResult = {}  # type: ignore[typeddict-item]
    if data.get("Entitlements") is not None:
        import capo_appstream.types.entitlement_list

        out["entitlements"] = (
            capo_appstream.types.entitlement_list._deserialize_aws_json_1_1(
                data["Entitlements"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeEntitlementsResult:
    out: DescribeEntitlementsResult = {}  # type: ignore[typeddict-item]
    if data.get("Entitlements") is not None:
        import capo_appstream.types.entitlement_list

        out["entitlements"] = capo_appstream.types.entitlement_list._deserialize_cbor(
            data["Entitlements"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
