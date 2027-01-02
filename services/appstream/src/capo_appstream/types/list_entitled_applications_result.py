"""Generated from Smithy shape ``com.amazonaws.appstream#ListEntitledApplicationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.entitled_application_list
    import capo_appstream.types.string


class ListEntitledApplicationsResult(TypedDict, closed=True):
    entitled_applications: NotRequired[
        "capo_appstream.types.entitled_application_list.EntitledApplicationList"
    ]
    """<p>The entitled applications.</p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token used to retrieve the next page of results for this operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEntitledApplicationsResult:
    out: ListEntitledApplicationsResult = {}  # type: ignore[typeddict-item]
    if data.get("EntitledApplications") is not None:
        import capo_appstream.types.entitled_application_list

        out["entitled_applications"] = (
            capo_appstream.types.entitled_application_list._deserialize_aws_json_1_1(
                data["EntitledApplications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListEntitledApplicationsResult:
    out: ListEntitledApplicationsResult = {}  # type: ignore[typeddict-item]
    if data.get("EntitledApplications") is not None:
        import capo_appstream.types.entitled_application_list

        out["entitled_applications"] = (
            capo_appstream.types.entitled_application_list._deserialize_cbor(
                data["EntitledApplications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
