"""Generated from Smithy shape ``com.amazonaws.coda#ListPackagesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.next_token
    import capo_coda.types.package_summary_list


class ListPackagesOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token to pass to the next request. This member is present only when more results are available.</p>"""
    packages: "capo_coda.types.package_summary_list.PackageSummaryList"
    """<p>A list of packages.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListPackagesOutput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    import capo_coda.types.package_summary_list

    out["Packages"] = capo_coda.types.package_summary_list.serialize_aws_json_1_0(
        value["packages"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListPackagesOutput:
    out: ListPackagesOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Packages") is not None:
        import capo_coda.types.package_summary_list

        out["packages"] = capo_coda.types.package_summary_list.deserialize_aws_json_1_0(
            data["Packages"]
        )
    else:
        out["packages"] = []
    return out
